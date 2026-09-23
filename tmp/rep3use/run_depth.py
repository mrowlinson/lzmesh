#!/usr/bin/env python3
"""run_depth.py — (a) depth sweep: slot3=Dt × L{4,8,16,32} × Dt{8,20,28}"""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
from search3 import trial

# recipes: Dt -> (order, Ls_list, pre)
RECIPES={
 8:  ([8,32,24,20], [8,12,12,12], b""),
 20: ([20,24,28,32], 12, b""),  # Ls scalar 12, pre empty — verify
 28: ([28,20,24,32], 12, b""),
}
# verify D20 pre empty first
if __name__=="__main__":
    import sys
    log=open(os.path.join(HERE,"raw_depth.log"),"w")
    cells=[]
    for Dt in [8,20,28]:
        order,Ls,pre=RECIPES[Dt]
        for L in [4,8,16,32]:
            r=trial(Dt,order,L,100,Ls,0x99,pre)
            if "toks" not in r:
                line=f"[D{Dt}L{L}] FAIL {r}"
                print(line); log.write(line+"\n"); cells.append((Dt,L,None,None,"FAIL"))
                continue
            toks=r["toks"]; dists=r["dists"]
            setup_ok=r["setup_ok"]; kind=r["kind"]; testD=r["testD"]; rb=r["rb"]; slot=r["slot"]
            tokhex=' '.join(f"{x:02x}" for x in toks)
            # verdict: rep3?
            is_rep3 = (kind=="REP3")
            verdict = "REP3-LIVE" if is_rep3 else ("NEW-Dt" if (kind=="NEW" and testD==Dt) else f"{kind}-D{testD}")
            # check slot3==Dt and 4 distinct?
            distinct = len(set(rb)) if rb else 0
            ok_slot = (slot==3)
            line=f"[D{Dt}L{L}] toks=[{tokhex}] dists={dists} setup_ok={setup_ok} test={r['test_tok']} {kind} D={testD} rb={rb} slot={slot} distinct={distinct} verdict={verdict} slot3ok={ok_slot} enc={r['enc']} in={r['inlen']}"
            print(line); log.write(line+"\n")
            cells.append((Dt,L,r,verdict,ok_slot))
    log.close()
    # summary
    n_rep3=sum(1 for _,_,_,v,_ in cells if v=="REP3-LIVE")
    print(f"\nDepth sweep: {len(cells)} cells, rep3 emits={n_rep3}")
