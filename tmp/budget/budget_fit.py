#!/usr/bin/env python3
"""budget_fit.py — fit footer sums against candidate budgets.
Reads foot output files, computes residuals.
Candidate budgets: B0, B1=2*B0, Bmax (cap from idx>=2).
Candidate spending metrics:
  S1 = tok+lenc+litc+5*distc
  S2 = tok+lenc+litc+1*distc (no weight)
  S3 = litc only
  S4 = tok+lenc+litc+4*distc, +6*distc etc to test weight
"""
import subprocess, os, re, sys, glob
DIR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/budget"
FOOT=os.path.join(DIR,"foot")
def foot_of(path):
    p=subprocess.run([FOOT,path],capture_output=True,text=True)
    return p.stdout
def parse_foot(out):
    rows=[]
    for line in out.splitlines():
        if re.match(r'\d+,0x01',line):
            parts=line.split(',')
            idx=int(parts[0]); ds=int(parts[3]); el=int(parts[6])
            flags=parts[7]; tok=int(parts[8]); lenc=int(parts[9]); litc=int(parts[10]); distc=int(parts[11])
            rows.append(dict(idx=idx,ds=ds,el=el,flags=flags,tok=tok,lenc=lenc,litc=litc,distc=distc))
    return rows

def budgets_for(nblocks,B0=16384,B1=32768,Bmax=62448):
    b=[]
    for i in range(nblocks):
        if i==0: b.append(B0)
        elif i==1: b.append(B1)
        else: b.append(Bmax)
    return b

def analyze(path,label):
    out=foot_of(path)
    rows=parse_foot(out)
    if not rows:
        print(f"{label}: no compressed blocks"); return
    n=len(rows)
    # last block is partial (covers remainder) — exclude from fit unless it is full?
    # Heuristic: exclude last block (it may be short). Report separately.
    Bs=budgets_for(n)
    print(f"=== {label} n={n} ===")
    for r,B in zip(rows,Bs):
        S1=r['tok']+r['lenc']+r['litc']+5*r['distc']
        print(f" blk{r['idx']} ds={r['ds']} el={r['el']} tok={r['tok']} lenc={r['lenc']} litc={r['litc']} distc={r['distc']} S1={S1} B={B} resid={S1-B} flags={r['flags']}")
    # residuals excluding last
    res=[ (rows[i]['tok']+rows[i]['lenc']+rows[i]['litc']+5*rows[i]['distc'])-Bs[i] for i in range(n-1)]
    if res:
        print(f"  residuals(excl last): {res} mean={sum(res)/len(res):.2f} maxabs={max(abs(x) for x in res)}")
    # also test weight variants on non-last
    for w in [1,4,5,6]:
        r2=[ (rows[i]['tok']+rows[i]['lenc']+rows[i]['litc']+w*rows[i]['distc'])-Bs[i] for i in range(n-1)]
        mae=sum(abs(x) for x in r2)/len(r2) if r2 else 0
        print(f"  weight {w}: MAE={mae:.1f} res={r2[:4]}")

if __name__=='__main__':
    # expects files already generated; generate if missing
    import pathlib
    tests=[
        ("sweep_s12345_a4_500000.bin","alpha4-500K-seed12345"),
        ("tmp_a128.bin","alpha128-500K-seed12345"),
    ]
    # add more alphas
    for al in [2,8,16,32,64,80,96,150,200]:
        fn=f"tmp_fit_a{al}.bin"
        fp=os.path.join(DIR,fn)
        if not os.path.exists(fp):
            subprocess.run([sys.executable,os.path.join(DIR,"gen.py"),'--seed','12345','--alpha',str(al),'--size','500000','--out',fp],check=True,capture_output=True)
        tests.append((fn,f"alpha{al}-500K-seed12345"))
    for fn,label in tests:
        analyze(os.path.join(DIR,fn),label)
