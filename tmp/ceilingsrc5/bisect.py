#!/usr/bin/env python3
"""bisect N->N+1 split thresholds for alph family."""
import subprocess, re, random, sys
DIR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ceilingsrc5"
PROBE=DIR+"/probe"
def gen(n, alph, seed, path):
    r=random.Random(seed)
    open(path,'wb').write(bytes(r.randrange(alph) for _ in range(n)))
def nblocks(path, sel=0xE05):
    p=subprocess.run([PROBE,path,hex(sel)],capture_output=True,text=True,cwd=DIR)
    m=re.search(r"nblocks=(\d+)",p.stdout)
    return int(m.group(1)) if m else -1
def probe_full(path, sel=0xE05):
    p=subprocess.run([PROBE,path,hex(sel)],capture_output=True,text=True,cwd=DIR)
    return p.stdout
def bisect(lo, hi, alph, seed, expect_lo, sel=0xE05, prefix="bis"):
    # lo has expect_lo blocks, hi has expect_lo+1; find last lo + first hi
    assert nblocks(mk(lo,alph,seed,prefix),sel)==expect_lo, f"lo {lo} not {expect_lo}"
    assert nblocks(mk(hi,alph,seed,prefix),sel)==expect_lo+1, f"hi {hi} not {expect_lo+1}"
    while hi-lo>1:
        mid=(lo+hi)//2
        nb=nblocks(mk(mid,alph,seed,prefix),sel)
        print(f"  mid={mid} nb={nb} lo={lo} hi={hi}",flush=True)
        if nb==expect_lo: lo=mid
        else: hi=mid
    return lo,hi
def mk(n,alph,seed,prefix):
    path=f"{DIR}/{prefix}_{n}.bin"
    gen(n,alph,seed,path)
    return path
if __name__=="__main__":
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument("--alph",type=int,default=96); ap.add_argument("--seed",type=int,default=1234)
    ap.add_argument("--sel",type=lambda x:int(x,0),default=0xE05)
    ap.add_argument("--lo",type=int,required=True); ap.add_argument("--hi",type=int,required=True)
    ap.add_argument("--exp",type=int,required=True); ap.add_argument("--prefix",default="bis")
    a=ap.parse_args()
    lo,hi=bisect(a.lo,a.hi,a.alph,a.seed,a.exp,a.sel,a.prefix)
    print(f"THRESHOLD alph={a.alph} seed={a.seed} sel={hex(a.sel)}: last{ a.exp}={lo} first{a.exp+1}={hi}")
    for n in (lo,hi):
        out=probe_full(f"{DIR}/{a.prefix}_{n}.bin",a.sel)
        open(f"{DIR}/{a.prefix}_{n}.log","w").write(out)
        print(f"--- n={n} ---")
        for line in out.splitlines():
            if line.startswith("block=") or "footer" in line or "toks" in line or "lens" in line or line.startswith("dssum") or line.startswith("dec=") or line.startswith("in="):
                print(line)
