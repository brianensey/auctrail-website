"""shot.py SNAP path... : looks at pages. Prints the text and saves pictures to sv/."""
import sys; from lib import *; import subprocess
def load(n): sql('drop schema if exists auctrail_v2 cascade'); subprocess.run(['./snap.sh','load',n],check=True); sql('delete from sessions'); sessions()
if __name__=='__main__':
    load(sys.argv[1]); role='admin'
    with sync_playwright() as p:
        b=p.chromium.launch(); g=ctx(b,'admin',s=1).new_page()
        for i,u in enumerate(sys.argv[2:]):
            if u=='manager': g=ctx(b,'manager',s=1).new_page(); role=u; continue
            if u.startswith('tag:'): u='/assets/'+sql(f"select id from items where tag='{u[4:]}'")
            g.goto(B+u); g.wait_for_load_state('networkidle'); f=f'sv/{i:02d}.png'; g.screenshot(path=f,full_page=True); print('##',f,role,u)
