#!/usr/bin/env python3
# run_u4.py — periodic first-match, edge vs each guards, other P
import os, sys, json, csv, math
sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder3")
import q3lib as q
ROOT=q.ROOT
LOG=open(os.path.join(ROOT,"logs","U4-3.log"),"w")
CSV=open(os.path.join(ROOT,"U4-3.csv"),"w",newline="")
W=csv.writer(CSV); W.writerow(["case","P","ds","L","guards","s","enc","min_ns","verdict","tb","d","ml","tc","msg"])
def build_periodic(N,P,ds,L,seed_f=1,seed_isl=101,guards="edge",helpers=True):
    import random
    buf=q.filler(N,seed_f)
    # base period = gcd
    g=ds[0]
    for d in ds[1:]: g=math.gcd(g,d)
    if g<=0: g=1
    r=random.Random(seed_isl)
    try: base=r.randbytes(g)
    except: base=bytes(r.getrandbits(8) for _ in range(g))
    Qs=[P-d for d in ds]
    lo=min(Qs)
    hi=P+L
    if lo<1 or hi>=N: return None,"OOB"
    for i in range(lo,hi):
        buf[i]=base[(i-lo)%g]
    # guards
    if guards=="edge":
        # before lo vs P-1? and hi vs ...? simple: lo-1 != lo? hi != hi-g?
        if lo-1>=0 and buf[lo-1]==buf[lo]:
            buf[lo-1]=(buf[lo-1]+1)&0xFF
        if hi<N and buf[hi]==buf[hi-g]:
            buf[hi]=(buf[hi]+1)&0xFF
    elif guards=="each":
        # for each Q: Q-1 != P-1 (tweak Q-1)
        for Q in Qs:
            if Q-1>=0 and P-1>=0 and buf[Q-1]==buf[P-1]:
                buf[Q-1]=(buf[Q-1]+1)&0xFF
                if buf[Q-1]==buf[P-1]:
                    buf[Q-1]=(buf[Q-1]+1)&0xFF
        # forward: P+L must differ from all Q+L (tweak P+L only, to avoid breaking P when overlapping)
        if P+L<N:
            # collect Q+L bytes (if Q+L<N)
            qls=[]
            for Q in Qs:
                if Q+L<N:
                    qls.append(buf[Q+L])
            # tweak P+L until differs from all
            for _ in range(300):
                if all(buf[P+L]!=x for x in qls):
                    break
                buf[P+L]=(buf[P+L]+1)&0xFF
        # also break before lo? lo-1 vs ...? already via Q-1 for min Q? min Q-1 tweaked. good.
        # also need to break Q+L for non-overlapping Q? Q+L<=P? Q+L before P, tweaking Q+L safe? But we tweaked P+L only. For non-overlapping, Q+L before P, could also tweak Q+L? Keep P+L only for simplicity.
        pass
    if helpers:
        q.add_helpers(buf,P)
    return buf,f"ok g{g} lo{lo}"
def cell(case,P,ds,L,guards,s):
    N=8000
    tag=f"U4-{case}-P{P}-{guards}-s{s}"
    buf,msg=build_periodic(N,P,ds,L,seed_f=s,seed_isl=101,guards=guards,helpers=True)
    if buf is None:
        LOG.write(f"{tag} OOB {msg}\n"); LOG.flush(); return
    p=q.save_inp(buf,tag)
    r=q.qh_encdec(p,tag,trials=7)
    sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=12)
    if sol.get('ok'):
        c=q.classify_P(sol,P,L)
        v=c.get('v'); tb=c.get('tb',''); d=c.get('d',''); ml=c.get('ml','')
        try:
            blks,_,_,_=q.walk_blocks(r['enc_bytes'])
            tcs=[]
            for b in blks:
                if b['tag']==1:
                    f=q.parse_comp_footer(r['enc_bytes'],b)
                    tcs.append(str(f['tc']))
            tc=",".join(tcs)
        except: tc=""
        # qmod16
        qmods=[(P-d)%16 for d in ds]
        LOG.write(f"{tag} ds={ds} L={L} qmod={qmods} enc={r['enc']} min_ns={r['min_ns']} v={v} tb={tb} d={d} ml={ml} tc={tc} {c}\n"); LOG.flush()
        W.writerow([case,P,"|".join(map(str,ds)),L,guards,s,r['enc'],r['min_ns'],v,tb,d,ml,tc,str(c)]); CSV.flush()
    else:
        m=sol.get('msg','')
        LOG.write(f"{tag} ds={ds} enc={r['enc']} FAIL {m}\n"); LOG.flush()
        W.writerow([case,P,"|".join(map(str,ds)),L,guards,s,r['enc'],r['min_ns'],"FAIL","","","","",m]); CSV.flush()

cases=[
 ("c1",[4,8,12,16,20],20),
 ("c2",[8,40],12),
 ("c3",[8,32,40],20),
 ("c4",[8,16,24,32,40],32),
 ("c5",[4,20],12),
 ("c6",[4,8,12,16,20],16),
]
for (case,ds,L) in cases:
    for s in [1,2]:
        cell(case,5000,ds,L,"edge",s)
    LOG.write(f"CHECKPOINT {case}-P5000-edge\n"); LOG.flush()
    print(f"CHECKPOINT {case}-P5000-edge",flush=True)
for (case,ds,L) in cases:
    for s in [1,2]:
        cell(case,5000,ds,L,"each",s)
    LOG.write(f"CHECKPOINT {case}-P5000-each\n"); LOG.flush()
    print(f"CHECKPOINT {case}-P5000-each",flush=True)
# other P with each guards, short L12? Try P1000/3000 with c2 (8,40 L12) and c5 (4,20 L12)
for P in [1000,3000]:
    for (case,ds,L) in [("c2",[8,40],12),("c5",[4,20],12),("c1s",[4,8,12,16,20],12)]:
        for s in [1]:
            cell(case,P,ds,L,"each",s)
        LOG.write(f"CHECKPOINT {case}-P{P}-each\n"); LOG.flush()
        print(f"CHECKPOINT {case}-P{P}-each",flush=True)
LOG.close(); CSV.close()
print("U4 done")
