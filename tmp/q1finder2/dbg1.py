import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2")
from q2lib import *
TMP="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2"
def dbg(N,P):
    buf=build_contest(N,P,12,40,12,1)
    # check helpers lmax
    for H,d,L in [(P+64,8,16),(P+128,8,16),(7000,64,64),(7200,64,64)]:
        if H+L<=N:
            print(f"P{P} helper H{H} d{d} lmax={lmax_at(buf,H,d)} (want {L})")
    # big? also check contest
    print(f"P{P} contest l12={lmax_at(buf,P,12)} l40={lmax_at(buf,P,40)}")
    ipath=f"{TMP}/inputs/dbg-N{N}-P{P}.bin"; opath=f"{TMP}/out/dbg-N{N}-P{P}.lz"
    open(ipath,"wb").write(buf)
    d,line=qh_encdec(ipath,opath,trials=3)
    print(f"P{P} {line}")
    enc=open(opath,"rb").read()
    print(f"P{P} enc len {len(enc)} first 16: {enc[:16].hex(' ')}")
    blocks,msg=walk_blocks(enc)
    print(f"P{P} walk {msg} {blocks}")
    if blocks is None: return
    for b in blocks:
        if b.get("tag")==1:
            parse_block(enc,b)
            print(f"P{P} blk {b.get('decoded_size')} bo={b.get('bitstream_offset')} fo={b.get('footer_offset')} flags={b.get('flags'):04x} modes={b.get('modes')} tc={b.get('token_count')} lc={b.get('length_count')} lic={b.get('literal_count')} dc={b.get('distance_count')} huff={b.get('huffman_any')}")
            if not b.get("huffman_any"):
                print(f"  toks={b['toks'][:20].hex(' ')}... len={len(b['toks'])}")
                print(f"  lens={b['lens'][:20].hex(' ')}... len={len(b['lens'])}")
                print(f"  dsyms={b['dsyms'][:20].hex(' ')}... len={len(b['dsyms'])}")
                print(f"  lits0={b['lits'][:16].hex(' ')}... len={len(b['lits'])}")
                tinfo,li,ok=decode_len_fields(b["toks"],b["lens"])
                print(f"  lens ok={ok} li={li} tinfo={[(hex(t['tb']),t['lit'],t['mlen'],t['new'],t['rep']) for t in (tinfo[:10] if tinfo else [])]}")
for P in [1000,5000]:
    dbg(8000,P)
