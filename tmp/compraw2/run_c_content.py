"""(c) content sweep at flip cells + (d) level sweep."""
import sys; sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw2")
from c2lib import *
s=sea()
print("# (c) content sweep P2000 sz38 (RAW-A) + P2001 sz38 (COMP-A) + P1540 R + P1539 C", flush=True)
for (p,sz,label) in [(2000,38,"flipRAW"),(2001,38,"flipCOMP"),(1540,38,"R1540"),(1539,38,"C1539"),(2000,41,"A41RAW"),(2000,39,"A39COMP")]:
    for kind in ["A","ZERO","FF","AB","ABC","INCR","RAND","COPY"]:
        isl=island_bytes(kind,sz,seed_extra=p)
        data=plant(s,p,isl)
        r=run_cell(f"c_{label}_P{p}_S{sz}_{kind}",data,0xE05,"logs")
        i=r["info"]
        print(f"{label} P{p} S{sz} {kind:4s} {i['verdict']} enc={i['elen']} {i['foot']} sha={r['h'].get('sha8','-')}", flush=True)
print("# (d) level sweep e00/e01/e05/e09 at flip cells", flush=True)
for (p,sz,label) in [(2000,38,"flipRAW"),(2001,38,"flipCOMP"),(1540,38,"R1540"),(1539,38,"C1539"),(2000,41,"A41RAW"),(2000,39,"A39COMP"),(2000,47,"A47RAW"),(2000,40,"A40COMP")]:
    for algo in [0xE00,0xE01,0xE05,0xE09]:
        data=plant(s,p,island_bytes("A",sz))
        r=run_cell(f"d_{label}_P{p}_S{sz}_{algo:03x}",data,algo,"logs")
        i=r["info"]
        print(f"{label} P{p} S{sz} {algo:03x} {i['verdict']} enc={i['elen']} {i['foot']} sha={r['h'].get('sha8','-')}", flush=True)
