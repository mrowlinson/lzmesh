#!/usr/bin/env python3
# run_u2.py — U2 gap + cap beyond N9 (0-helper)
import os, sys, json, csv
sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder3")
import q3lib as q
ROOT=q.ROOT
LOG=open(os.path.join(ROOT,"logs","U2-3.log"),"w")
CSV=open(os.path.join(ROOT,"U2-3.csv"),"w",newline="")
W=csv.writer(CSV); W.writerow(["grid","N","P","L","ds","s","enc","min_ns","med_ns","verdict","tb","ml","tc","msg"])
CHK=open(os.path.join(ROOT,"logs","U2-3.checkpoint.jsonl"),"w")
def cell(grid,N,P,L,ds,s,cap=12,helpers=True):
    tag=f"{grid}-N{N}-P{P}-L{L}-d{'-'.join(map(str,ds))}-s{s}-h{int(helpers)}"
    # shorten tag for files
    tag_short=f"{grid}-{P}-{L}-{len(ds)}-{ds[0]}-{s}-{int(helpers)}-{hash(tuple(ds))%10000}"
    buf,msg=q.build_ncollide(N,P,L,ds,seed_f=s,seed_isl=101,helpers=helpers)
    if buf is None:
        LOG.write(f"{tag} BUILD-OOB {msg}\n"); LOG.flush()
        W.writerow([grid,N,P,L,"|".join(map(str,ds)),s,0,0,0,"OOB","","","",msg]); CSV.flush()
        return
    p=q.save_inp(buf,tag_short)
    r=q.qh_encdec(p,tag_short,trials=7)
    sol=q.solve_stream(r['enc_bytes'],r['inp_bytes'],cap_bits=cap)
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
        except Exception as e:
            tc=f"err{e}"
        msg2=f"{c} ds={ds}"
        LOG.write(f"{tag} enc={r['enc']} min_ns={r['min_ns']} verdict={v} tb={tb} ml={ml} tc={tc} match={r['match']} {msg2}\n"); LOG.flush()
        W.writerow([grid,N,P,L,"|".join(map(str,ds)),s,r['enc'],r['min_ns'],r['med_ns'],v,tb,ml,tc,msg2]); CSV.flush()
    else:
        m=sol.get('msg','')
        tc=sol.get('foot',{}).get('tc','') if isinstance(sol.get('foot'),dict) else ''
        v="HUFFMAN" if m.startswith("HUFFMAN") else ("NEED-CAP" if m.startswith("NEED-CAP") else "FAIL")
        LOG.write(f"{tag} enc={r['enc']} min_ns={r['min_ns']} verdict={v} tc={tc} msg={m} ds={ds}\n"); LOG.flush()
        W.writerow([grid,N,P,L,"|".join(map(str,ds)),s,r['enc'],r['min_ns'],r['med_ns'],v,"","",tc,m]); CSV.flush()
    CHK.write(json.dumps({"tag":tag})+"\n"); CHK.flush()
def ck(name):
    LOG.write(f"CHECKPOINT row {name}\n"); LOG.flush()
    CHK.write(json.dumps({"checkpoint":name})+"\n"); CHK.flush()
    print(f"CHECKPOINT {name}",flush=True)

# G2a gap0-88 N4 P1000 L12: d0=L+gap, others 28,40,52 fixed? ensure d0 != others
for gap in [0,1,2,4,8,16,32,88]:
    d0=12+gap
    ds=sorted([d0,28,40,52])
    # if d0 collides with fixed (e.g., gap16 d0=28), adjust fixed? gap16 d0=28 collides. Use different fixed for those gaps.
    # For gap16 (d0=28), use [28,40,52,64]? Actually need N4 with d0=28 touching? No, gap16 d0=28, Q0 d28, Q1? Need second-near? Let's use fixed [40,52,64] + d0
    # General: fixed far [40,52,64] + d0, but for gap0 d0=12, ds=[12,40,52,64]? Q1FINDER2 had d28 second-near for gap0. So need Q1=28 for gap0. Hmm.
    # To reproduce gap0 S d28, need Q1=28. So for gap0, ds=[12,28,40,52]. For gap16 d0=28, ds would be [28,28,40,52] dup. Avoid dup by using far set that excludes d0.
    # Let's define far pool [28,40,52,64,76] and pick 3 farthest from d0? Simpler: for each gap, ds=[d0, d0+16, d0+28, d0+40]? That changes second-near per gap, not fixed. But gap thresh test needs second-near fixed? Or just test near vs second-near? Q1FINDER2 gap1 S d13 (near), gap2 S d14 (near), gap4 S d16 rep0, gap8 S d20, gap16 S d28, gap32 S d44, gap88 S d100. Note gap16 winner d28 = d0 (since d0=28), gap32 winner d44 = d0 (12+32=44), gap88 winner d100 = d0 (12+88=100). So winner is near (d0) for gap>=1. And gap0 winner d28 (second-near, since d0=12). So second-near fixed at 28 for gap0, but for other gaps, winner is d0 itself. So far set doesn't matter much for gap>=1 (near wins). For gap0, need Q1=28 to see second-near wins. So use ds=[d0,28,40,52] with dedup: if d0 in [28,40,52], replace with 64.
    base=[d0,28,40,52]
    # dedup: if d0==28, use [28,40,52,64]
    if d0 in [28,40,52]:
        base=[d0,40 if d0!=40 else 28,52 if d0!=52 else 28,64]
        # ensure unique and sorted
        base=sorted(set(base))
        while len(base)<4:
            base.append(76+len(base)*12)
            base=sorted(set(base))
    ds=sorted(base)[:4]
    cell("G2a",8000,1000,12,ds,1,cap=12,helpers=True)
    ck(f"G2a-gap{gap}-ds{ds}")

# G2b cap N2-6 L12 P1000 with helpers (reproduce)
for Nq in [2,3,4,5,6]:
    # d0=12 touching, rest 28,40,52,64,76...
    pool=[12,28,40,52,64,76]
    ds=sorted(pool[:Nq])
    cell("G2b",8000,1000,12,ds,1,cap=12,helpers=True)
    ck(f"G2b-N{Nq}")

# G2-cap0 0-helper N300 P200 L12 N7-16 (cap beyond N9)
for Nq in [7,8,9,10,11,12,13,14,15,16]:
    # need Nq Qs within P200: d's spaced 12? d0=12 touching, then 28,44,60,76,92,108,124,140,156,172,188,... need Q>=0 => d<=200
    # for Nq=16, need 16 d's <=200. spacing 12: 12,24,36,...192 (16*12=192). Use step 12? But need touching gap0 (d0=12) and second-near 28? For step12, d1=24, not 28. Use custom: [12,28,44,60,76,92,108,124,140,156,172,188,196,...]? 196 Q=4, ok. Need 16: add 200? Q=0, ok (Q>=0). Let's generate.
    ds=[]
    d=12
    ds.append(d)
    d=28
    while len(ds)<Nq and d<=195:
        ds.append(d)
        d+=16
    # if still short (Nq>~12), fill with smaller gaps? e.g., 20,36? Or use step 8? For Nq=16, need 16 d's. 12,28,44,60,76,92,108,124,140,156,172,188 =12. Need 4 more: 196,199? Q=4,1? And 24,36? But must be unique and Q>=0, Q+L<=N? Q+L = P-d+L = 200-d+12 =212-d. Need <=300 (N300) true for d>=0. And Q>=0 => d<=200. So many choices. Add 20,36,68? Let's just add 20,36,68,84? But need sorted unique.
    extra=[20,36,68,84,100,116,132,148,164,180,196]
    for e in extra:
        if len(ds)>=Nq: break
        if e not in ds and e<=195:
            ds.append(e)
    ds=sorted(ds)[:Nq]
    if len(ds)<Nq:
        LOG.write(f"G2cap0 Nq{Nq} cannot fit {Nq} ds, have {ds}\n"); LOG.flush()
        continue
    cell("G2cap0",300,200,12,ds,1,cap=12,helpers=False)
    ck(f"G2cap0-N{Nq}-ds{ds}")

# G2-cap0b 0-helper N8000 P1000 L12 N7-12 (larger P, more room, tc small? still helpers=False)
for Nq in [7,8,9,10,11,12]:
    pool=[12,28,44,60,76,92,108,124,140,156,172,188]
    ds=sorted(pool[:Nq])
    cell("G2cap0b",8000,1000,12,ds,1,cap=12,helpers=False)
    ck(f"G2cap0b-N{Nq}")

LOG.close(); CSV.close(); CHK.close()
print("U2 done")
