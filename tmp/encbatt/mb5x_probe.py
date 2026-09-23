#!/usr/bin/env python3
"""R5x: corpus-exact pattern probes (alphabet/period/sparse/textlike multi)."""
import subprocess, random, sys, os
PR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
sys.path.insert(0, os.path.join(PR,"tests/battery"))
from battery import gen_input
def enc(cli,sel,data):
    p=subprocess.run([PR+"/"+cli,"enc",format(sel,"x")],input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=120)
    return p.returncode,p.stdout
fails=0;tot=0
def chk(name,d,sel=0xe00):
    global fails,tot
    tot+=1
    rc1,o=enc("oracle_probe",sel,d);rc2,p=enc("port_cli",sel,d)
    if o!=p:
        fails+=1
        print(f"DIFF {name} n={len(d)} ol={len(o)} pl={len(p)} o0={o[:1].hex()} p0={p[:1].hex()}")
        return False
    return True
for seed in (0,1,2,3):
    rng=random.Random(1000+seed)
    for pat in ("alphabet","period","sparse","textlike","random","run"):
        for size in (20000,100000):
            # reseed per cell like corpus rng sequence is overkill; just sample
            d=gen_input(random.Random(1000+seed*131+hash(pat)%97+size),size,pat)
            chk(f"seed{seed}-{pat}-{size}",d)
print(f"== {tot-fails}/{tot} IDENT ==")
