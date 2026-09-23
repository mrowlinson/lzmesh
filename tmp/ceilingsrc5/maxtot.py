#!/usr/bin/env python3
"""max-tot hunt: sweep alph/seed/n, report max COMP tot per cell."""
import subprocess, re, random
DIR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ceilingsrc5"
PROBE=DIR+"/probe"
def run(n, alph, seed, sel=0xE05):
    path=f"{DIR}/mt_{alph}_{seed}_{n}.bin"
    r=random.Random(seed)
    open(path,'wb').write(bytes(r.randrange(alph) for _ in range(n)))
    p=subprocess.run([PROBE,path,hex(sel)],capture_output=True,text=True,cwd=DIR)
    out=p.stdout
    tots=[]
    for m in re.finditer(r"footer flags=(0x[0-9a-f]+)\(m\d/\d/\d/\d rsv\w+\) tc=(\d+) lc=(\d+) litc=(\d+) dc=(\d+) tot=(\d+) sum=(\d+)",out):
        tots.append((int(m.group(6)),int(m.group(7)),m.group(2),m.group(3),m.group(4),m.group(5),m.group(1)))
    nb=re.search(r"nblocks=(\d+)",out)
    return (int(nb.group(1)) if nb else -1), tots, out
if __name__=="__main__":
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument("--n",type=int,default=200000)
    ap.add_argument("--sel",type=lambda x:int(x,0),default=0xE05)
    ap.add_argument("--alphs",nargs="+",type=int,default=[96])
    ap.add_argument("--seeds",nargs="+",type=int,default=list(range(1,11)))
    a=ap.parse_args()
    best=[]
    for alph in a.alphs:
        for seed in a.seeds:
            nb,tots,out=run(a.n,alph,seed,a.sel)
            mx=max(tots,key=lambda t:t[0]) if tots else (0,0,0,0,0,0,"-")
            print(f"alph={alph} seed={seed} n={a.n} nblocks={nb} max_tot={mx[0]} sum={mx[1]} tc={mx[2]} lc={mx[3]} litc={mx[4]} dc={mx[5]} {mx[6]}",flush=True)
            best.append((mx[0],alph,seed,mx))
    best.sort(reverse=True)
    print("TOP5:",best[:5])
