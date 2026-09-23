#!/usr/bin/env python3
"""verify9: score predictions, framing, determinism, ordering."""
import csv, os, struct, subprocess
ROOT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw9"
MEAS=os.path.join(ROOT,"MEASURED.csv")
rows=list(csv.DictReader(open(MEAS)))
def score(filt):
    s=[r for r in rows if filt(r)]
    vh=sum(1 for r in s if r["vhit"]=="VHIT")
    sh=sum(1 for r in s if r["shit"]=="SHIT")
    return len(s),vh,sh

print("== verdict/size scores (null SAME-gate) ==")
for name,f in [("a-pos",lambda r:r["id"].startswith("a")),
               ("b-size",lambda r:r["id"].startswith("b")),
               ("c-level",lambda r:r["id"].startswith("c")),
               ("d-total",lambda r:r["id"].startswith("d")),
               ("all",lambda r:True)]:
    n,vh,sh=score(f)
    print(f"{name} n={n} VHIT={vh}/{n} SHIT={sh}/{n}")

print("== c-alt (E00 S41 RAW expected) ==")
# c02 null COMP, alt RAW; measured RAW => alt HIT
for r in rows:
    if r["id"].startswith("c"):
        alt="RAW" if r["id"] in ("c01","c02","c03") else "COMP"
        # c01 RAW, c02 RAW(alt), c03 RAW, c04 COMP
        if r["id"]=="c02": alt="RAW"
        elif r["id"]=="c01": alt="RAW"
        elif r["id"]=="c03": alt="RAW"
        elif r["id"]=="c04": alt="COMP"
        print(f"{r['id']} meas{r['meas_verdict']}{r['meas_n']} null{r['pred_verdict']}{r['pred_n']} alt{alt} {'ALTHIT' if r['meas_verdict']==alt else 'ALTMISS'}")

print("== framing ==")
for r in rows:
    cid=r["id"]; algo=r["algo"]
    p=os.path.join(ROOT,"work",f"{cid}.{algo}.lz")
    b=open(p,"rb").read()
    # end FF?
    assert b[-1]==0xFF, cid
    # walk dec sum == TOTAL?
    pos=0; tot=0; nb=0
    while True:
        t=b[pos]
        if t==0xFF: break
        elif t==0x00:
            d=struct.unpack_from('<I',b,pos+1)[0]; tot+=d; pos+=5+d; nb+=1
        elif t==0x01:
            d=struct.unpack_from('<I',b,pos+1)[0]; fo=struct.unpack_from('<H',b,pos+7)[0]; tot+=d; pos+=fo+10; nb+=1
        else: raise AssertionError(cid)
    assert tot==int(r["TOTAL"]), f"{cid} dec{tot} vs TOTAL{r['TOTAL']}"
    assert pos==len(b)-1, cid
print("framing 41/41 walk-exact endFF dec==TOTAL")

print("== gate check (COMP n<=thresh, RAW inferred?) ==")
for r in rows:
    total=int(r["TOTAL"]); n=int(r["meas_n"]); v=r["meas_verdict"]
    thresh=total+1
    if v=="COMP":
        assert n<=thresh, f"{r['id']} COMP{n}>thresh{thresh}"
    elif v=="RAW":
        assert n==total+6, f"{r['id']} RAW{n} vs {total+6}"
print("gate-thresh 41/41 (COMP<=TOTAL+1, RAW=TOTAL+6)")

print("== C(P) map (COMP cells: C=n+S) ==")
from collections import defaultdict
mp=defaultdict(list)
for r in rows:
    if r["meas_verdict"]=="COMP" and int(r["TOTAL"])==8192 and r["algo"]=="e05":
        c=int(r["meas_n"])+int(r["S"])
        mp[int(r["P"])].append((r["id"],int(r["S"]),int(r["meas_n"]),c))
for p in sorted(mp):
    cs=set(x[3] for x in mp[p])
    print(f"P{p} Cset={sorted(cs)} cells={mp[p]}")

print("== ordering ==")
os.system(f"stat {ROOT}/PREDICTED.md {ROOT}/PREDICTED.csv {ROOT}/compraw9_enc.c {ROOT}/compraw9_enc {ROOT}/RUN9.log | grep -E 'File:|Modify' || stat {ROOT}/PREDICTED.md {ROOT}/compraw9_enc {ROOT}/RUN9.log")
