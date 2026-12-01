import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import time
import urllib.request

parser = argparse.ArgumentParser()
parser.add_argument('--platform', required=True, choices=['darwin-arm64', 'darwin-amd64'])
args = parser.parse_args()
platform = args.platform
repo = 'Namm-star/BeefTV-CanvasPro'
run = '46621416837'
source_commit = 'c90517d1d988a20c162e4008c617af4919a13fae'
required = ['Native protocol and workspace verification', 'Verify bundled assistant and source notices',
    'Build native macOS application', 'Package native DMG', 'Verify signatures and record Gatekeeper assessment',
    'Test CanvasPro native startup and existing settings', 'Test installer lifecycle and preserved user data']
deadline = time.monotonic() + 2400
while True:
    jobs = json.loads(subprocess.check_output(['gh', 'api', f'repos/{repo}/actions/runs/{run}/jobs'], text=True))['jobs']
    job = next(item for item in jobs if item['name'] == 'Build ' + platform)
    if job['status'] == 'completed':
        break
    if time.monotonic() > deadline:
        raise RuntimeError('Native qualification did not finish')
    time.sleep(20)
steps = {item['name']: item for item in job['steps']}
assert all(steps[name]['conclusion'] == 'success' for name in required)
failed = [item['name'] for item in job['steps'] if item['conclusion'] == 'failure']
assert failed == ['Name release installer and checksums'], failed
assert steps['Run actions/upload-artifact@v4']['conclusion'] == 'success'
artifact = Path('qualified-artifact')
subprocess.run(['gh', 'run', 'download', run, '-R', repo, '--name', 'canvaspro-' + platform, '--dir', str(artifact)], check=True)
images = list(artifact.glob('*.dmg'))
assert len(images) == 1
original = images[0]
assert original.name in [f'BeefTV-v2.6.3-{platform}.dmg', f'BeefTV-CanvasPro-v2.6.3-{platform}-20261201.dmg']
out = Path('dist')
out.mkdir()
mount = Path('mounted').resolve()
subprocess.run(['hdiutil', 'attach', '-readonly', '-nobrowse', '-mountpoint', str(mount), str(original.resolve())], check=True)


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


try:
    app = mount / 'BeefTV.app'
    subprocess.run(['codesign', '--verify', '--deep', '--strict', str(app)], check=True)
    runtime = app / 'Contents/Resources/agent-host/media-runtime'
    notices = json.loads((app / 'Contents/Resources/agent-host/licenses/sources.json').read_text())
    component = next(item for item in notices['components'] if item['id'] == 'ffmpeg-' + platform)
    source = component['source']
    assert source['name'] == f'BeefTV-v2.6.3-ffmpeg-{platform}-sources.tar.gz'
    assert source['url'] == f'https://github.com/{repo}/releases/download/v2.6.3-canvaspro.20261201/' + source['name']
    facts = json.loads((runtime / 'manifest.json').read_text())
    assert facts['sourceCommit'] == '894da5ca7d'
    assert facts['sourceSHA256'] == '06cd2ab358134bd99e6f43b1792143e153a5b409ff1c0c88a1cf5ff9b1ea52f8'
    raw_source = Path('ffmpeg-source.tar.gz')
    urllib.request.urlretrieve('https://codeload.github.com/FFmpeg/FFmpeg/tar.gz/894da5ca7d', raw_source)
    assert sha(raw_source) == facts['sourceSHA256']
    packet = out / source['name']
    subprocess.run(['python', 'source/scripts/package-macos-media-source.py', '--source', str(raw_source),
        '--runtime', str(runtime), '--target', platform.replace('-', '/'), '--output', str(packet)], check=True)
    assert sha(packet) == source['sha256'] and packet.stat().st_size == source['size'], 'Reproduced packet differs from signed application notice'
    wasm = next(item for item in notices['components'] if item['id'] == 'ffmpeg-wasm')['source']
    assert wasm and wasm['name'] == 'BeefTV-v2.6.3-ffmpeg-wasm-sources.tar.gz'
finally:
    subprocess.run(['hdiutil', 'detach', str(mount)], check=True)
release = out / f'BeefTV-CanvasPro-v2.6.3-{platform}-20261201.dmg'
shutil.copy2(original, release)
assert sha(release) == sha(original)
for pattern in ['*smoke*.json', 'signature-*.txt', 'gatekeeper-*.txt']:
    for path in artifact.glob(pattern):
        shutil.copy2(path, out / path.name)
receipt = {'platform': platform, 'sourceCommit': source_commit, 'qualificationRun': int(run),
    'qualificationJob': job['id'], 'qualificationStepsPassed': required,
    'onlyQualificationFailure': failed[0], 'applicationBytesUnchanged': True,
    'installerSHA256': sha(release), 'correspondingMediaSourcesMatchEmbeddedNotice': True,
    'mediaSource': source, 'wasmSource': wasm, 'paidRequests': 0}
(out / ('artifact-finalization-' + platform + '.json')).write_text(json.dumps(receipt, indent=2) + '\n')
(out / ('SHA256SUMS-' + platform + '.txt')).write_text(''.join(sha(path) + '  ' + path.name + '\n' for path in [release, packet]))
print('PASS: native-qualified installer unchanged; media sources reproduce exact embedded hash; final filenames and checksums complete')
