#!/usr/bin/env python3
# gap07b7 fine bisect (POST-PRED). island 20..50 step1 + S1 carrier variants.
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
from harness import xrand,encode,decode,parse_walk,E05,run_cell
import json,time
out=[]; log=[]
def emit(s): print(s,flush=True); log.append(s)
emit(f"# FINE start {time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())}")
for isl in range(20,51):
    src=xrand(9000,32)+b"A"*isl+xrand(9000,33)
    r=run_cell(f"F-isl{isl:02d}",src,E05,"exploratory","enc"); out.append(r)
    n=len(src); tot=r['enc_len']
    emit(f"F isl={isl} n={n} enc={tot} diff={tot-n} sr={n+6} multi_gt_sr={tot>(n+6) and len(r['blocks'])==1} walk={' '.join(r['walk'])} mok={r.get('mok')}")
# S1 carrier n-variants at L=38 to probe S=5 floor generality
for n in [500,999,1001,2000]:
    b=bytearray(xrand(n,3)); L=38
    b[250:250+L]=b[50:50+L]
    r=run_cell(f"F-n{n}L38",bytes(b),E05,"exploratory","enc"); out.append(r)
    S=r["blocks"][0].get("S","-") if r["blocks"] and r["blocks"][0]["type"]=="C" else "-"
    emit(f"F n={n} L=38 enc={r['enc_len']} walk={' '.join(r['walk'])} S={S} mok={r.get('mok')}")
with open(os.path.join(HERE,"fine.jsonl"),"w") as f:
    for r in out: f.write(json.dumps(r)+"\n")
with open(os.path.join(HERE,"fine.log"),"w") as f:
    f.write("\n".join(log)+"\n")
emit(f"# FINE end cells={len(out)}")
