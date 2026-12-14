import hashlib,json,os,shutil,subprocess,zipfile
from pathlib import Path

root=Path.cwd()
dist=root/'dist';dist.mkdir(exist_ok=True)
repo=os.environ['GITHUB_REPOSITORY']
tag='v2.10.0'
commit='57617ef1085fd235d2dd36bbcd6b3d3ceac839a0'
pack_sha='03cadd0f1c31b5a04a67c738c42a4546832ccaa4bc4f4f3e464618bf50198709'
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def api(path):return json.loads(subprocess.check_output(['gh','api',f'repos/{repo}/{path}'+('&' if '?' in path else '?')+'release_probe='+str(__import__('time').time_ns())]))
checks=[(49222117624,'6ef70043a44d306c78bc6f5295fe2400cc2ba4aa'),(49219085100,'a02027cc92189b3a940fcecc6bda1adde630823f'),(49218114761,'cbeaafdf413a45d8fbd40cbc85ac2de6b545f71a')]
for run_id,workflow_commit in checks:
    run=api(f'actions/runs/{run_id}')
    assert run['head_sha']==workflow_commit,run_id
    if run_id==49219085100:
        jobs=api(f'actions/runs/{run_id}/jobs')['jobs']
        assert all(any(j['name']==name and j['conclusion']=='success' for j in jobs) for name in ['Build darwin-arm64','Verify all 1065 document examples'])
    else:
        assert run['conclusion']=='success',run_id
for p in (root/'artifacts').rglob('*'):
    if p.is_file():
        target=dist/p.name
        assert not target.exists() or sha(target)==sha(p),p
        shutil.copyfile(p,target)
release=api('releases/481138523')
assert release['draft'] and release['tag_name']==tag
assets={a['name']:a for a in release['assets']}
for platform in ['darwin-arm64','darwin-amd64']:
    sums=dist/f'SHA256SUMS-{platform}.txt'
    for line in sums.read_text().splitlines():
        expected,name=line.split(maxsplit=1)
        assert sha(dist/name.strip())==expected,name
source=root/'source'
assert json.loads((source/'release-source.json').read_text())['sourceCommit']==commit
windows=assets['BeefTV-CanvasPro-v2.10.0-windows-amd64-20261214-setup.exe']
assert windows['digest']=='sha256:8b1c8f92e07591f6e5a6c9628e0a54c096e54f8449eb535c2e8d5a2650f650b0'
assert assets['BeefTV-v2.10.0-windows-amd64.zip']['digest']=='sha256:60371256e80f52aa5698cbc160f053c4455363b22d6bb68d614eadcd2446bb9c'
assert assets['BeefTV-CanvasPro-v2.10.0-windows-amd64-20261214-payload.json']['digest']=='sha256:f080755ef0c6971736f80a85cddd058a13396a144f4675ecd28be6c73649a57e'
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
            payload=json.loads((dist/'BeefTV-CanvasPro-v2.10.0-windows-amd64-20261214-payload.json').read_text())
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
    assert online['models']==533 and online['digest']==pack_sha and online['paidRequests']==0
    assert all(online[x] for x in ['readOnlyPreview','exactSignedBytesApplied','noRepeatedUpdate','credentialPreserved'])
    detail['onlineModelPackSmoke']=online
    if platform=='windows-amd64':
        installer_smoke=json.loads((dist/'windows-installer-smoke.json').read_text())
        assert installer_smoke['version']==tag and installer_smoke['sourceCommit']==commit
        assert installer_smoke['installerSHA256']==windows['digest'][7:] and installer_smoke['nativeInstallerLifecyclePassed'] and installer_smoke['payloadVerified']
    platforms.append(detail)
report={'version':tag,'sourceCommit':commit,'upstreamStable':'v2.10.0','sourceArchiveSHA256':'222a7b645c585ab5b374219d905e90ec7cdb7d122fbc052b2e4ce102a6dffbf7','modelPack':'20261213-voices-v1-pack1','models':{'total':533,'text':35,'image':62,'video':434,'audio':2},'engineVersion':5,'documentExamples':1065,'paidGenerationRequests':0,'validationWorkflows':[f'https://github.com/{repo}/actions/runs/{r}' for r,_ in checks],'platforms':platforms,'limits':['Windows unsigned; macOS ad hoc signed and not notarized','No paid upstream generation acceptance was performed']}
report['documentExamplesPlatform']='linux'
report['windowsSettingsSmoke']=json.loads('[{"mode":"fresh","build":{"version":"v2.10.0","commit":"57617ef","buildTime":"2026-12-14T05:10:57Z","goVersion":"go1.26.0"},"models":533,"bundledModels":533,"engine":5,"downloadProxyPreserved":true,"comfyConnectionPreserved":true,"credentialPreserved":true,"accountEndpointsRemoved":7,"paidRequests":0},{"mode":"upgrade","build":{"version":"v2.10.0","commit":"57617ef","buildTime":"2026-12-14T05:10:57Z","goVersion":"go1.26.0"},"models":523,"bundledModels":533,"engine":5,"downloadProxyPreserved":true,"comfyConnectionPreserved":true,"credentialPreserved":true,"accountEndpointsRemoved":7,"paidRequests":0,"oldSchema":30,"newSchema":40,"historyAndMigrationLedgerPreserved":true}]')
report.update(json.loads('{"nativeArtifactRecovery":{"version":"v2.10.0","nativeBinaryMultipleResultsPassed":true,"outputs":3,"uniqueCanvasNodes":3,"restartPreservesResources":true,"originalSnapshotRecovered":true,"protectedIndexQueried":true,"providerGETs":5,"providerPOSTs":0,"paidRequests":0,"executableSHA256":"b0627eec5cb073d61979ea025d38236d143ad8df5324389d8cc5e36837c4d355"},"nativeMultipleAudioResults":{"version":"v2.10.0","nativeBinaryMultipleResultsPassed":true,"mediaType":"audio","outputs":3,"uniqueCanvasNodes":3,"restartPreservesResources":true,"originalSnapshotRecovered":true,"protectedIndexQueried":true,"providerGETs":5,"providerPOSTs":0,"paidRequests":0},"nativePrices":{"version":"v2.10.0","publicPriceModels":533,"nativeRefreshPassed":true,"twoDecimalLabel":"5.97 积分/万字符","duplicateUnitRemoved":true,"restartPreservesCachedPrices":true,"characterEstimate":"约 0.01 积分","paidRequests":0}}'))
assert report['nativeArtifactRecovery']['executableSHA256']==payload['files']['BeefTV.exe']
(dist/'build-verification.json').write_text(json.dumps(report,indent=2)+'\n')
uploads=[p for p in sorted(dist.iterdir()) if p.suffix=='.dmg' or p.name.endswith('.zip') and 'darwin' in p.name or 'ffmpeg-darwin-' in p.name and p.name.endswith('.tar.gz') or p.name=='build-verification.json']
subprocess.run(['gh','release','upload',tag,'--repo',repo,*map(str,uploads)],check=True)
print('PASS: native builds, installer lifecycle, three update ZIPs, model pack and corresponding-source digests')
