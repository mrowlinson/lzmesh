import sys, os, json
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2")
from q2lib import *
TMP="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2"
LOG=f"{TMP}/logs/U7U10.log"
open(LOG,"w").write("")
def clog(s): print(s,flush=True); open(LOG,"a").write(s+"\n")
# U10 edges 1283-1287
for P in [1283,1284,1285,1286,1287]:
    for s in [1,2]:
        buf=build_contest(8000,P,12,40,12,s)
        tag=f"U10-P{P}-s{s}"
        ipath=f"{TMP}/inputs/{tag}.bin"; opath=f"{TMP}/out/{tag}.lz"
        open(ipath,"wb").write(buf)
        dd,line=qh_encdec(ipath,opath,trials=7)
        enc=open(opath,"rb").read()
        blocks,msg=walk_blocks(enc)
        if blocks is None:
            clog(f"{tag} WALK-FAIL {msg} enc{dd.get('enc')}"); continue
        for b in blocks:
            if b.get("tag")==1: parse_block(enc,b)
        if any(b.get("huffman_any") for b in blocks if b.get("tag")==1):
            clog(f"{tag} HUFFMAN enc{dd.get('enc')}"); continue
        if len(blocks)==2 and blocks[0].get("tag")==0:
            clog(f"{tag} RAW enc{dd.get('enc')} ns{dd.get('ns_min')}"); continue
        ok,gtoks,recent,msg2=replay_stream(buf,enc,blocks)
        if not ok:
            clog(f"{tag} REPLAY-FAIL {msg2} enc{dd.get('enc')}"); continue
        vc,vd=classify_P(buf,enc,blocks,gtoks,P)
        tc=sum(b.get("token_count",0) for b in blocks if b.get("tag")==1)
        # helper discovery? post at P+64,128, big at 7000,7200: check if tokens at those positions (match start)
        helps=[]
        for H in [P+64,P+128,7000,7200]:
            found=[t for t in gtoks if t["lit_end"]==H]
            helps.append(f"{H}:{'S'+str(found[0]['d']) if found else '-'}")
        clog(f"{tag} {vc} {vd} tc{tc} enc{dd.get('enc')} ns{dd.get('ns_min')} helps={helps}")
# U7 targeted rep1 L2: 3 prior matches d10,d20,d30 L12, then P L2 with d20 (recent1)
# build: N8000, P=2000, prior at 1000 (d10 L12), 1200 (d20 L12), 1400 (d30 L12)? recent after: [30,20,10,1]? Actually need sequential: 1000 d10, 1200 d20, 1400 d30. Then P2000 L2 with d20 (recent1).
# plant: filler rand seed1, islands: A (d10 L12 at 990/1000), B (d20 L12 at 1180/1200), C (d30 L12 at 1370/1400), D (L2 at 1980/2000 with d20? Q=1980, P=2000, d20. Need Q bytes = P bytes (2 bytes). Q=1980 random? Plant 2 bytes.
# guards minimal (Q-1, Q+L). helpers post+big.
for trial in ["rep1-L2"]:
    N=8000; P=2000; seed=1
    buf=base_filler(N,seed)
    intervals=[]
    # prior A: Q990/P1000 d10 L12
    islA=rand_bytes(12,7000001)
    plant(buf,990,islA); plant(buf,1000,islA); intervals+= [(990,1002),(1000,1012)]
    ensure_guard(buf,intervals,990,1000); forward_guard(buf,intervals,990,1000,12)
    # B: Q1180/P1200 d20 L12
    islB=rand_bytes(12,7000002)
    plant(buf,1180,islB); plant(buf,1200,islB); intervals+= [(1180,1192),(1200,1212)]
    ensure_guard(buf,intervals,1180,1200); forward_guard(buf,intervals,1180,1200,12)
    # C: Q1370/P1400 d30 L12
    islC=rand_bytes(12,7000003)
    plant(buf,1370,islC); plant(buf,1400,islC); intervals+= [(1370,1382),(1400,1412)]
    ensure_guard(buf,intervals,1370,1400); forward_guard(buf,intervals,1370,1400,12)
    # D: Q1980/P2000 d20 L2
    islD=rand_bytes(2,7000004)
    plant(buf,1980,islD); plant(buf,2000,islD); intervals+= [(1980,1982),(2000,2002)]
    ensure_guard(buf,intervals,1980,2000); forward_guard(buf,intervals,1980,2000,2)
    add_post_helpers(buf,P,intervals)
    add_big_helpers(buf,P,intervals,N)
    # lmax checks
    lA=lmax_at(buf,1000,10); lB=lmax_at(buf,1200,20); lC=lmax_at(buf,1400,30); lD=lmax_at(buf,2000,20)
    tag="U7-rep1-L2"
    ipath=f"{TMP}/inputs/{tag}.bin"; opath=f"{TMP}/out/{tag}.lz"
    open(ipath,"wb").write(buf)
    dd,line=qh_encdec(ipath,opath,trials=7)
    enc=open(opath,"rb").read()
    blocks,msg=walk_blocks(enc)
    if blocks is None:
        clog(f"{tag} WALK-FAIL {msg} lA={lA} lB={lB} lC={lC} lD={lD}"); 
    else:
        for b in blocks:
            if b.get("tag")==1: parse_block(enc,b)
        if any(b.get("huffman_any") for b in blocks if b.get("tag")==1):
            clog(f"{tag} HUFFMAN enc{dd.get('enc')} lD={lD}")
        elif len(blocks)==2 and blocks[0].get("tag")==0:
            clog(f"{tag} RAW enc{dd.get('enc')} lD={lD}")
        else:
            ok,gtoks,recent,msg2=replay_stream(buf,enc,blocks)
            if not ok:
                clog(f"{tag} REPLAY-FAIL {msg2} enc{dd.get('enc')} lD={lD}")
            else:
                vc,vd=classify_P(buf,enc,blocks,gtoks,P)
                # prior winners at 1000,1200,1400?
                vA,_=classify_P(buf,enc,blocks,gtoks,1000)
                vB,_=classify_P(buf,enc,blocks,gtoks,1200)
                vC,_=classify_P(buf,enc,blocks,gtoks,1400)
                # recent at P? need tokens before P: find idx of token covering P, recent before? replay gives recent after all, not per-token. Approximate via gtoks order: tokens before P set recent. List d's of prior 3 matches?
                prior=[t for t in gtoks if t["m_end"]<=P][-5:]
                clog(f"{tag} {vc} {vd} enc{dd.get('enc')} ns{dd.get('ns_min')} lD={lD} priorA={vA} B={vB} C={vC} priorDs={[(t['d'],t['mlen'],t['new'],t['rep']) for t in prior]}")
# U1 d256 repro K5,6 at P1000 (prior Q1FINDER d256 K6 S)
for K in [5,6]:
    buf=build_single(8000,1000,256,K,1)
    lk=lmax_at(buf,1000,256)
    tag=f"U1-d256-K{K}"
    ipath=f"{TMP}/inputs/{tag}.bin"; opath=f"{TMP}/out/{tag}.lz"
    open(ipath,"wb").write(buf)
    dd,line=qh_encdec(ipath,opath,trials=7)
    enc=open(opath,"rb").read()
    blocks,msg=walk_blocks(enc)
    if blocks is None:
        clog(f"{tag} WALK-FAIL lmax={lk}"); continue
    for b in blocks:
        if b.get("tag")==1: parse_block(enc,b)
    if any(b.get("huffman_any") for b in blocks if b.get("tag")==1):
        clog(f"{tag} HUFFMAN enc{dd.get('enc')} lmax={lk}"); continue
    if len(blocks)==2 and blocks[0].get("tag")==0:
        clog(f"{tag} RAW enc{dd.get('enc')} lmax={lk}"); continue
    ok,gtoks,recent,msg2=replay_stream(buf,enc,blocks)
    if not ok:
        clog(f"{tag} REPLAY-FAIL {msg2} enc{dd.get('enc')} lmax={lk}"); continue
    vc,vd=classify_P(buf,enc,blocks,gtoks,1000)
    clog(f"{tag} {vc} {vd} enc{dd.get('enc')} ns{dd.get('ns_min')} lmax={lk}")
print("U7U10 done")
