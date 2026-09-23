#!/usr/bin/env python3
# run_coll256.py — full 256 collision sweep with logging
import os, sys, csv
sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder3")
import q3lib as q
ROOT=q.ROOT
LOG=open(os.path.join(ROOT,"logs","COLL-3.log"),"w")
CSV=open(os.path.join(ROOT,"COLL-3.csv"),"w",newline="")
W=csv.writer(CSV); W.writerow(["val","enc","min_ns","med_ns","verdict","tb","d","ml","msg"])
N=8000; P=1000; Q0=988; Q1=500; K=12
base_isl=q.island(K,101)
for val in range(256):
    buf=q.filler(N,1)
    q.plant(buf,Q0,base_isl); q.plant(buf,P,base_isl)
    q.guard_pair(buf,Q0,P,K)
    isl2=bytearray(base_isl); isl2[0]=val
    q.plant(buf,Q1,isl2)
    if buf[Q1-1]==buf[P-1]: buf[Q1-1]=(buf[Q1-1]+1)&0xFF
    q.add_helpers(buf,P)
    tag=f"coll-{val:02x}"
    p=q.save_inp(buf,tag)
    r=q.qh_encdec(p,tag,trials=3)
    sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=12)
    c=q.classify_P(sol,P,K) if sol.get('ok') else {"v":sol.get('msg')}
    v=c.get('v'); tb=c.get('tb',''); d=c.get('d',''); ml=c.get('ml','')
    LOG.write(f"val{val:02x} enc={r['enc']} min_ns={r['min_ns']} med_ns={r['med_ns']} v={v} tb={tb} d={d} ml={ml} {c}\n"); LOG.flush()
    W.writerow([f"{val:02x}",r['enc'],r['min_ns'],r['med_ns'],v,tb,d,ml,str(c)]); CSV.flush()
    if val%32==31:
        print(f"CHECKPOINT coll-{val:02x}",flush=True)
        LOG.write(f"CHECKPOINT coll-{val:02x}\n"); LOG.flush()
LOG.close(); CSV.close()
print("coll256 done")
