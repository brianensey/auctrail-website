import hashlib,subprocess
from playwright.sync_api import sync_playwright
B='http://localhost:3200'
def sql(q):
    r=subprocess.run(['psql','-h','/tmp','-p','5544','-U','postgres','v','-Atqc','set search_path=auctrail_v2;'+q],capture_output=True,text=True)
    if r.returncode: raise SystemExit(r.stderr)
    return r.stdout.strip()
def sessions():
    ids={r:sql(f"select id from users where role='{r}' order by created_at limit 1") for r in('admin','manager')}; ids={r:i for r,i in ids.items() if i}
    for r in ids: sql(f"insert into sessions(token_hash,user_id,expires_at) values('{hashlib.sha256((r+'x'*30).encode()).hexdigest()}','{ids[r]}',now()+interval '9 day') on conflict do nothing")
    return ids
def ctx(b,r=None,w=1536,h=864,s=1.25,**k):
    c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=s,**k)
    if r: c.add_cookies([{'name':'auctrail_session','value':r+'x'*30,'url':B}])
    return c
