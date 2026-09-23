import os, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2")
from q2lib import *
TMP="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2"
def cell(name, N,P,d1,d2,L,seed):
    buf=build_contest(N,P,d1,d2,L,seed)
    # ties
    l1=lmax_at(buf,P,d1); l2=lmax_at(buf,P,d2)
    ties=ties_scan(buf,P,9,80)
    ipath=f"{TMP}/inputs/{name}.bin"; opath=f"{TMP}/out/{name}.lz"
    open(ipath,"wb").write(buf)
    d,line=qh_encdec(ipath,opath,trials=7)
    enc=open(opath,"rb").read()
    blocks,msg=walk_blocks(enc)
    if blocks is None:
        print(f"{name} WALK-FAIL {msg} {line} l1={l1} l2={l2} ties={ties}")
        return
    for b in blocks:
        if b.get("tag")==1: parse_block(enc,b)
    # check huffman?
    huff=any(b.get("huffman_any") for b in blocks if b.get("tag")==1)
    if huff:
        print(f"{name} HUFFMAN {line} l1={l1} l2={l2} ties={ties} flags={[b.get('flags') for b in blocks if b.get('tag')==1]}")
        return
    ok,gtoks,recent,msg2=replay_stream(buf,enc,blocks)
    if not ok:
        print(f"{name} REPLAY-FAIL {msg2} {line} l1={l1} l2={l2} ties={ties}")
        return
    vc,vd=classify_P(buf,enc,blocks,gtoks,P)
    print(f"{name} {vc} {vd} enc={d['enc']} ns_min={d['ns_min']} med={d['ns_med']} l1={l1} l2={l2} ties={ties} tc={sum(b.get('token_count',0) for b in blocks if b.get('tag')==1)}")
for N,P in [(8000,1000),(8000,5000),(8000,188),(8000,1188),(300,200)]:
    cell(f"smoke-N{N}-P{P}",N,P,12,40,12,1)
