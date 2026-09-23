#!/usr/bin/env python3
"""fit_search.py — brute-force best-fit B0,B1,Bmax for S1 metric."""
import subprocess, os, re, sys
DIR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/budget"
FOOT=os.path.join(DIR,"foot")
def parse(path):
    p=subprocess.run([FOOT,path],capture_output=True,text=True)
    rows=[]
    for line in p.stdout.splitlines():
        if re.match(r'\d+,0x01',line):
            q=line.split(','); rows.append((int(q[0]),int(q[8]),int(q[9]),int(q[10]),int(q[11])))
    return rows  # idx,tok,lenc,litc,distc
# collect full (non-last) blocks from several files
files=["sweep_s12345_a4_500000.bin","tmp_a128.bin","tmp_fit_a2.bin","tmp_fit_a8.bin","tmp_fit_a16.bin","tmp_fit_a32.bin","tmp_fit_a64.bin"]
data=[]
for fn in files:
    rows=parse(os.path.join(DIR,fn))
    # exclude last (partial)
    for (idx,tok,lenc,litc,distc) in rows[:-1]:
        S1=tok+lenc+litc+5*distc
        data.append((idx,S1))
# group by idx class: 0,1,2+
g0=[s for i,s in data if i==0]; g1=[s for i,s in data if i==1]; g2=[s for i,s in data if i>=2]
print(f"n0={len(g0)} n1={len(g1)} n2={len(g2)}")
for name,g in [("B0",g0),("B1",g1),("Bmax",g2)]:
    g=sorted(g); print(f"{name} values: {g}")
    # try candidates around median
    import statistics
    med=statistics.median(g)
    print(f" {name} median={med} min={min(g)} max={max(g)}")
    best=None
    for cand in range(int(med)-20,int(med)+20):
        mae=sum(abs(x-cand) for x in g)/len(g)
        maxa=max(abs(x-cand) for x in g)
        if best is None or (mae,maxa)<(best[1],best[2]):
            best=(cand,mae,maxa)
    print(f" best {name}={best[0]} MAE={best[1]:.2f} maxabs={best[2]}")
    # also report MAE for Part-A-like values (but as candidates, not forced)
    for cand in [16384,16385,16391,32768,32771,62448,62449,62454,62464]:
        if (name=="B0" and cand<17000) or (name=="B1" and 32000<=cand<33000) or (name=="Bmax" and cand>60000):
            mae=sum(abs(x-cand) for x in g)/len(g); maxa=max(abs(x-cand) for x in g)
            print(f"   cand {cand}: MAE={mae:.2f} maxabs={maxa}")
