"""(b-fine) step1 around flips sz38."""
import sys; sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw2")
from c2lib import *
s=sea(); SZ=38
wins=[(1525,1555),(1570,1605),(1720,1780),(1795,1830),(1920,1960),(1970,2030),(2045,2080)]
for lo,hi in wins:
    print(f"# win {lo}..{hi} step1 sz38", flush=True)
    for p in range(lo,hi+1):
        data=plant(s,p,island_bytes("A",SZ))
        r=run_cell(f"b_fine_P{p}_S{SZ}",data,0xE05,"logs")
        i=r["info"]
        # compact line: pos verdict enc lit
        print(f"P{p} {i['verdict']} enc={i['elen']} {i['foot']} sha={r['h'].get('sha8','-')}", flush=True)
