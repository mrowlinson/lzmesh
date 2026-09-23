#!/usr/bin/env python3
# run_adhoc.py — re-run ad-hoc evidence with logging (gap far, mod, island, interference, collision sample)
import os, sys, csv
sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder3")
import q3lib as q
ROOT=q.ROOT
LOG=open(os.path.join(ROOT,"logs","ADHOC-3.log"),"w")
CSV=open(os.path.join(ROOT,"ADHOC-3.csv"),"w",newline="")
W=csv.writer(CSV); W.writerow(["test","detail","enc","min_ns","med_ns","verdict","tb","d","ml","msg"])
def log(test,detail,r,c):
    v=c.get('v') if isinstance(c,dict) else c
    tb=c.get('tb','') if isinstance(c,dict) else ''
    d=c.get('d','') if isinstance(c,dict) else ''
    ml=c.get('ml','') if isinstance(c,dict) else ''
    LOG.write(f"{test} {detail} enc={r['enc']} min_ns={r['min_ns']} med_ns={r['med_ns']} v={v} tb={tb} d={d} ml={ml} {c}\n"); LOG.flush()
    W.writerow([test,detail,r['enc'],r['min_ns'],r['med_ns'],v,tb,d,ml,str(c)]); CSV.flush()

# gap far spacing
for ds in [[12,28,40,52],[12,28,44,60]]:
    buf,_=q.build_ncollide(8000,1000,12,ds,seed_f=1,seed_isl=101,helpers=True)
    tag=f"adhoc-gap-{ds[2]}-{ds[3]}"
    p=q.save_inp(buf,tag)
    r=q.qh_encdec(p,tag,trials=3)
    sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=12)
    c=q.classify_P(sol,1000,12) if sol.get('ok') else {"v":sol.get('msg')}
    log("gap-far",f"ds={ds}",r,c)
LOG.write("CHECKPOINT gap-far\n"); LOG.flush(); print("CHECKPOINT gap-far",flush=True)
# mod periodicity
for P in [1504,1552,1792,1800,2048,2064]:
    N=8000 if P+12<=8000 else 16000
    buf,_=q.build_ncollide(N,P,12,[12,40],seed_f=1,seed_isl=101,helpers=True)
    tag=f"adhoc-mod-{P}"
    p=q.save_inp(buf,tag)
    r=q.qh_encdec(p,tag,trials=3)
    sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=12)
    c=q.classify_P(sol,P,12) if sol.get('ok') else {"v":sol.get('msg')}
    log("mod",f"P={P}",r,c)
LOG.write("CHECKPOINT mod\n"); LOG.flush(); print("CHECKPOINT mod",flush=True)
# island gap0 (sample 4: isl1 NEED-CAP, isl2 S, isl101 S)
for isl in [1,2,101,102]:
    buf,_=q.build_ncollide(8000,1000,12,[12,28,40,52],seed_f=1,seed_isl=isl,helpers=True)
    tag=f"adhoc-isl-{isl}"
    p=q.save_inp(buf,tag)
    r=q.qh_encdec(p,tag,trials=3)
    sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=12)
    c=q.classify_P(sol,1000,12) if sol.get('ok') else {"v":sol.get('msg')}
    log("island",f"isl={isl}",r,c)
LOG.write("CHECKPOINT island\n"); LOG.flush(); print("CHECKPOINT island",flush=True)
# interference (5)
import copy
base_isl=q.island(12,101)
for desc,extra in [("base",[]),("same-far",[(500,12,0)]),("diff1-far",[(500,12,1)]),("diff1-near",[(900,12,1)]),("same-near",[(900,12,0)]),("rand-far",[("rand",)]),]:
    N=8000; P=1000; Q0=988
    buf=q.filler(N,1)
    q.plant(buf,Q0,base_isl); q.plant(buf,P,base_isl)
    q.guard_pair(buf,Q0,P,12)
    for e in extra:
        if e[0]=="rand":
            isl2=q.island(12,999); Q1=500
            q.plant(buf,Q1,isl2)
        else:
            Q1,L1,ndiff=e
            isl2=bytearray(base_isl[:L1])
            for i in range(ndiff): isl2[i]=(isl2[i]+1)&0xFF
            q.plant(buf,Q1,isl2)
            if buf[Q1-1]==buf[P-1]: buf[Q1-1]=(buf[Q1-1]+1)&0xFF
    q.add_helpers(buf,P)
    tag=f"adhoc-inter-{desc}"
    p=q.save_inp(buf,tag)
    r=q.qh_encdec(p,tag,trials=7)
    sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=12)
    c=q.classify_P(sol,P,12) if sol.get('ok') else {"v":sol.get('msg')}
    log("inter",desc,r,c)
LOG.write("CHECKPOINT inter\n"); LOG.flush(); print("CHECKPOINT inter",flush=True)
# collision sweep sample (16 values: 0x00,0x01,...,0x0f + 0xcd + 0xff) full 256 already in stdout, sample for log
Q0=988; Q1=500
for val in [0x00,0x01,0x02,0x04,0x12,0x26,0x35,0x3a,0x6f,0xac,0xae,0xcd,0xf5,0xfe,0xff,0x62]:
    buf=q.filler(N,1)
    q.plant(buf,Q0,base_isl); q.plant(buf,P,base_isl)
    q.guard_pair(buf,Q0,P,12)
    isl2=bytearray(base_isl); isl2[0]=val
    q.plant(buf,Q1,isl2)
    if buf[Q1-1]==buf[P-1]: buf[Q1-1]=(buf[Q1-1]+1)&0xFF
    q.add_helpers(buf,P)
    tag=f"adhoc-coll-{val:02x}"
    p=q.save_inp(buf,tag)
    r=q.qh_encdec(p,tag,trials=3)
    sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=12)
    c=q.classify_P(sol,P,12) if sol.get('ok') else {"v":sol.get('msg')}
    log("coll",f"val={val:02x}",r,c)
LOG.write("CHECKPOINT coll-sample (full 256 in prior stdout: 256/256 flip, 255 LIT + 1 S d500)\n"); LOG.flush(); print("CHECKPOINT coll",flush=True)
LOG.close(); CSV.close()
print("adhoc done")
