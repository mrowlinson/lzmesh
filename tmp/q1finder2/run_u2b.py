import sys, os, json
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2")
from q2lib import *
TMP="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2"
LOG=f"{TMP}/logs/U2-slot2.log"
open(LOG,"w").write("")
def cell(tag,N,P,dists,L,seed):
    buf=build_Ncollide(N,P,dists,L,seed)
    lms=[lmax_at(buf,P,d) for d in dists]
    ipath=f"{TMP}/inputs/{tag}.bin"; opath=f"{TMP}/out/{tag}.lz"
    open(ipath,"wb").write(buf)
    dd,line=qh_encdec(ipath,opath,trials=7)
    enc=open(opath,"rb").read()
    blocks,msg=walk_blocks(enc)
    if blocks is None:
        s=f"{tag} WALK-FAIL {msg} enc{dd.get('enc')} lms={lms}"; print(s,flush=True); open(LOG,"a").write(s+"\n"); return
    for b in blocks:
        if b.get("tag")==1: parse_block(enc,b)
    if any(b.get("huffman_any") for b in blocks if b.get("tag")==1):
        s=f"{tag} HUFFMAN enc{dd.get('enc')} ns{dd.get('ns_min')} lms={lms}"; print(s,flush=True); open(LOG,"a").write(s+"\n"); return
    if len(blocks)==2 and blocks[0].get("tag")==0:
        s=f"{tag} RAW enc{dd.get('enc')} lms={lms}"; print(s,flush=True); open(LOG,"a").write(s+"\n"); return
    ok,gtoks,recent,msg2=replay_stream(buf,enc,blocks)
    if not ok:
        s=f"{tag} REPLAY-FAIL {msg2} enc{dd.get('enc')} lms={lms}"; print(s,flush=True); open(LOG,"a").write(s+"\n"); return
    vc,vd=classify_P(buf,enc,blocks,gtoks,P)
    tc=sum(b.get("token_count",0) for b in blocks if b.get("tag")==1)
    s=f"{tag} {vc} {vd} tc{tc} enc{dd.get('enc')} ns{dd.get('ns_min')}/{dd.get('ns_med')} lms={lms}"
    print(s,flush=True); open(LOG,"a").write(s+"\n")
for N in [7,8,9,10]:
    dists=[12+16*i for i in range(N)]
    cell(f"U2d-N300-N{N}",300,200,dists,12,1)
for N in [7,8,9,10]:
    dists=[9+16*i for i in range(N)]
    cell(f"U2e-base9-N{N}",8000,1000,dists,9,1)
print("U2 followup done")
