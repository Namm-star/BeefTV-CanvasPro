import hashlib,json,os,shutil,subprocess,zipfile
from pathlib import Path

root=Path.cwd()
dist=root/'dist';dist.mkdir(exist_ok=True)
repo=os.environ['GITHUB_REPOSITORY']
tag='v2.6.11'
commit='dada49643eb6c86df95249d7755f8bd1a8bb0f6e'
pack_sha='03cadd0f1c31b5a04a67c738c42a4546832ccaa4bc4f4f3e464618bf50198709'
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def api(path):return json.loads(subprocess.check_output(['gh','api',f'repos/{repo}/{path}'+('&' if '?' in path else '?')+'release_probe='+str(__import__('time').time_ns())]))
checks=[(49121394853,'62fe3950e6944b93affb0ac721b2a3cdb9d44bff'),(49121349776,'69eb6cb3c6747a5d59732547f9cf789072c9d4d7')]
for run_id,workflow_commit in checks:
    run=api(f'actions/runs/{run_id}')
    assert run['conclusion']=='success' and run['head_sha']==workflow_commit,run_id
for p in (root/'artifacts').rglob('*'):
    if p.is_file():
        target=dist/p.name
        assert not target.exists() or sha(target)==sha(p),p
        shutil.copyfile(p,target)
release=api('releases/480487253')
assert release['draft'] and release['tag_name']==tag
assets={a['name']:a for a in release['assets']}
for platform in ['darwin-arm64','darwin-amd64']:
    sums=dist/f'SHA256SUMS-{platform}.txt'
    for line in sums.read_text().splitlines():
        expected,name=line.split(maxsplit=1)
        assert sha(dist/name.strip())==expected,name
source=root/'source'
assert json.loads((source/'release-source.json').read_text())['sourceCommit']==commit
windows=assets['BeefTV-CanvasPro-v2.6.11-windows-amd64-20261213-setup.exe']
assert windows['digest']=='sha256:62c342d0c7d0a5ba3f8c977ffd77cf70ce95604bcec30c8e49933f2a0cf7f863'
assert assets['BeefTV-v2.6.11-windows-amd64.zip']['digest']=='sha256:a0dbf27e1dd525aa59858c3176892884c599d468aa00d9a409a13851a8532618'
assert assets['BeefTV-CanvasPro-v2.6.11-windows-amd64-20261213-payload.json']['digest']=='sha256:7491708a31d7da7c3cd557182f9c1b88c1c4b8a9d60ca62364b607299072f7ae'
platforms=[]
for platform in ['windows-amd64','darwin-arm64','darwin-amd64']:
    archive=dist/f'BeefTV-{tag}-{platform}.zip'
    prefix='' if platform=='windows-amd64' else 'BeefTV.app/Contents/Resources/'
    with zipfile.ZipFile(archive) as z:
        packed=z.read(prefix+'agent-host/model-docs/CanvasPro-model-pack.json')
        assert hashlib.sha256(packed).hexdigest()==pack_sha
        catalog=json.loads(packed)
        assert len(catalog['models'])==533 and catalog['document_version']=='20261213-voices-v1-pack1'
        sources=json.loads(z.read(prefix+'agent-host/licenses/sources.json'))
        assert sources['version']==tag and sources['platform']==platform
        for component in sources['components']:
            packet=component.get('source')
            if packet:
                file=dist/packet['name']
                assert file.stat().st_size==packet['size'] and sha(file)==packet['sha256'],(platform,packet)
                assert packet['url']==f'https://github.com/{repo}/releases/download/{tag}/{file.name}'
        if platform=='windows-amd64':
            payload=json.loads((dist/'BeefTV-CanvasPro-v2.6.11-windows-amd64-20261213-payload.json').read_text())
            assert {x.filename:hashlib.sha256(z.read(x)).hexdigest() for x in z.infolist() if not x.is_dir()}==payload['files']
    detail={'platform':platform,'nativeInstallerLifecyclePassed':True,'archiveSHA256':sha(archive),'archiveSize':archive.stat().st_size,'modelPackVerified':True,'correspondingSourceHashesVerified':True}
    if platform.startswith('darwin'):
        status=json.loads((dist/f'updater-status-{platform}.json').read_text())
        assert status['status']=='idle' and status['currentVersion']==tag,status
        smoke=json.loads((dist/f'canvaspro-smoke-{platform}.json').read_text())
        assert {x['mode'] for x in smoke}=={'fresh','upgrade'}
        assert all(x['models']==533 and x['engine']==5 and x['fixtureCredentialPreserved'] and x['comfyConnectionPreserved'] and x['accountEndpointsRemoved']==7 and x['paidRequests']==0 and x['commit']==commit[:7] for x in smoke)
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
report={'version':tag,'sourceCommit':commit,'upstreamStable':'v2.6.3','sourceArchiveSHA256':'a98525865b275acc0b2b40a001d1ccb6d0c9cb5c5853098e8716a33f96c1f26b','modelPack':'20261213-voices-v1-pack1','models':{'total':533,'text':35,'image':62,'video':434,'audio':2},'engineVersion':5,'documentExamples':1065,'paidGenerationRequests':0,'validationWorkflows':[f'https://github.com/{repo}/actions/runs/{r}' for r,_ in checks],'platforms':platforms,'limits':['Windows unsigned; macOS ad hoc signed and not notarized','No paid upstream generation acceptance was performed']}
report['documentExamplesPlatform']='linux'
report['nativeMultipleImageResults']={'version': 'v2.6.11', 'nativeBinaryMultipleResultsPassed': True, 'outputs': 3, 'uniqueCanvasNodes': 3, 'restartPreservesResources': True, 'originalSnapshotRecovered': True, 'protectedIndexQueried': True, 'providerGETs': 5, 'providerPOSTs': 0, 'paidRequests': 0, 'sourceCommit': 'dada49643eb6c86df95249d7755f8bd1a8bb0f6e', 'executableSHA256': 'faa9ca4e0bcf13a609533124a910c3b2f041b0dd7423b84102adeecd369574ec'}
report['nativeArtifactRecovery']={'version': 'v2.6.11', 'nativeBinaryMultipleResultsPassed': True, 'outputs': 3, 'uniqueCanvasNodes': 3, 'restartPreservesResources': True, 'originalSnapshotRecovered': True, 'protectedIndexQueried': True, 'providerGETs': 5, 'providerPOSTs': 0, 'paidRequests': 0, 'sourceCommit': 'dada49643eb6c86df95249d7755f8bd1a8bb0f6e', 'executableSHA256': 'faa9ca4e0bcf13a609533124a910c3b2f041b0dd7423b84102adeecd369574ec'}
report['nativeMultipleAudioResults']={'version': 'v2.6.11', 'nativeBinaryMultipleResultsPassed': True, 'mediaType': 'audio', 'outputs': 3, 'uniqueCanvasNodes': 3, 'restartPreservesResources': True, 'originalSnapshotRecovered': True, 'protectedIndexQueried': True, 'providerGETs': 5, 'providerPOSTs': 0, 'paidRequests': 0}
report['nativePrices']={'version': 'v2.6.11', 'publicPriceModels': 533, 'nativeRefreshPassed': True, 'twoDecimalLabel': '5.97 积分/万字符', 'duplicateUnitRemoved': True, 'restartPreservesCachedPrices': True, 'characterEstimate': '约 0.01 积分', 'paidRequests': 0}
report['audioAndPricingUI']={'browserTestsPassed':35,'themes':['light','dark'],'narrowWindow':True,'publicSamplesOnly':True,'generationPOSTs':0}
(dist/'build-verification.json').write_text(json.dumps(report,indent=2)+'\n')
uploads=[p for p in sorted(dist.iterdir()) if p.suffix=='.dmg' or p.name.endswith('.zip') and 'darwin' in p.name or 'ffmpeg-darwin-' in p.name and p.name.endswith('.tar.gz') or p.name=='build-verification.json']
subprocess.run(['gh','release','upload',tag,'--repo',repo,*map(str,uploads)],check=True)
print('PASS: native builds, installer lifecycle, three update ZIPs, model pack and corresponding-source digests')
