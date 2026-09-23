#!/usr/bin/env python3
# gap07b7 supplemental (POST-PRED exploratory). Own harness reuse via import.
import os,sys,struct
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
from harness import xrand,textbytes,perbytes,encode,decode,parse_walk,sha,hexhead,E00,E01,E05,E09,run_cell
import json,time
out=[]; log=[]
def emit(s): print(s,flush=True); log.append(s)
emit(f"# gap07b7 SUPP start {time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())} POST-PRED exploratory, no pred claims")
# S1: L-threshold bisection s=3 d=100 L 8..45
emit("# S1 L-threshold s=3 d=100")
for L in range(8,46):
    b=bytearray(xrand(1000,3)); b[500:500+L]=b[100:100+L]
    r=run_cell(f"S1-L{L:02d}",bytes(b),E05,"exploratory","enc"); out.append(r)
    S=r["blocks"][0].get("S","-") if r["blocks"] and r["blocks"][0]["type"]=="C" else "-"
    emit(f"S1-L{L:02d} enc={r['enc_len']} walk={' '.join(r['walk'])} S={S} mok={r.get('mok')}")
# S1b: other seeds/dists spot
for s,d,L in [(4,100,9),(4,100,20),(4,100,40),(3,1000-500,9),(3,500,20),(5,100,30)]:
    # d handling: copy from 100 to 500 default; for d=500 use src[0: L] to [500:]
    b=bytearray(xrand(1000,s))
    if d==500: b[500:500+L]=b[0:0+L]
    elif d==500 and False: pass
    else: b[500:500+L]=b[500-d:500-d+L]
    r=run_cell(f"S1b-s{s}d{d}L{L}",bytes(b),E05,"exploratory","enc"); out.append(r)
    emit(f"S1b s={s} d={d} L={L} enc={r['enc_len']} walk={' '.join(r['walk'])} mok={r.get('mok')}")
# S2: R+C+R hunt larger sides
emit("# S2 R+C+R hunt")
for i,(rs,m) in enumerate([(20000,20000),(30000,20000),(40000,20000),(30000,5000),(20000,5000),(60000,20000)]):
    R1=xrand(rs,41+i); R2=xrand(rs,42+i)
    src=R1+b"A"*m+R2
    r=run_cell(f"S2-{i}rs{rs}m{m}",src,E05,"exploratory","enc"); out.append(r)
    emit(f"S2-{i} rs={rs} m={m} n={len(src)} enc={r['enc_len']} walk={' '.join(r['walk'])} mok={r.get('mok')}")
# S3: multi-block hunt alphabet-random
emit("# S3 multi-block hunt")
def alpharand(n,A,seed):
    raw=xrand(n,seed); return bytes(b%A for b in raw)
for A in [4,16,64,256]:
    for n in [50000,100000,150000,200000]:
        src=alpharand(n,A,77)
        r=run_cell(f"S3-A{A}n{n}",src,E05,"exploratory","enc"); out.append(r)
        emit(f"S3 A={A} n={n} enc={r['enc_len']} nblk={len(r['blocks'])} walk={' '.join(r['walk'])} mok={r.get('mok')}")
# S3b: text large (confirm single-block holds to 1M?)
for n in [200000,500000,1000000]:
    src=textbytes(n)
    r=run_cell(f"S3b-T{n}",src,E05,"exploratory","enc"); out.append(r)
    emit(f"S3b TEXT n={n} enc={r['enc_len']} nblk={len(r['blocks'])} walk={' '.join(r['walk'])} mok={r.get('mok')}")
# S4: step4 island bisection 0..500
emit("# S4 step4 island bisect")
for isl in [0,10,50,100,200,300,400,500]:
    src=xrand(9000,32)+b"A"*isl+xrand(9000,33)
    r=run_cell(f"S4-isl{isl}",src,E05,"exploratory","enc"); out.append(r)
    tot=r['enc_len']; n=len(src)
    emit(f"S4 isl={isl} n={n} enc={tot} diff={tot-n} walk={' '.join(r['walk'])} mok={r.get('mok')}")
# S4b: pure rand large (collapse check)
for n in [100000,500000,1000000]:
    src=xrand(n,55)
    r=run_cell(f"S4b-R{n}",src,E05,"exploratory","enc"); out.append(r)
    emit(f"S4b RAND n={n} enc={r['enc_len']} diff={r['enc_len']-n} walk={' '.join(r['walk'])} mok={r.get('mok')}")
with open(os.path.join(HERE,"supp.jsonl"),"w") as f:
    for r in out: f.write(json.dumps(r)+"\n")
with open(os.path.join(HERE,"supp.log"),"w") as f:
    f.write("\n".join(log)+"\n")
emit(f"# SUPP end cells={len(out)}")
