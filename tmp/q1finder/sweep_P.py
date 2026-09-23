#!/usr/bin/env python3
"""sweep_P.py — broad absolute-P sweep, fixed seeds."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run_cell import run_one
ROOT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder"
Ps=list(range(200,6001,200))+[1000,1200,188,1188,2000,4000]
Ps=sorted(set(Ps))
seeds=[1,2,3,4]
for P in Ps:
    for s in seeds:
        N=8000
        if P+12+130>=N and P>5000:
            N=8000
        # ensure plant fits: need P-40>=0 and P+12<N
        if P-40<0 or P+12>=N: continue
        cn=f"SWEEP-P{P}-s{s}"
        try:
            r=run_one(cn,N,P,12,40,12,s,trials=7)
            print(f"{cn} enc={r.get('enc')} ns={r.get('ns_min')} verdict={r.get('verdict')} ties={r.get('ties9')}",flush=True)
        except Exception as e:
            print(f"{cn} ERROR {e!r}",flush=True)
    print(f"CHECKPOINT SWEEP P={P} done",flush=True)
