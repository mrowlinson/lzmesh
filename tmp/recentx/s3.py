#!/usr/bin/env python3
import subprocess, os
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/recentx"
P=D+"/probe"
def run(data,name):
    p=os.path.join(D,f"in_{name}.bin"); open(p,'wb').write(data)
    r=subprocess.run([P,p,"0xe05"],capture_output=True,text=True)
    open(os.path.join(D,f"out_{name}.txt"),'w').write(r.stdout)
    return r.stdout
def show(name,out):
    print(f"=== {name} ===")
    for l in out.splitlines():
        if l.startswith("inlen") or l.startswith("block") or "footer" in l or "counts" in l or "tok[" in l or "dist[" in l or "bitstream" in l or "len substream" in l or "lit substream" in l or "tok substream" in l or "dist substream" in l or "enc hex" in l or "walk total" in l: print(l)
    print()

# distance D then run of new char (distance1 second match)
for p,base in [(2,b'AB'),(3,b'ABC'),(4,b'ABCD')]:
    data = base*10 + b'Z'*60
    out=run(data,f"d{p}_then_run")
    show(f"d{p}_then_run len={len(data)}",out)

# run then periodic
out=run(b'A'*50 + b'BC'*20, "run_then_d2")
show("run_then_d2",out)

# two different periods sequential, disjoint alphabets
out=run(b'AB'*15 + b'CD'*15, "d2a_then_d2b")
show("d2a_then_d2b (same distance 2, disjoint alpha)",out)

out=run(b'AB'*15 + b'CDE'*10, "d2_then_d3")
show("d2_then_d3",out)
