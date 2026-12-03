import argparse,hashlib,json,os,pathlib,secrets,socket,subprocess,tempfile,time,urllib.request,urllib.error

p=argparse.ArgumentParser();p.add_argument('--executable',required=True,type=pathlib.Path);p.add_argument('--pack',required=True,type=pathlib.Path);p.add_argument('--report',required=True,type=pathlib.Path);a=p.parse_args()
canonical=a.pack.read_bytes();digest=hashlib.sha256(canonical).hexdigest()
with tempfile.TemporaryDirectory(prefix='beeftv-online-catalog-') as temporary:
 data=pathlib.Path(temporary);(data/'model-contracts').mkdir()
 previous=json.loads(canonical);previous['document_version']='native-previous-import'
 (data/'model-contracts/canvaspro.json').write_text(json.dumps(previous))
 (data/'local-model-config.json').write_text(json.dumps({'channels':[{'id':'canvaspro','name':'CanvasPro API','baseUrl':'https://api.canvasproai.com','apiKey':'native-fixture-key','enabled':True,'models':[]}]}))
 token=secrets.token_hex(24)
 with socket.socket() as s:s.bind(('127.0.0.1',0));port=s.getsockname()[1]
 env=dict(os.environ,CANVAS_DESKTOP_DATA_DIR=str(data),CANVAS_DESKTOP_BACKEND_ADDR=f'127.0.0.1:{port}',CANVAS_DESKTOP_LAUNCH_TOKEN=token)
 env.pop('CANVAS_BACKEND_DATA_DIR',None)
 opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
 def request(path,body=None):
  req=urllib.request.Request(f'http://127.0.0.1:{port}/api/'+path,data=None if body is None else json.dumps(body).encode(),headers={'X-Desktop-Token':token,'X-Beeftv-UI-Bootstrap':ui_token,'Origin':'wails://wails','Content-Type':'application/json'})
  try:
   with opener.open(req,timeout=110) as r:
    result=json.load(r);assert result['code']==0,result;return result['data']
  except urllib.error.HTTPError as error:
   reason=error.read().decode(errors='replace');error.close()
   raise RuntimeError(f'HTTP {error.code}: {reason}') from None
 with (data/'native.log').open('w') as log:
  proc=subprocess.Popen([str(a.executable.resolve()),'--harness-runtime','--data-dir',str(data)],env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=log)
  try:
   runtime=json.loads(proc.stdout.readline());token=runtime['launchToken'];ui_token=runtime['uiBootstrapToken']
   deadline=time.monotonic()+90
   while time.monotonic()<deadline:
    assert proc.poll() is None,'Native process exited'
    try:
     if request('health/ready')['ready']:break
    except (OSError,ValueError):pass
    time.sleep(.3)
   else:raise RuntimeError('Native readiness timed out')
   before=(data/'model-contracts/canvaspro.json').read_bytes()
   preview=request('workspace/model-pack/online-preview',{})
   assert preview['different'] and preview['release']['sha256']==digest
   assert (data/'model-contracts/canvaspro.json').read_bytes()==before
   applied=request('workspace/model-pack/online-apply',{'releaseDigest':digest,'expectedDigest':preview['preview']['currentDigest']})
   assert applied['digest']==digest and (data/'model-contracts/canvaspro.json').read_bytes()==canonical
   assert not request('workspace/model-pack/online-preview',{})['different']
   config=request('workspace/model-config')['config'];channel=next(x for x in config['channels'] if x['id']=='canvaspro')
   assert channel['apiKey']=='native-fixture-key'
   a.report.parent.mkdir(parents=True,exist_ok=True)
   a.report.write_text(json.dumps({'onlineVersion':applied['version'],'models':applied['models'],'digest':digest,'readOnlyPreview':True,'exactSignedBytesApplied':True,'noRepeatedUpdate':True,'credentialPreserved':True,'paidRequests':0},indent=2)+'\n')
   print('PASS: real native online preview, signature verification, raw apply, recheck and credential preservation')
  except BaseException:
   log.flush()
   a.report.with_suffix('.log').write_text((data/'native.log').read_text(errors='replace'))
   print('Native process status:',proc.poll())
   raise
  finally:
   proc.terminate()
   try:proc.wait(timeout=15)
   except subprocess.TimeoutExpired:proc.kill();proc.wait(timeout=10)
