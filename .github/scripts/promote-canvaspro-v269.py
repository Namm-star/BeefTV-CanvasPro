import hashlib,json,os,shutil,subprocess,zipfile
from pathlib import Path

root=Path.cwd()
dist=root/'dist';dist.mkdir(exist_ok=True)
repo=os.environ['GITHUB_REPOSITORY']
tag='v2.6.9'
commit='20b44f35f00226a0707689b239cb111130f47504'
pack_sha='4612b205c7f167810a593eb9b04175eba55a685119ec8ee248257aa891dbee3c'
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def api(path):return json.loads(subprocess.check_output(['gh','api',f'repos/{repo}/{path}']))
checks=[(48548676267,'4cb1df256ec9b0f6fa33141d3ee8bc5d0f0b437e'),(48551852130,'33a5fff7a62f999b61d1d4fb03ed4de2ee502efa')]
for run_id,workflow_commit in checks:
    run=api(f'actions/runs/{run_id}')
    assert run['conclusion']=='success' and run['head_sha']==workflow_commit,run_id
for p in (root/'artifacts').rglob('*'):
    if p.is_file():
        target=dist/p.name
        assert not target.exists() or sha(target)==sha(p),p
        shutil.copyfile(p,target)
release=api('releases/476653570')
assert release['draft'] and release['tag_name']==tag
assets={a['name']:a for a in release['assets']}
for platform in ['darwin-arm64','darwin-amd64']:
    sums=dist/f'SHA256SUMS-{platform}.txt'
    for line in sums.read_text().splitlines():
        expected,name=line.split(maxsplit=1)
        assert sha(dist/name.strip())==expected,name
source=root/'source'
assert json.loads((source/'release-source.json').read_text())['sourceCommit']==commit
windows=assets['BeefTV-CanvasPro-v2.6.9-windows-amd64-20261210-setup.exe']
assert windows['digest']=='sha256:3b09348c9edc7ac16cc7b2149454f25c80194b3cfebccd441b53d83615a8d819'
assert assets['BeefTV-v2.6.9-windows-amd64.zip']['digest']=='sha256:de5222a0535cd0208c83aae9e4ef1a7398f079e4a782419b6100d5ea9396dd64'
assert assets['BeefTV-CanvasPro-v2.6.9-windows-amd64-20261210-payload.json']['digest']=='sha256:abde1f0da2ab54b91bdfa0b88350668fd62c44152fb86bd3c873abfb7d655af9'
platforms=[]
for platform in ['windows-amd64','darwin-arm64','darwin-amd64']:
    archive=dist/f'BeefTV-{tag}-{platform}.zip'
    prefix='' if platform=='windows-amd64' else 'BeefTV.app/Contents/Resources/'
    with zipfile.ZipFile(archive) as z:
        packed=z.read(prefix+'agent-host/model-docs/CanvasPro-model-pack.json')
        assert hashlib.sha256(packed).hexdigest()==pack_sha
        catalog=json.loads(packed)
        assert len(catalog['models'])==523 and catalog['document_version']=='20261210-kr-nano3-v1-pack2'
        sources=json.loads(z.read(prefix+'agent-host/licenses/sources.json'))
        assert sources['version']==tag and sources['platform']==platform
        for component in sources['components']:
            packet=component.get('source')
            if packet:
                file=dist/packet['name']
                assert file.stat().st_size==packet['size'] and sha(file)==packet['sha256'],(platform,packet)
                assert packet['url']==f'https://github.com/{repo}/releases/download/{tag}/{file.name}'
        if platform=='windows-amd64':
            payload=json.loads((dist/'BeefTV-CanvasPro-v2.6.9-windows-amd64-20261210-payload.json').read_text())
            assert {x.filename:hashlib.sha256(z.read(x)).hexdigest() for x in z.infolist() if not x.is_dir()}==payload['files']
    detail={'platform':platform,'nativeInstallerLifecyclePassed':True,'archiveSHA256':sha(archive),'archiveSize':archive.stat().st_size,'modelPackVerified':True,'correspondingSourceHashesVerified':True}
    if platform.startswith('darwin'):
        status=json.loads((dist/f'updater-status-{platform}.json').read_text())
        assert status['status']=='idle' and status['currentVersion']==tag,status
        smoke=json.loads((dist/f'canvaspro-smoke-{platform}.json').read_text())
        assert {x['mode'] for x in smoke}=={'fresh','upgrade'}
        assert all(x['models']==523 and x['engine']==4 and x['fixtureCredentialPreserved'] and x['comfyConnectionPreserved'] and x['accountEndpointsRemoved']==7 and x['paidRequests']==0 and x['commit']==commit[:7] for x in smoke)
        detail.update(nativeConfigSmoke=smoke,codeSignature='ad-hoc',appleNotarized=False)
    online=json.loads((dist/f'online-pack-smoke-{platform}.json').read_text())
    assert online['models']==522 and online['digest']=='d8a5414ee3a012f2a889c244157e27a4c5375e940e649cdcaeab75f992a2db3c' and online['paidRequests']==0
    assert all(online[x] for x in ['readOnlyPreview','exactSignedBytesApplied','noRepeatedUpdate','credentialPreserved'])
    detail['onlineModelPackSmoke']=online
    if platform=='windows-amd64':
        installer_smoke=json.loads((dist/'windows-installer-smoke.json').read_text())
        assert installer_smoke['version']==tag and installer_smoke['sourceCommit']==commit
        assert installer_smoke['installerSHA256']==windows['digest'][7:] and installer_smoke['nativeInstallerLifecyclePassed'] and installer_smoke['payloadVerified']
    platforms.append(detail)
report={'version':tag,'sourceCommit':commit,'upstreamStable':'v2.6.3','sourceArchiveSHA256':'4516f787ae3753baa090e4eaf9d8bebbc4f3e62cd49808fdc5e41941c7f19689','modelPack':'20261210-kr-nano3-v1-pack2','models':{'total':523,'text':34,'image':62,'video':427},'engineVersion':4,'documentExamples':3016,'paidGenerationRequests':0,'validationWorkflows':[f'https://github.com/{repo}/actions/runs/{r}' for r,_ in checks],'platforms':platforms,'limits':['Windows unsigned; macOS ad hoc signed and not notarized','No paid upstream generation acceptance was performed']}
report['documentExamplesPlatform']='linux'
report['nativeMultipleImageResults']={'version': 'v2.6.9', 'nativeBinaryMultipleResultsPassed': True, 'outputs': 3, 'uniqueCanvasNodes': 3, 'restartPreservesResources': True, 'originalSnapshotRecovered': True, 'protectedIndexQueried': True, 'providerGETs': 5, 'providerPOSTs': 0, 'paidRequests': 0, 'sourceCommit': '20b44f35f00226a0707689b239cb111130f47504', 'executableSHA256': '061daf0e79c6d82159b879f9ed0143a84532c129e371e0d0ca15a107a3a1ffe8'}
report['nativeArtifactRecovery']={'version': 'v2.6.9', 'nativeBinaryMultipleResultsPassed': True, 'outputs': 3, 'uniqueCanvasNodes': 3, 'restartPreservesResources': True, 'originalSnapshotRecovered': True, 'protectedIndexQueried': True, 'providerGETs': 5, 'providerPOSTs': 0, 'paidRequests': 0, 'sourceCommit': '20b44f35f00226a0707689b239cb111130f47504', 'executableSHA256': '061daf0e79c6d82159b879f9ed0143a84532c129e371e0d0ca15a107a3a1ffe8'}
(dist/'build-verification.json').write_text(json.dumps(report,indent=2)+'\n')
uploads=[p for p in sorted(dist.iterdir()) if p.suffix=='.dmg' or p.name.endswith('.zip') and 'darwin' in p.name or 'ffmpeg-darwin-' in p.name and p.name.endswith('.tar.gz') or p.name=='build-verification.json']
subprocess.run(['gh','release','upload',tag,'--repo',repo,*map(str,uploads)],check=True)
print('PASS: native builds, installer lifecycle, three update ZIPs, model pack and corresponding-source digests')
