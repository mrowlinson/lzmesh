"""run_e01_pos — e01 at P1998/P2000/P1999 for left comparison."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import *
for sz, pos in [(38,1998),(47,1998),(48,1998),(38,2000),(47,2000),(48,2000),(41,1999),(41,2000),(42,1999),(42,2000)]:
    data = island_input(sz, pos, "A")
    tag = f"e01_P{pos}_S{sz}"
    r = run_enc(data, "e01", tag)
    enc = r["enc"]
    w = walk(enc)
    b0 = w["blocks"][0]
    if b0["tag"]==0x00:
        print(f"e01 S{sz} P{pos} R enc={len(enc)}")
    else:
        pc = parse_comp(enc, b0)
        toks=pc["parts"]["toks"]; lens=pc["parts"]["lens"]
        dec,_=decode_lens(toks,lens)
        m0=dec[0].get("mlen") if dec else "?"
        l0=dec[0].get("lit_run") if dec else "?"
        print(f"e01 S{sz} P{pos} C enc={len(enc)} L={pc['litc']} t={pc['tc']} l0={l0} m0={m0} left={(l0-(pos-1)) if isinstance(l0,int) else '?'}")
print("DONE_E01_POS")
