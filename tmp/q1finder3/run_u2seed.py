#!/usr/bin/env python3
# run_u2seed.py — seed sensitivity + staggered
import os, sys, json, csv
sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder3")
import q3lib as q
ROOT=q.ROOT
LOG=open(os.path.join(ROOT,"logs","U2seed-3.log"),"w")
CSV=open(os.path.join(ROOT,"U2seed-3.csv"),"w",newline="")
W=csv.writer(CSV); W.writerow(["grid","N","P","L","ds","s","enc","min_ns","verdict","tb","ml","tc","msg"])
def cell(grid,N,P,L,ds,s,helpers=True,Ls=None):
    # Ls: per-Q lengths for staggered (list same len as ds) + P len L
    tag=f"{grid}-{P}-{len(ds)}-{s}-{hash(tuple(ds))%1000}"
    if Ls is None:
        buf,msg=q.build_ncollide(N,P,L,ds,seed_f=s,seed_isl=101,helpers=helpers)
    else:
        # custom staggered: plant different lengths per Q
        import random
        buf=q.filler(N,s)
        isl_full=q.island(max(Ls+[L]),101)
        Qs=[P-d for d in ds]
        for Q,Lq in zip(Qs,Ls):
            q.plant(buf,Q,isl_full[:Lq])
        q.plant(buf,P,isl_full[:L])
        for Q,Lq in zip(Qs,Ls):
            # guards approx: Q-1 vs P-1, Q+Lq vs P+L
            if Q>0 and P>0 and buf[Q-1]==buf[P-1]:
                buf[Q-1]=(buf[Q-1]+1)&0xFF
            if Q+Lq==P:
                if P+L<N and buf[P]==buf[P+L]:
                    buf[P+L]=(buf[P+L]+1)&0xFF
            else:
                if Q+Lq<N and P+L<N and buf[Q+Lq]==buf[P+L]:
                    buf[Q+Lq]=(buf[Q+Lq]+1)&0xFF
        if helpers:
            q.add_helpers(buf,P)
        msg="staggered"
    if buf is None:
        LOG.write(f"{tag} OOB {msg}\n"); LOG.flush(); return
    p=q.save_inp(buf,tag)
    r=q.qh_encdec(p,tag,trials=7)
    sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=12)
    if sol.get('ok'):
        c=q.classify_P(sol,P,L)
        v=c.get('v'); tb=c.get('tb',''); ml=c.get('ml','')
        try:
            blks,_,_,_=q.walk_blocks(r['enc_bytes'])
            tcs=[]
            for b in blks:
                if b['tag']==1:
                    f=q.parse_comp_footer(r['enc_bytes'],b)
                    tcs.append(str(f['tc']))
            tc=",".join(tcs)
        except: tc=""
        LOG.write(f"{tag} ds={ds} Ls={Ls} s={s} enc={r['enc']} min_ns={r['min_ns']} v={v} tb={tb} ml={ml} tc={tc} {c}\n"); LOG.flush()
        W.writerow([grid,N,P,L,"|".join(map(str,ds)),s,r['enc'],r['min_ns'],v,tb,ml,tc,str(c)]); CSV.flush()
    else:
        m=sol.get('msg','')
        LOG.write(f"{tag} ds={ds} s={s} enc={r['enc']} v=FAIL {m}\n"); LOG.flush()
        W.writerow([grid,N,P,L,"|".join(map(str,ds)),s,r['enc'],r['min_ns'],"FAIL","","","",m]); CSV.flush()

# seed sweep gap0 N4
for s in [1,2,3,4,5,6,7,8]:
    cell("G2seed",8000,1000,12,[12,28,40,52],s,helpers=True)
print("CHECKPOINT seed-gap0",flush=True)
LOG.write("CHECKPOINT seed-gap0\n"); LOG.flush()
# seed sweep N4 with helpers? already. Now N4 0-helper?
for s in [1,2]:
    cell("G2seed0",8000,1000,12,[12,28,40,52],s,helpers=False)
print("CHECKPOINT seed0",flush=True)
# staggered: Q0-8 (near L8) vs Q1-8 (second-near L8), gap4? Use ds [16,28,40,52] (gap4 d0=16) like Q1FINDER2? Q0-8 means near L8 (Q0 len 8, others 12, P 12)? Q1-8 means second-near L8.
# Q0-8: Ls=[8,12,12,12], P L12
cell("G2stag",8000,1000,12,[16,28,40,52],1,helpers=True,Ls=[8,12,12,12])
cell("G2stag",8000,1000,12,[16,28,40,52],1,helpers=True,Ls=[12,8,12,12])
print("CHECKPOINT stag",flush=True)
LOG.close(); CSV.close()
print("done")
