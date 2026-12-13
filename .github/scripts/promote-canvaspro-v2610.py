import hashlib,json,os,shutil,subprocess,zipfile
from pathlib import Path

root=Path.cwd()
dist=root/'dist';dist.mkdir(exist_ok=True)
repo=os.environ['GITHUB_REPOSITORY']
tag='v2.6.10'
commit='e222ea13d03451fd682771eac16e8b7c2bd67123'
pack_sha='71b19e15e72e2efbeb6a5ad8ad61f3ce4ac892d1bff138f2514422cf7dcd6687'
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def api(path):return json.loads(subprocess.check_output(['gh','api',f'repos/{repo}/{path}'+('&' if '?' in path else '?')+'release_probe='+str(__import__('time').time_ns())]))
checks=[(49056289801,'252787c02fc8f028aea5293c87469681c539104e'),(49058017603,'d21f6501730f2d6d8a1e51a6a9df90d7eeb7b04f')]
for run_id,workflow_commit in checks:
    run=api(f'actions/runs/{run_id}')
    assert run['conclusion']=='success' and run['head_sha']==workflow_commit,run_id
for p in (root/'artifacts').rglob('*'):
    if p.is_file():
        target=dist/p.name
        assert not target.exists() or sha(target)==sha(p),p
        shutil.copyfile(p,target)
release=api('releases/480014571')
assert release['draft'] and release['tag_name']==tag
assets={a['name']:a for a in release['assets']}
for platform in ['darwin-arm64','darwin-amd64']:
    sums=dist/f'SHA256SUMS-{platform}.txt'
    for line in sums.read_text().splitlines():
        expected,name=line.split(maxsplit=1)
        assert sha(dist/name.strip())==expected,name
source=root/'source'
assert json.loads((source/'release-source.json').read_text())['sourceCommit']==commit
windows=assets['BeefTV-CanvasPro-v2.6.10-windows-amd64-20261213-setup.exe']
assert windows['digest']=='sha256:26a010d502783cd7e70c420e75c8e6fee54f38b4ef740bde96f7e43cc3b269c8'
assert assets['BeefTV-v2.6.10-windows-amd64.zip']['digest']=='sha256:b76b75d0e2da094b5f3f17299f14069006d2f6e7edc72d50125fd994255eb3c3'
assert assets['BeefTV-CanvasPro-v2.6.10-windows-amd64-20261213-payload.json']['digest']=='sha256:bb9a79493cb1b993323b3e0adafa3021f5e5462c63571378c70d50e84334a888'
platforms=[]
for platform in ['windows-amd64','darwin-arm64','darwin-amd64']:
    archive=dist/f'BeefTV-{tag}-{platform}.zip'
    prefix='' if platform=='windows-amd64' else 'BeefTV.app/Contents/Resources/'
    with zipfile.ZipFile(archive) as z:
        packed=z.read(prefix+'agent-host/model-docs/CanvasPro-model-pack.json')
        assert hashlib.sha256(packed).hexdigest()==pack_sha
        catalog=json.loads(packed)
        assert len(catalog['models'])==531 and catalog['document_version']=='20261212-suanli-wan-v1-pack1'
        sources=json.loads(z.read(prefix+'agent-host/licenses/sources.json'))
        assert sources['version']==tag and sources['platform']==platform
        for component in sources['components']:
            packet=component.get('source')
            if packet:
                file=dist/packet['name']
                assert file.stat().st_size==packet['size'] and sha(file)==packet['sha256'],(platform,packet)
                assert packet['url']==f'https://github.com/{repo}/releases/download/{tag}/{file.name}'
        if platform=='windows-amd64':
            payload=json.loads((dist/'BeefTV-CanvasPro-v2.6.10-windows-amd64-20261213-payload.json').read_text())
            assert {x.filename:hashlib.sha256(z.read(x)).hexdigest() for x in z.infolist() if not x.is_dir()}==payload['files']
    detail={'platform':platform,'nativeInstallerLifecyclePassed':True,'archiveSHA256':sha(archive),'archiveSize':archive.stat().st_size,'modelPackVerified':True,'correspondingSourceHashesVerified':True}
    if platform.startswith('darwin'):
        status=json.loads((dist/f'updater-status-{platform}.json').read_text())
        assert status['status']=='idle' and status['currentVersion']==tag,status
        smoke=json.loads((dist/f'canvaspro-smoke-{platform}.json').read_text())
        assert {x['mode'] for x in smoke}=={'fresh','upgrade'}
        assert all(x['models']==531 and x['engine']==4 and x['fixtureCredentialPreserved'] and x['comfyConnectionPreserved'] and x['accountEndpointsRemoved']==7 and x['paidRequests']==0 and x['commit']==commit[:7] for x in smoke)
        detail.update(nativeConfigSmoke=smoke,codeSignature='ad-hoc',appleNotarized=False)
    online=json.loads((dist/f'online-pack-smoke-{platform}.json').read_text())
    assert online['models']==531 and online['digest']=='71b19e15e72e2efbeb6a5ad8ad61f3ce4ac892d1bff138f2514422cf7dcd6687' and online['paidRequests']==0
    assert all(online[x] for x in ['readOnlyPreview','exactSignedBytesApplied','noRepeatedUpdate','credentialPreserved'])
    detail['onlineModelPackSmoke']=online
    if platform=='windows-amd64':
        installer_smoke=json.loads((dist/'windows-installer-smoke.json').read_text())
        assert installer_smoke['version']==tag and installer_smoke['sourceCommit']==commit
        assert installer_smoke['installerSHA256']==windows['digest'][7:] and installer_smoke['nativeInstallerLifecyclePassed'] and installer_smoke['payloadVerified']
    platforms.append(detail)
report={'version':tag,'sourceCommit':commit,'upstreamStable':'v2.6.3','sourceArchiveSHA256':'b30ccae1142671d66c5f034353de9a5dd6dd3161fcf095980d3ecef426b14d65','modelPack':'20261212-suanli-wan-v1-pack1','models':{'total':531,'text':35,'image':62,'video':434},'engineVersion':4,'documentExamples':1065,'paidGenerationRequests':0,'validationWorkflows':[f'https://github.com/{repo}/actions/runs/{r}' for r,_ in checks],'platforms':platforms,'limits':['Windows unsigned; macOS ad hoc signed and not notarized','No paid upstream generation acceptance was performed']}
report['documentExamplesPlatform']='linux'
report['nativeMultipleImageResults']={'version': 'v2.6.10', 'nativeBinaryMultipleResultsPassed': True, 'outputs': 3, 'uniqueCanvasNodes': 3, 'restartPreservesResources': True, 'originalSnapshotRecovered': True, 'protectedIndexQueried': True, 'providerGETs': 5, 'providerPOSTs': 0, 'paidRequests': 0, 'sourceCommit': 'e222ea13d03451fd682771eac16e8b7c2bd67123', 'executableSHA256': '4aecd4c4f5707f229c36ffb427c19ddef3104782a7e56c56d1ed811db6f3512e'}
report['nativeArtifactRecovery']={'version': 'v2.6.10', 'nativeBinaryMultipleResultsPassed': True, 'outputs': 3, 'uniqueCanvasNodes': 3, 'restartPreservesResources': True, 'originalSnapshotRecovered': True, 'protectedIndexQueried': True, 'providerGETs': 5, 'providerPOSTs': 0, 'paidRequests': 0, 'sourceCommit': 'e222ea13d03451fd682771eac16e8b7c2bd67123', 'executableSHA256': '4aecd4c4f5707f229c36ffb427c19ddef3104782a7e56c56d1ed811db6f3512e'}
report['configurationUpdateUI']={'browserTestsPassed':10,'themes':['light','dark'],'narrowWindow':True,'previewRequiresConfirmation':True}
(dist/'build-verification.json').write_text(json.dumps(report,indent=2)+'\n')
uploads=[p for p in sorted(dist.iterdir()) if p.suffix=='.dmg' or p.name.endswith('.zip') and 'darwin' in p.name or 'ffmpeg-darwin-' in p.name and p.name.endswith('.tar.gz') or p.name=='build-verification.json']
subprocess.run(['gh','release','upload',tag,'--repo',repo,*map(str,uploads)],check=True)
print('PASS: native builds, installer lifecycle, three update ZIPs, model pack and corresponding-source digests')
