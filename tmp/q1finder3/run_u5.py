#!/usr/bin/env python3
# run_u5.py — multi-block opposite attempt
import os, sys
sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder3")
import q3lib as q, random
ROOT=q.ROOT
LOG=open(os.path.join(ROOT,"logs","U5-3.log"),"w")
def build_multiblock(N,P,d,K,prefix_kind="rand",seed_f=1):
    # prefix 0..P-d? Or 0..P? Vary compressibility: rand (incompressible? actually random filler incompressible), zeros (compressible), period4 (compressible)
    # For prefix_kind rand: filler random. zeros: first P bytes zeros? period4: first P bytes period4?
    # Then plant P/Q match + helpers? Helpers after P? For multi-block, helpers after P may be in later blocks. Use helpers True.
    if prefix_kind=="rand":
        buf=q.filler(N,seed_f)
    elif prefix_kind=="zeros":
        buf=q.filler(N,seed_f)
        for i in range(min(P,N)):
            buf[i]=0
    elif prefix_kind=="period4":
        buf=q.filler(N,seed_f)
        pat=[0x41,0x42,0x43,0x44]
        for i in range(min(P,N)):
            buf[i]=pat[i%4]
    else: raise
    Q=P-d
    isl=q.island(K,101)
    # plant Q/P (overwrite prefix? Q<P, so Q in prefix region. Overwrite prefix with island. Good.)
    q.plant(buf,Q,isl); q.plant(buf,P,isl)
    q.guard_pair(buf,Q,P,K)
    # helpers: post + big? For N100K, big at 7000/7200 may be before P (if P50000). Need helpers after P? Our add_helpers uses P+64/128 (after) + 7000/7200 (before P for large P). For P50000, 7000/7200 before P, post after. Good (helpers both sides). Keep.
    q.add_helpers(buf,P)
    return buf

for N,P in [(20000,10000),(100000,50000),(100000,50188)]:
    for kind in ["rand","zeros","period4"]:
        for s in [1]:
            buf=build_multiblock(N,P,12,12,prefix_kind=kind,seed_f=s)
            tag=f"U5-N{N}-P{P}-{kind}-s{s}"
            p=q.save_inp(buf,tag)
            r=q.qh_encdec(p,tag,trials=3)
            # walk to get blocks/offsets (no solve yet, may be multi-block HUFFMAN? Try solve with cap12)
            blks,pos,ok,msg=q.walk_blocks(r['enc_bytes'])
            nb=len(blks) if ok else 0
            # find block containing P
            coff=0; boff=None; bi=None
            if ok:
                acc=0
                for i,b in enumerate(blks):
                    if acc<=P<acc+b['ds']:
                        bi=i; boff=P-acc; break
                    acc+=b['ds']
            sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=12)
            tb=""; d=""; ml=""
            if sol.get('ok'):
                c=q.classify_P(sol,P,12)
                if isinstance(c,dict):
                    tb=c.get('tb',''); d=c.get('d',''); ml=c.get('ml','')
                LOG.write(f"{tag} enc={r['enc']} min_ns={r['min_ns']} med_ns={r['med_ns']} nb={nb} bi={bi} boff={boff} v={c.get('v') if isinstance(c,dict) else c} tb={tb} d={d} ml={ml} {c}\n"); LOG.flush()
            else:
                LOG.write(f"{tag} enc={r['enc']} min_ns={r['min_ns']} med_ns={r['med_ns']} nb={nb} bi={bi} boff={boff} FAIL {sol.get('msg')}\n"); LOG.flush()
            print(f"CHECKPOINT {tag} nb={nb} boff={boff}",flush=True)
LOG.close()
print("U5 done")
