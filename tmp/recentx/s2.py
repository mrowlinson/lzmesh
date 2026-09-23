#!/usr/bin/env python3
import subprocess, os
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/recentx"
P=D+"/probe"
def run(data:bytes, name:str, level=0xE05):
    p=os.path.join(D,f"in_{name}.bin")
    open(p,'wb').write(data)
    r=subprocess.run([P,p,hex(level)],capture_output=True,text=True)
    out=r.stdout
    open(os.path.join(D,f"out_{name}.txt"),'w').write(out)
    return out
def summary(name,out):
    print(f"=== {name} ===")
    for line in out.splitlines():
        if line.startswith("inlen") or line.startswith("block") or "footer" in line or "counts" in line or "tok[" in line or "dist[" in line or "bitstream" in line or "len substream" in line or "lit substream" in line or "walk total" in line or "enc hex" in line:
            print(line)
    print()

# periodic patterns period p -> distance p
import string
for p in [2,3,4,5,6,7,8]:
    base = bytes([ord('A')+i for i in range(p)])
    data = base*30  # 60..240 bytes
    out=run(data,f"per{p}")
    summary(f"per{p} base={base} len={len(data)}",out)
