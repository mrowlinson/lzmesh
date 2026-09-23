#!/usr/bin/env python3
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
from tie1v2 import build_1v2
from tie0v1 import check_tie
from gen2a import run_enc, parse_one, replay_all
for (D1,D2,Dx) in [(24,12,32),(20,12,28),(24,12,28),(20,12,24)]:
    try:
        data,P,S1,S2,Ls,pairs=build_1v2(D1,D2,Dx=Dx,L=4)
        a0,a1,c0,c1,b0,b1=check_tie(data,P,D1,D2,4)
        ax=data[P:P+4]==data[P-Dx:P-Dx+4]
        enc,info=run_enc(data,f"FIX_{D1}_{D2}_x{Dx}")
        blks,comps,raws=parse_one(enc)
        det=replay_all(blks)[0][1]
        t=det[-2]; rb=t["recent_before"]
        try: sa=rb.index(D1)
        except: sa=-1
        try: sb=rb.index(D2)
        except: sb=-1
        k=f"REP{t['rep']}" if t["new"]==0 else "NEW"
        print(f"{D1}vs{D2} x{Dx} Ls={Ls} tie=({a0},{a1}) Dxmatch={ax} toks={' '.join(f'{x:02x}' for x in comps[0]['subs']['tok'])} rb={rb} slots=({sa},{sb}) win={t['tok']} {k} D={t['dist']}")
    except Exception as e:
        import traceback; print(f"{D1}vs{D2} x{Dx} ERR {e}")
