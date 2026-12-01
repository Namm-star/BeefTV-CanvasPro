import argparse
import hashlib
import json
import os
from pathlib import Path
import secrets
import socket
import subprocess
import tempfile
import time
import urllib.error
import urllib.request

parser=argparse.ArgumentParser()
parser.add_argument('--app',type=Path,required=True)
parser.add_argument('--source-commit',required=True)
parser.add_argument('--report',type=Path,required=True)
args=parser.parse_args()
expected_version='20261130-suanli-v2-pack1'
expected_hash='cef726dd24379b4594e84af1c85346a486076e6fc52d08132988e5204cb14c0b'
pack=args.app/'Contents/Resources/agent-host/model-docs/CanvasPro-model-pack.json'
assert hashlib.sha256(pack.read_bytes()).hexdigest()==expected_hash
assert (pack.parent/'CanvasPro-api-guide.md').is_file()
assert (args.app/'Contents/Resources/agent-host/runtime/bin/node').is_file()
results=[]
with tempfile.TemporaryDirectory(prefix='beeftv-canvaspro-smoke-') as directory:
    root=Path(directory)
    for mode in ['fresh','upgrade']:
        data=root/mode
        data.mkdir()
        (data/'local-model-config.json').write_text(json.dumps({'channels':[
            {'id':'beeftv','pinned':True,'apiKey':'retired-fixture-key','models':['old']},
            {'id':'canvaspro','name':'CanvasPro API','baseUrl':'https://api.canvasproai.com','apiKey':'local-fixture-key','enabled':True,'models':[]},
            {'id':'comfy','name':'ComfyUI','baseUrl':'http://127.0.0.1:8188','apiKey':'','models':[]}]}))
        previous=None
        if mode=='upgrade':
            previous=json.loads(pack.read_bytes())
            previous['document_version']='acceptance-existing-import'
            previous=json.dumps(previous).encode()
            (data/'model-contracts').mkdir()
            (data/'model-contracts/canvaspro.json').write_bytes(previous)
        with socket.socket() as server:
            server.bind(('127.0.0.1',0));port=server.getsockname()[1]
        token=secrets.token_hex(24)
        env=dict(os.environ,CANVAS_DESKTOP_DATA_DIR=str(data),CANVAS_DESKTOP_BACKEND_ADDR=f'127.0.0.1:{port}',CANVAS_DESKTOP_LAUNCH_TOKEN=token)
        env.pop('CANVAS_BACKEND_DATA_DIR',None)
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        def request(path,method='GET'):
            req=urllib.request.Request(f'http://127.0.0.1:{port}/api/'+path,headers={'X-Desktop-Token':token,'Content-Type':'application/json'},method=method,data=b'{}' if method=='POST' else None)
            with opener.open(req,timeout=15) as response:
                body=json.load(response)
                assert body['code']==0
                return body['data']
        with (root/f'{mode}.log').open('w') as log:
            process=subprocess.Popen([str(args.app/'Contents/MacOS/BeefTV'),'--data-dir='+str(data)],env=env,stdout=log,stderr=log)
            try:
                deadline=time.monotonic()+90
                while time.monotonic()<deadline:
                    assert process.poll() is None,'Native app exited before readiness'
                    try:
                        if request('health/ready')['ready']:break
                    except (OSError,ValueError):pass
                    time.sleep(.5)
                else:raise RuntimeError('Native app readiness timed out')
                version=request('system/version')
                assert version['build']['commit']==args.source_commit[:7],version['build']
                status=request('workspace/model-pack')
                assert status['bundledVersion']==expected_version and status['models']==421,status
                assert request('workspace/model-pack/format')['engineVersion']==3
                bundled=request('workspace/model-pack/bundled')
                assert bundled['document_version']==expected_version and len(bundled['models'])==421
                config=request('workspace/model-config')['config']
                channels={x['id']:x for x in config['channels']}
                assert 'beeftv' not in channels and 'beefapi' not in channels
                assert channels['canvaspro']['apiKey']=='local-fixture-key'
                assert channels['comfy']['baseUrl']=='http://127.0.0.1:8188'
                if previous:
                    assert (data/'model-contracts/canvaspro.json').read_bytes()==previous
                    assert status['version']=='acceptance-existing-import'
                else:assert status['version']==expected_version
                for method,path in [('GET','connection'),('POST','connection/start'),('POST','connection/open-wallet'),('POST','connection/models'),('GET','connection/topup/info'),('POST','connection/topup/checkout'),('POST','connection/topup/reconcile')]:
                    try:request('beeftv/'+path,method);raise AssertionError('Retired endpoint remains active')
                    except urllib.error.HTTPError as error:assert error.code==404
                results.append({'mode':mode,'models':421,'engine':3,'bundledPack':expected_version,'commit':version['build']['commit'],'accountEndpointsRemoved':7,'fixtureCredentialPreserved':True,'comfyConnectionPreserved':True,'paidRequests':0})
            finally:
                process.terminate()
                try:process.wait(timeout=15)
                except subprocess.TimeoutExpired:process.kill();process.wait(timeout=10)
args.report.write_text(json.dumps(results,indent=2)+'\n')
print('PASS: native CanvasPro pack, account removal, fixture settings and imported-pack preservation; no paid requests')
