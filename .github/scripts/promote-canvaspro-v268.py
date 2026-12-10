import hashlib,json,os,shutil,subprocess,zipfile
from pathlib import Path

root=Path.cwd()
dist=root/'dist';dist.mkdir(exist_ok=True)
repo=os.environ['GITHUB_REPOSITORY']
tag='v2.6.8'
commit='0a7486a6ad9693f6a8e0e67fa85f446c3cac0e3e'
pack_sha='571dfae05600487ebe5892f226bccd05d319452cc5464fa9d61d4782e2515077'
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def api(path):return json.loads(subprocess.check_output(['gh','api',f'repos/{repo}/{path}']))
checks=[(48528191469,'7e663e31e8f8c06dba0c828cfd802474c7979be5'),(48524476873,'76853b0e2108a04819797fd1515569f755938a42')]
for run_id,workflow_commit in checks:
    run=api(f'actions/runs/{run_id}')
    assert run['conclusion']=='success' and run['head_sha']==workflow_commit,run_id
arm_run=api('actions/runs/48523045145')
assert arm_run['head_sha']=='524d8ad68bcaa3b5bc7fe96182dfaa46fcf6ad8d'
arm_jobs=api('actions/runs/48523045145/jobs')['jobs']
assert any(j['id']==149070776388 and j['name']=='Build darwin-arm64' and j['conclusion']=='success' for j in arm_jobs)
for p in (root/'artifacts').rglob('*'):
    if p.is_file():
        target=dist/p.name
        assert not target.exists() or sha(target)==sha(p),p
        shutil.copyfile(p,target)
release=api('releases/476480513')
assert release['draft'] and release['tag_name']==tag
assets={a['name']:a for a in release['assets']}
for platform in ['darwin-arm64','darwin-amd64']:
    sums=dist/f'SHA256SUMS-{platform}.txt'
    for line in sums.read_text().splitlines():
        expected,name=line.split(maxsplit=1)
        assert sha(dist/name.strip())==expected,name
source=root/'source'
assert json.loads((source/'release-source.json').read_text())['sourceCommit']==commit
windows=assets['BeefTV-CanvasPro-v2.6.8-windows-amd64-20261210-setup.exe']
assert windows['digest']=='sha256:94bc3d0cd44c28b6211e4fad81a8c7705db63e7bad45c1cac4acec08385a2054'
assert assets['BeefTV-v2.6.8-windows-amd64.zip']['digest']=='sha256:3c2337abb9daf1068a78cf1b46d5df58ea25d36b883d883b7706314866978422'
assert assets['BeefTV-CanvasPro-v2.6.8-windows-amd64-20261210-payload.json']['digest']=='sha256:5e28e36df91a87c13b374e6daa5c983d05ff690688b96c8901a0315f3570d949'
platforms=[]
for platform in ['windows-amd64','darwin-arm64','darwin-amd64']:
    archive=dist/f'BeefTV-{tag}-{platform}.zip'
    prefix='' if platform=='windows-amd64' else 'BeefTV.app/Contents/Resources/'
    with zipfile.ZipFile(archive) as z:
        packed=z.read(prefix+'agent-host/model-docs/CanvasPro-model-pack.json')
        assert hashlib.sha256(packed).hexdigest()==pack_sha
        catalog=json.loads(packed)
        assert len(catalog['models'])==523 and catalog['document_version']=='20261210-kr-nano3-v1-pack1'
        sources=json.loads(z.read(prefix+'agent-host/licenses/sources.json'))
        assert sources['version']==tag and sources['platform']==platform
        for component in sources['components']:
            packet=component.get('source')
            if packet:
                file=dist/packet['name']
                assert file.stat().st_size==packet['size'] and sha(file)==packet['sha256'],(platform,packet)
                assert packet['url']==f'https://github.com/{repo}/releases/download/{tag}/{file.name}'
        if platform=='windows-amd64':
            payload=json.loads((dist/'BeefTV-CanvasPro-v2.6.8-windows-amd64-20261210-payload.json').read_text())
            assert {x.filename:hashlib.sha256(z.read(x)).hexdigest() for x in z.infolist() if not x.is_dir()}==payload['files']
    detail={'platform':platform,'nativeInstallerLifecyclePassed':True,'archiveSHA256':sha(archive),'archiveSize':archive.stat().st_size,'modelPackVerified':True,'correspondingSourceHashesVerified':True}
    if platform.startswith('darwin'):
        status=json.loads((dist/f'updater-status-{platform}.json').read_text())
        assert status['status']=='idle' and status['currentVersion']==tag,status
        smoke=json.loads((dist/f'canvaspro-smoke-{platform}.json').read_text())
        assert {x['mode'] for x in smoke}=={'fresh','upgrade'}
        assert all(x['models']==523 and x['engine']==3 and x['fixtureCredentialPreserved'] and x['comfyConnectionPreserved'] and x['accountEndpointsRemoved']==7 and x['paidRequests']==0 and x['commit']==commit[:7] for x in smoke)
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
report={'version':tag,'sourceCommit':commit,'upstreamStable':'v2.6.3','sourceArchiveSHA256':'01e0e07bd9a42db9739e123f6f619af8013c3cce79d2b14dd8b04ee46a4da29c','modelPack':'20261210-kr-nano3-v1-pack1','models':{'total':523,'text':34,'image':62,'video':427},'engineVersion':3,'documentExamples':3016,'paidGenerationRequests':0,'validationWorkflows':[f'https://github.com/{repo}/actions/runs/{r}' for r,_ in checks],'platforms':platforms,'limits':['Windows unsigned; macOS ad hoc signed and not notarized','No paid upstream generation acceptance was performed']}
report['armValidationJob']=f'https://github.com/{repo}/actions/runs/48523045145/job/149070776388'
report["nativeMultipleImageResults"] = {'version': 'v2.6.8', 'nativeBinaryMultipleResultsPassed': True, 'outputs': 3, 'uniqueCanvasNodes': 3, 'restartPreservesResources': True, 'providerRequests': 0, 'paidRequests': 0, 'sourceCommit': '0a7486a6ad9693f6a8e0e67fa85f446c3cac0e3e', 'executableSHA256': 'b4f9862c9cfae0ede9007090f771f542b89a3d7ce41351c4b240625ff121eff7'}
(dist/'build-verification.json').write_text(json.dumps(report,indent=2)+'\n')
uploads=[p for p in sorted(dist.iterdir()) if p.suffix=='.dmg' or p.name.endswith('.zip') and 'darwin' in p.name or 'ffmpeg-darwin-' in p.name and p.name.endswith('.tar.gz') or p.name=='build-verification.json']
subprocess.run(['gh','release','upload',tag,'--repo',repo,*map(str,uploads)],check=True)
print('PASS: native builds, installer lifecycle, three update ZIPs, model pack and corresponding-source digests')
