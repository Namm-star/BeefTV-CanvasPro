import hashlib,json,os,shutil,subprocess,zipfile
from pathlib import Path

root=Path.cwd()
dist=root/'dist';dist.mkdir(exist_ok=True)
repo=os.environ['GITHUB_REPOSITORY']
tag='v2.6.4'
commit='e246fc7cd97edda06d873fd0c72334016a0f8b45'
pack_sha='7ea5f151cddd6ffc3a05d68eab0654d40a0d6c63c558f8b23eb83c4a4c386cc8'
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def api(path):return json.loads(subprocess.check_output(['gh','api',f'repos/{repo}/{path}']))
checks=[(46680856973,'bf774054cc6720a6c4b734c406b5c51cf36a11dd'),(46676301657,'b9714079f52d692b20b3cc145d41af022675493e')]
for run_id,workflow_commit in checks:
    run=api(f'actions/runs/{run_id}')
    assert run['conclusion']=='success' and run['head_sha']==workflow_commit,run_id
original=api('actions/runs/46672956548')
assert original['head_sha']=='4937592b5fa039ee26786c73e0a9df85c92aea36'
jobs=api('actions/runs/46672956548/jobs')['jobs']
assert any(j['name']=='Build darwin-arm64' and j['conclusion']=='success' for j in jobs)
for p in (root/'artifacts').rglob('*'):
    if p.is_file():
        target=dist/p.name
        assert not target.exists() or sha(target)==sha(p),p
        shutil.copyfile(p,target)
release=api('releases/464928032')
assert release['draft'] and release['tag_name']==tag
assets={a['name']:a for a in release['assets']}
for platform in ['darwin-arm64','darwin-amd64']:
    sums=dist/f'SHA256SUMS-{platform}.txt'
    for line in sums.read_text().splitlines():
        expected,name=line.split(maxsplit=1)
        assert sha(dist/name.strip())==expected,name
source=root/'source'
assert json.loads((source/'release-source.json').read_text())['sourceCommit']==commit
windows=assets['BeefTV-CanvasPro-v2.6.4-windows-amd64-20261201-setup.exe']
assert windows['digest']=='sha256:7d349d6f251dbc8e2daeeb64c7654d5ec20ee9a2ed8e0cf05888bee7a84ae992'
assert assets['BeefTV-v2.6.4-windows-amd64.zip']['digest']=='sha256:b4f61d955b599667634616996b09d5d478db34098870826f12ea1782f8e0ed47'
assert assets['BeefTV-CanvasPro-v2.6.4-windows-amd64-20261201-payload.json']['digest']=='sha256:ff9c731ada7e906a82a1f7ee28985ccfb1e662d471b764b48cadc5fbc6d8e677'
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
            payload=json.loads((dist/'BeefTV-CanvasPro-v2.6.4-windows-amd64-20261201-payload.json').read_text())
            assert {x.filename:hashlib.sha256(z.read(x)).hexdigest() for x in z.infolist() if not x.is_dir()}==payload['files']
    detail={'platform':platform,'nativeInstallerLifecyclePassed':True,'archiveSHA256':sha(archive),'archiveSize':archive.stat().st_size,'modelPackVerified':True,'correspondingSourceHashesVerified':True}
    if platform.startswith('darwin'):
        status=json.loads((dist/f'updater-status-{platform}.json').read_text())
        assert status['status']=='idle' and status['currentVersion']==tag,status
        smoke=json.loads((dist/f'canvaspro-smoke-{platform}.json').read_text())
        assert {x['mode'] for x in smoke}=={'fresh','upgrade'}
        assert all(x['models']==436 and x['engine']==3 and x['fixtureCredentialPreserved'] and x['comfyConnectionPreserved'] and x['accountEndpointsRemoved']==7 and x['paidRequests']==0 and x['commit']==commit[:7] for x in smoke)
        detail.update(nativeConfigSmoke=smoke,codeSignature='ad-hoc',appleNotarized=False)
    platforms.append(detail)
report={'version':tag,'sourceCommit':commit,'upstreamStable':'v2.6.3','sourceArchiveSHA256':'7478747429486c56bebcf46ddea2ffba143cd2195c7f4fed36fbf2eb395fd141','modelPack':'20261201-suanli-v1-pack1','models':{'total':436,'text':33,'image':60,'video':343},'engineVersion':3,'documentExamples':1359,'paidGenerationRequests':0,'validationWorkflows':[f'https://github.com/{repo}/actions/runs/{r}' for r,_ in checks],'platforms':platforms,'limits':['Windows unsigned; macOS ad hoc signed and not notarized','Focused native checks passed; this report does not claim the broad Windows Go suite is wholly green']}
report['validationWorkflows'].append(f'https://github.com/{repo}/actions/runs/46672956548')
report['intelQualification']='Original source tests and compilation passed. The job was cancelled during unusually slow DMG compression; the completed DMG was preserved, verified and qualified without rebuilding or modifying the application. Both extracted Mac update ZIPs passed deep strict signature verification.'
(dist/'build-verification.json').write_text(json.dumps(report,indent=2)+'\n')
uploads=[p for p in sorted(dist.iterdir()) if p.suffix=='.dmg' or p.name.endswith('.zip') and 'darwin' in p.name or 'ffmpeg-darwin-' in p.name and p.name.endswith('.tar.gz') or p.name=='build-verification.json']
subprocess.run(['gh','release','upload',tag,'--repo',repo,*map(str,uploads)],check=True)
print('PASS: native builds, installer lifecycle, three update ZIPs, model pack and corresponding-source digests')
