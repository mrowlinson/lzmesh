#!/usr/bin/env python3
"""sweep n range, print nb + first-block over. usage: winsweep.py alph seed level lo hi"""
import sys
sys.path.insert(0,".")
from sweep import gen, probe
import os
D=os.path.dirname(os.path.abspath(__file__))
alph,seed,level,lo,hi=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
tmp=os.path.join(D,"win.bin")
for n in range(lo,hi+1):
    gen(alph,seed,n,tmp); c=probe(level,tmp)
    o0=c["over"][0] if c["over"] else None
    print(f"n={n} nb={c['nb']} sr={c['sr']} ds0={c['ds'][0] if c['ds'] else '-'} over0={o0[3]+'/'+o0[4] if o0 else '-'} sum0={o0[1] if o0 else '-'}",flush=True)
