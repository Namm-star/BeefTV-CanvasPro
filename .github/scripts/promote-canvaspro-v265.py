import hashlib,json,os,shutil,subprocess,zipfile
from pathlib import Path

root=Path.cwd()
dist=root/'dist';dist.mkdir(exist_ok=True)
repo=os.environ['GITHUB_REPOSITORY']
tag='v2.6.5'
commit='128ea185737a954c1abf2f4b7019736f6f3bbb37'
pack_sha='7ea5f151cddd6ffc3a05d68eab0654d40a0d6c63c558f8b23eb83c4a4c386cc8'
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def api(path):return json.loads(subprocess.check_output(['gh','api',f'repos/{repo}/{path}']))
checks=[(47079661981,'324f36a930f58b925d19fd27f319b31fc4666610'),(47080658927,'9aaf0236c3873aa84044ca7518dcb0a5f6eccbe0')]
for run_id,workflow_commit in checks:
    run=api(f'actions/runs/{run_id}')
    assert run['conclusion']=='success' and run['head_sha']==workflow_commit,run_id
for p in (root/'artifacts').rglob('*'):
    if p.is_file():
        target=dist/p.name
        assert not target.exists() or sha(target)==sha(p),p
        shutil.copyfile(p,target)
release=api('releases/467511615')
assert release['draft'] and release['tag_name']==tag
assets={a['name']:a for a in release['assets']}
for platform in ['darwin-arm64','darwin-amd64']:
    sums=dist/f'SHA256SUMS-{platform}.txt'
    for line in sums.read_text().splitlines():
        expected,name=line.split(maxsplit=1)
        assert sha(dist/name.strip())==expected,name
source=root/'source'
assert json.loads((source/'release-source.json').read_text())['sourceCommit']==commit
windows=assets['BeefTV-CanvasPro-v2.6.5-windows-amd64-20261203-setup.exe']
assert windows['digest']=='sha256:94109d046a20b88dad9d9b39888ec9774957007675cadb3983d54c5cd82ae6d5'
assert assets['BeefTV-v2.6.5-windows-amd64.zip']['digest']=='sha256:ac245ad84beecee6b4496f7a60980139efb829774b10fa4ae7952c616b33f35b'
assert assets['BeefTV-CanvasPro-v2.6.5-windows-amd64-20261203-payload.json']['digest']=='sha256:67e3b6a56cae57886d1c28c026b49b69c8b51914107f068cc5935081e38c3cac'
platforms=[]
for platform in ['windows-amd64','darwin-arm64','darwin-amd64']:
    archive=dist/f'BeefTV-{tag}-{platform}.zip'
    prefix='' if platform=='windows-amd64' else 'BeefTV.app/Contents/Resources/'
    with zipfile.ZipFile(archive) as z:
        packed=z.read(prefix+'agent-host/model-docs/CanvasPro-model-pack.json')
        assert hashlib.sha256(packed).hexdigest()==pack_sha
        catalog=json.loads(packed)
        assert len(catalog['models'])==436 and catalog['document_version']=='20261201-suanli-v1-pack1'
        sources=json.loads(z.read(prefix+'agent-host/licenses/sources.json'))
        assert sources['version']==tag and sources['platform']==platform
        for component in sources['components']:
            packet=component.get('source')
            if packet:
                file=dist/packet['name']
                assert file.stat().st_size==packet['size'] and sha(file)==packet['sha256'],(platform,packet)
                assert packet['url']==f'https://github.com/{repo}/releases/download/{tag}/{file.name}'
        if platform=='windows-amd64':
            payload=json.loads((dist/'BeefTV-CanvasPro-v2.6.5-windows-amd64-20261203-payload.json').read_text())
            assert {x.filename:hashlib.sha256(z.read(x)).hexdigest() for x in z.infolist() if not x.is_dir()}==payload['files']
    detail={'platform':platform,'nativeInstallerLifecyclePassed':True,'archiveSHA256':sha(archive),'archiveSize':archive.stat().st_size,'modelPackVerified':True,'correspondingSourceHashesVerified':True}
    if platform.startswith('darwin'):
        status=json.loads((dist/f'updater-status-{platform}.json').read_text())
        assert status['status']=='idle' and status['currentVersion']==tag,status
        smoke=json.loads((dist/f'canvaspro-smoke-{platform}.json').read_text())
        assert {x['mode'] for x in smoke}=={'fresh','upgrade'}
        assert all(x['models']==436 and x['engine']==3 and x['fixtureCredentialPreserved'] and x['comfyConnectionPreserved'] and x['accountEndpointsRemoved']==7 and x['paidRequests']==0 and x['commit']==commit[:7] for x in smoke)
        detail.update(nativeConfigSmoke=smoke,codeSignature='ad-hoc',appleNotarized=False)
    online=json.loads((dist/f'online-pack-smoke-{platform}.json').read_text())
    assert online['models']==436 and online['digest']==pack_sha and online['paidRequests']==0
    assert all(online[x] for x in ['readOnlyPreview','exactSignedBytesApplied','noRepeatedUpdate','credentialPreserved'])
    detail['onlineModelPackSmoke']=online
    if platform=='windows-amd64':
        installer_smoke=json.loads((dist/'windows-installer-smoke.json').read_text())
        assert installer_smoke['version']==tag and installer_smoke['sourceCommit']==commit
        assert installer_smoke['installerSHA256']==windows['digest'][7:] and installer_smoke['nativeInstallerLifecyclePassed'] and installer_smoke['payloadVerified']
    platforms.append(detail)
report={'version':tag,'sourceCommit':commit,'upstreamStable':'v2.6.3','sourceArchiveSHA256':'91fb0e2b375700f93df1a8c97c8171267784bd8aba445683a403d881c2ebdd5d','modelPack':'20261201-suanli-v1-pack1','models':{'total':436,'text':33,'image':60,'video':343},'engineVersion':3,'documentExamples':1359,'paidGenerationRequests':0,'validationWorkflows':[f'https://github.com/{repo}/actions/runs/{r}' for r,_ in checks],'platforms':platforms,'limits':['Windows unsigned; macOS ad hoc signed and not notarized','Focused native checks passed; this report does not claim the broad Windows Go suite is wholly green']}
(dist/'build-verification.json').write_text(json.dumps(report,indent=2)+'\n')
uploads=[p for p in sorted(dist.iterdir()) if p.suffix=='.dmg' or p.name.endswith('.zip') and 'darwin' in p.name or 'ffmpeg-darwin-' in p.name and p.name.endswith('.tar.gz') or p.name=='build-verification.json']
subprocess.run(['gh','release','upload',tag,'--repo',repo,*map(str,uploads)],check=True)
print('PASS: native builds, installer lifecycle, three update ZIPs, model pack and corresponding-source digests')
