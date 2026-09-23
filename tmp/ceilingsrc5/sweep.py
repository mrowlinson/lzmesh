#!/usr/bin/env python3
"""sweep sizes for alph family, record nblocks + tots. Uses probe binary."""
import subprocess, re, os, sys
DIR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ceilingsrc5"
PROBE=DIR+"/probe"
def gen_alph(path, n, alph, seed):
    import random
    r=random.Random(seed)
    b=bytes(r.randrange(alph) for _ in range(n))
    open(path,'wb').write(b)
def probe(path, sel=0xE05):
    p=subprocess.run([PROBE,path,hex(sel)],capture_output=True,text=True,cwd=DIR)
    out=p.stdout+p.stderr
    blocks=[]
    for m in re.finditer(r"block=(\d+) tag=COMP pos=(\d+) ds=(\d+) bo=(\d+) fo=(\d+) blen=(\d+) out_off=(\d+)\n\s+footer flags=(0x[0-9a-f]+)\(m(\d)/(\d)/(\d)/(\d) rsv\w+\) tc=(\d+) lc=(\d+) litc=(\d+) dc=(\d+) tot=(\d+) sum=(\d+) budget=(\d+) sum-bud=(-?\d+)",out):
        blocks.append({k:v for k,v in zip(["bi","pos","ds","bo","fo","blen","out_off","flags","ml","mt","mlen","md","tc","lc","litc","dc","tot","sum","bud","sd"],m.groups())})
    # RAW blocks
    for m in re.finditer(r"block=(\d+) tag=RAW pos=(\d+) ds=(\d+) blen=(\d+) out_off=(\d+)",out):
        blocks.append({"bi":m.group(1),"tag":"RAW","ds":m.group(3)})
    m2=re.search(r"dssum=(\d+) in=(\d+) (\w+) nblocks=(\d+)",out)
    dssum,nblocks=None,None
    if m2: dssum,nblocks=m2.group(1),m2.group(4)
    m3=re.search(r"dec=(\d+) match=(\d)",out)
    dec,match=(m3.group(1),m3.group(2)) if m3 else ("?","?")
    m4=re.search(r"in=(\d+) enc=(\d+)",out)
    inl,enl=(m4.group(1),m4.group(2)) if m4 else ("?","?")
    return {"blocks":blocks,"dssum":dssum,"nblocks":int(nblocks) if nblocks else -1,"dec":dec,"match":match,"in":inl,"enc":enl,"raw":out}
if __name__=="__main__":
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument("--alph",type=int,default=96)
    ap.add_argument("--seed",type=int,default=1234)
    ap.add_argument("--sel",type=lambda x:int(x,0),default=0xE05)
    ap.add_argument("--sizes",nargs="+",type=int,required=True)
    ap.add_argument("--prefix",default="sw")
    a=ap.parse_args()
    print(f"# alph={a.alph} seed={a.seed} sel={hex(a.sel)}")
    for n in a.sizes:
        path=f"{DIR}/{a.prefix}_{n}.bin"
        gen_alph(path,n,a.alph,a.seed)
        r=probe(path,a.sel)
        tots=[b.get("tot","RAW") for b in r["blocks"]]
        sums=[b.get("sum","-") for b in r["blocks"]]
        dss=[b.get("ds","?") for b in r["blocks"]]
        print(f"n={n} nblocks={r['nblocks']} enc={r['enc']} ds={dss} tots={tots} sums={sums} match={r['match']}",flush=True)
