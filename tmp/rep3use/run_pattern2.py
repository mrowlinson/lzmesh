#!/usr/bin/env python3
"""run_pattern2.py — setup+long periodic (slot3=Dt, test N=1K/4K periodic)"""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
from search3 import trial
RECIPES={
 8:  ([8,32,24,20], [8,12,12,12], b""),
 20: ([20,24,28,32], 12, b""),
 28: ([28,20,24,32], 12, b""),
}
if __name__=="__main__":
    log=open(os.path.join(HERE,"raw_pattern2.log"),"w")
    for Dt in [8,20,28]:
        order,Ls,pre=RECIPES[Dt]
        for N in [1024,4096]:
            r=trial(Dt,order,N,100,Ls,0x99,pre)
            if "toks" not in r:
                line=f"[D{Dt}N{N}] {r}"
                print(line); log.write(line+"\n"); continue
            toks=r["toks"]; dists=r["dists"]
            # scan all toks for rep3
            import parse3
            kinds=[]
            for t in toks:
                _,nd,rep,_,_=parse3.decode_token(t)
                kinds.append("NEW" if nd==1 else f"REP{rep}")
            any3="REP3" in kinds
            tokstr=' '.join(f"{t:02x}:{k}" for t,k in zip(toks,kinds))
            verdict="REP3-LIVE" if any3 else "NO-REP3"
            line=f"[D{Dt}N{N}] toks=[{tokstr}] dists={dists} rb={r['rb']} slot={r['slot']} enc={r['enc']} in={r['inlen']} verdict={verdict} test={r['test_tok']} {r['kind']} D={r['testD']}"
            print(line); log.write(line+"\n")
    log.close()
