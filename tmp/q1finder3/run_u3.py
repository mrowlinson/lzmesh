#!/usr/bin/env python3
# run_u3.py — P bands fine sweep + mod analysis
import os, sys, json, csv
sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder3")
import q3lib as q
ROOT=q.ROOT
LOG=open(os.path.join(ROOT,"logs","U3-3.log"),"w")
CSV=open(os.path.join(ROOT,"U3-3.csv"),"w",newline="")
W=csv.writer(CSV); W.writerow(["P","s","enc","min_ns","verdict","tb","d","ml","tc","msg"])
def cell(P,s):
    N=8000; d1=12; d2=40; L=12  # two-Q contest? U3 skip: take S d12 vs skip S d40? Need two Q's: near d12, far d40, P contest. Q1FINDER2 U3: take t1 (d12) vs skip t0 (d40)? Let's use ncollide with ds [12,40]
    ds=[12,40]
    buf,msg=q.build_ncollide(N,P,L,ds,seed_f=s,seed_isl=101,helpers=True)
    tag=f"U3-P{P}-s{s}"
    p=q.save_inp(buf,tag)
    r=q.qh_encdec(p,tag,trials=7)
    sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=12)
    if sol.get('ok'):
        c=q.classify_P(sol,P,L)
        v=c.get('v')
        # for contest, S d12 = take, S d40 = skip? LIT/RAW also?
        tb=c.get('tb',''); d=c.get('d',''); ml=c.get('ml','')
        try:
            blks,_,_,_=q.walk_blocks(r['enc_bytes'])
            tcs=[]
            for b in blks:
                if b['tag']==1:
                    f=q.parse_comp_footer(r['enc_bytes'],b)
                    tcs.append(str(f['tc']))
            tc=",".join(tcs)
        except: tc=""
        LOG.write(f"P{P} s{s} enc={r['enc']} min_ns={r['min_ns']} v={v} tb={tb} d={d} ml={ml} tc={tc} {c}\n"); LOG.flush()
        W.writerow([P,s,r['enc'],r['min_ns'],v,tb,d,ml,tc,str(c)]); CSV.flush()
    else:
        m=sol.get('msg','')
        LOG.write(f"P{P} s{s} enc={r['enc']} v=FAIL {m}\n"); LOG.flush()
        W.writerow([P,s,r['enc'],r['min_ns'],"FAIL","","","","",m]); CSV.flush()
# fine sweep 992-1056 step1? Q1FINDER2 used step4. Use step2 to save time? Use step1 for edges 1036-1044, step4 elsewhere? Let's do 992-1056 step2 (33 cells) + 1036-1044 step1 (9 cells, overlap ok) + 1272-1296 step2 (13 cells) + 1280-1290 step1 (11 cells)
import time
Ps=list(range(992,1057,2))+list(range(1036,1045))+list(range(1272,1297,2))+list(range(1280,1291))
Ps=sorted(set(Ps))
for P in Ps:
    for s in [1,2]:
        cell(P,s)
    LOG.write(f"CHECKPOINT P{P}\n"); LOG.flush()
    print(f"CHECKPOINT P{P}",flush=True)
LOG.close(); CSV.close()
print("U3 done")
