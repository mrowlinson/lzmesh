#!/usr/bin/env python3
# run_u1u6.py — U1 threshold P/d maps + long-8B + NEED-CAP, U6 range/short
import os, sys, json, csv
sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder3")
import q3lib as q
ROOT=q.ROOT
LOG=open(os.path.join(ROOT,"logs","U1U6-3.log"),"w")
CSV=open(os.path.join(ROOT,"U1U6-3.csv"),"w",newline="")
W=csv.writer(CSV); W.writerow(["grid","N","P","d","K","s","enc","min_ns","med_ns","verdict","tb","ml","tc","msg"])
CHK=open(os.path.join(ROOT,"logs","U1U6-3.checkpoint.jsonl"),"w")
def cell(grid,N,P,d,K,s,cap=12,helpers=True):
    seed_f=s; seed_isl=100+s
    tag=f"{grid}-N{N}-P{P}-d{d}-K{K}-s{s}"
    buf,msg=q.build_single(N,P,d,K,seed_f=seed_f,seed_isl=seed_isl,helpers=helpers)
    if buf is None:
        LOG.write(f"{tag} BUILD-OOB {msg}\n"); LOG.flush()
        W.writerow([grid,N,P,d,K,s,0,0,0,"OOB","","","",msg]); CSV.flush()
        return
    p=q.save_inp(buf,tag)
    r=q.qh_encdec(p,tag,trials=7)
    sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=cap)
    if sol.get('ok'):
        c=q.classify_P(sol,P,K)
        v=c.get('v'); tb=c.get('tb',''); ml=c.get('ml','')
        # tc from foot? blocks may be multi? get first comp foot tc?
        tc=""
        try:
            for b in sol['blocks']:
                if b['tag']==1:
                    # need foot: re-parse? solve doesn't return foots. walk+parse
                    pass
        except: pass
        # get tc via walk+footer
        try:
            blks,_,_,_=q.walk_blocks(r['enc_bytes'])
            tcs=[]
            for b in blks:
                if b['tag']==1:
                    f=q.parse_comp_footer(r['enc_bytes'],b)
                    tcs.append(str(f['tc']))
            tc=",".join(tcs)
        except Exception as e:
            tc=f"err{e}"
        msg2=f"{c}"
        LOG.write(f"{tag} enc={r['enc']} min_ns={r['min_ns']} med_ns={r['med_ns']} verdict={v} tb={tb} ml={ml} tc={tc} match={r['match']} {msg2}\n"); LOG.flush()
        W.writerow([grid,N,P,d,K,s,r['enc'],r['min_ns'],r['med_ns'],v,tb,ml,tc,msg2]); CSV.flush()
    else:
        m=sol.get('msg','')
        # try to get tc/foot if available
        tc=sol.get('foot',{}).get('tc','') if isinstance(sol.get('foot'),dict) else ''
        v="HUFFMAN" if m.startswith("HUFFMAN") else ("NEED-CAP" if m.startswith("NEED-CAP") else "FAIL")
        LOG.write(f"{tag} enc={r['enc']} min_ns={r['min_ns']} verdict={v} tc={tc} msg={m} match={r['match']}\n"); LOG.flush()
        W.writerow([grid,N,P,d,K,s,r['enc'],r['min_ns'],r['med_ns'],v,"","",tc,m]); CSV.flush()
    CHK.write(json.dumps({"tag":tag,"grid":grid,"N":N,"P":P,"d":d,"K":K,"s":s})+"\n"); CHK.flush()

def checkpoint_row(name):
    LOG.write(f"CHECKPOINT row {name}\n"); LOG.flush()
    CHK.write(json.dumps({"checkpoint":name})+"\n"); CHK.flush()
    print(f"CHECKPOINT {name}",flush=True)

# G1a d12 P1000 K2-12 s1-2
for K in [2,3,4,5,6,7,8,9,10,11,12]:
    for s in [1,2]:
        cell("G1a",8000,1000,12,K,s,cap=12)
    checkpoint_row(f"G1a-K{K}")
# G1b d8 P sweep K2,3,4,5,6,8 s1
for P in [200,400,600,800,1000,1500]:
    for K in [2,3,4,5,6,8]:
        cap=16 if P==400 else 12
        cell("G1b",8000,P,8,K,1,cap=cap)
    checkpoint_row(f"G1b-P{P}")
# G1-long d1024 P2000 K8-12,20 s1-2
for K in [8,9,10,11,12,20]:
    for s in [1,2]:
        cell("G1long",8000,2000,1024,K,s,cap=12)
    checkpoint_row(f"G1long-K{K}")
# G1-d256 P1000 K5,6 s1-2
for K in [5,6]:
    for s in [1,2]:
        cell("G1d256",8000,1000,256,K,s,cap=12)
    checkpoint_row(f"G1d256-K{K}")
# G1-width intermediate P d8 K2-8 s1
for P in [300,500,700,900]:
    for K in [2,3,4,5,6,8]:
        cell("G1w",8000,P,8,K,1,cap=12)
    checkpoint_row(f"G1w-P{P}")
LOG.close(); CSV.close(); CHK.close()
print("U1U6 done")
