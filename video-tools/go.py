import sys,importlib,subprocess,hashlib
from eng import *
def run(ns):
    with sync_playwright() as p:
        b=p.chromium.launch()
        for n in ns:
            snap={1:'s6',2:'setup',11:'s11p'}.get(n,f's{n}' if n>3 else 'story'); sql('drop schema if exists auctrail_v2 cascade'); subprocess.run(['./snap.sh','load',snap],check=True); sql("delete from sessions"); 
            for r in('admin','manager'): sql(f"insert into sessions(token_hash,user_id,expires_at) select '{hashlib.sha256((r+'x'*30).encode()).hexdigest()}',id,now()+interval '9 day' from users where role='{r}' order by created_at limit 1")
            m=importlib.import_module('scripts1' if n<3 else 'scripts3' if n>10 else 'scripts2'); getattr(m,f'v{n}')(b)
            if 3<=n<=10: subprocess.run(['./snap.sh','save',f's{n+1}'],check=True)
if __name__=='__main__': run([int(x) for x in sys.argv[1:]])
