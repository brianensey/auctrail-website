import sys,subprocess
from eng import *
import scripts_a
try: import scripts_b
except ImportError: scripts_b=None
SNAP={1:'s6',2:'setup'}
def run(ns):
    with sync_playwright() as p:
        b=p.chromium.launch()
        for n in ns:
            sql('drop schema if exists auctrail_v2 cascade'); subprocess.run(['./snap.sh','load',SNAP.get(n,f's{n}')],check=True); sql("delete from sessions"); sessions()
            getattr(scripts_a if n<7 else scripts_b,f'v{n}')(b)
            if 3<=n<=10: subprocess.run(['./snap.sh','save',f's{n+1}'],check=True)
if __name__=='__main__': run([int(x) for x in sys.argv[1:]])
