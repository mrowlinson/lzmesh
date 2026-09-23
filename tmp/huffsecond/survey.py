#!/usr/bin/env python3
"""survey: find multi-block HUFF streams. writes only here."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import run_enc, run_dec, walk, parse_footer, lane_index_info
HERE=os.path.dirname(os.path.abspath(__file__))
def gen_text(n, alphabet=26, seed=1):
    r=random.Random(seed)
    # english-ish: skewed + repeats for matches
    words=[ "".join(chr(97+r.randrange(alphabet)) for _ in range(1+r.randrange(8))) for _ in range(200)]
    out=[]
    while sum(len(w)+1 for w in out)<n:
        out.append(r.choice(words))
    s=" ".join(out).encode()[:n]
    # inject long-range repeats every ~8k to force matches + keep HUFF
    b=bytearray(s)
    for off in range(8000,len(b)-200,8000):
        cp=min(1500,len(b)-off)
        b[off:off+cp]=b[off-7000:off-7000+cp]
    return bytes(b[:n])

def gen_alpha(n, alpha, seed=2):
    r=random.Random(seed)
    base=[r.randrange(alpha) for _ in range(n)]
    # add matches
    for off in range(5000,n-500,5000):
        cp=min(2000,n-off)
        base[off:off+cp]=base[off-4000:off-4000+cp]
    return bytes(base)

def trial(name, data):
    enc,so,se=run_enc(data)
    if enc is None:
        print(f"{name} ENC-REJECT {so} {se}"); return None
    clean,blks,err=walk(enc)
    ncomp=sum(1 for b in blks if b.get("tag")==1)
    print(f"{name} in={len(data)} enc={len(enc)} clean={clean} blocks={len(blks)} comp={ncomp} err={err}")
    for b in blks:
        if b.get("tag")==1:
            f=parse_footer(enc,b); li=lane_index_info(enc,b)
            print(f"  pos={b['pos']} ds={b['decoded_size']} bo={b['bitstream_offset']} fo={b['footer_offset']} len={b['len']} flags=0x{f['flags']:04x} modes={f['modes']} tc={f['token_count']} lc={f['length_count']} litc={f['literal_count']} dc={f['distance_count']} idxbits={li.get('index_bits')} rs={li.get('region_size')}")
    # roundtrip check
    ok,n,out,so2,se2=run_dec(enc)
    match=(out==data) if ok else False
    print(f"  roundtrip ok={ok} n={n} match={match}")
    return enc,blks

if __name__=="__main__":
    log=[]
    for sz in [30000,60000,100000,150000]:
        for alpha in [4,8,16,26]:
            enc_blks=trial(f"alpha{alpha}-{sz}", gen_alpha(sz,alpha,seed=sz+alpha))
            print("")
    for sz in [30000,60000,100000,150000,250000]:
        trial(f"text-{sz}", gen_text(sz,seed=sz))
        print("")
