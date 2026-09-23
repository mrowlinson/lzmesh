"""finish 2073..2080 (truncated by head SIGPIPE)."""
import sys; sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw2")
from c2lib import *
s=sea(); SZ=38
for p in range(2073,2081):
    data=plant(s,p,island_bytes("A",SZ))
    r=run_cell(f"b_fine_P{p}_S{SZ}",data,0xE05,"logs")
    i=r["info"]
    print(f"P{p} {i['verdict']} enc={i['elen']} {i['foot']} sha={r['h'].get('sha8','-')}", flush=True)
