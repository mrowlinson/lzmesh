#!/usr/bin/env python3
"""gen + run probe over crafted inputs. prints summary lines."""
import subprocess, os, struct
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/recentx"
P=D+"/probe"
def run(data:bytes, name:str, level=0xE05):
    p=os.path.join(D,f"in_{name}.bin")
    open(p,'wb').write(data)
    r=subprocess.run([P,p,hex(level)],capture_output=True,text=True)
    out=r.stdout
    # save full
    open(os.path.join(D,f"out_{name}.txt"),'w').write(out)
    return out

def summary(name,out):
    print(f"=== {name} ===")
    for line in out.splitlines():
        if line.startswith("inlen") or line.startswith("block") or "footer" in line or "counts" in line or "tok[" in line or "dist[" in line or "bitstream" in line or "cursor" in line or "walk total" in line:
            print(line)
    print()

# 1a pure runs
for n in [21,22,23,100,1000]:
    out=run(b'A'*n,f"run{n}")
    summary(f"run{n}",out)
