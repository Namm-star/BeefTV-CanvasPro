import json,os,subprocess
repo=os.environ['GITHUB_REPOSITORY']
def api(path):return json.loads(subprocess.check_output(['gh','api','repos/'+repo+'/'+path]))
run=api('actions/runs/48501115425')
assert run['status']=='completed' and run['conclusion']=='failure' and run['head_sha']=='098c89184ead6dbad8fbfc2b296fbde5070a3dc1'
jobs=api('actions/runs/48501115425/jobs')['jobs']
required=['Native protocol and workspace verification','Verify bundled assistant and source notices','Build native macOS application','Package native DMG','Verify signatures and record Gatekeeper assessment','Test CanvasPro native startup and existing settings']
for name in ['Build darwin-arm64','Build darwin-amd64']:
 job=next(j for j in jobs if j['name']==name);steps={s['name']:s['conclusion'] for s in job['steps']}
 assert all(steps.get(step)=='success' for step in required),(name,steps)
 failures=[s['name'] for s in job['steps'] if s['conclusion']=='failure']
 assert failures==['Real signed online catalog preview, apply and recheck'],(name,failures)
print('Both native source builds, regressions, signatures and settings checks passed; completing the missing script stage against the same artifacts.')
