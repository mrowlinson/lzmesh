"""run_c_detail — detailed dumps for key alignment cells."""
import sys, os
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import *
CELLS = [
    (47, 2000), (47, 1998), (47, 1994), (47, 1992),
    (41, 2000), (41, 1999), (41, 1994),
    (38, 2000), (38, 1998), (38, 1993),
    (48, 1999), (48, 1998), (48, 2000),
    (42, 1999), (42, 2000),
]
for sz, pos in CELLS:
    data = island_input(sz, pos, "A")
    tag = f"c_P{pos}_S{sz}"
    # re-use existing .lz from previous run if present, else encode
    r = run_enc(data, "e05", tag + "_d")
    enc = r["enc"]
    w = walk(enc)
    b0 = w["blocks"][0]
    print(f"=== S{sz} P{pos} enc={len(enc)} sha={sha8(enc)} tag={b0['tag']:02x} ===")
    if b0["tag"] == 0x01:
        pc = parse_comp(enc, b0)
        print(f" fo={b0['fo']} bo={b0['bo']} flags={pc['flags']:#x} t={pc['tc']} l={pc['lc']} L={pc['litc']} d={pc['dc']}")
        toks = pc["parts"]["toks"]; lens = pc["parts"]["lens"]
        if isinstance(toks, bytes):
            print(f" toks={toks.hex(' ')} lens={lens.hex(' ')}")
            dec, cur = decode_lens(toks, lens)
            for j, d in enumerate(dec):
                print(f"  tok{j} lit={d.get('lit_run')} mlen={d.get('mlen')} rep={d.get('rep')} nd={d.get('new_dist')}")
        print(f" bs_len={len(pc['bs'])} bs={pc['bs'].hex(' ')}")
        print(f" lits_sha={sha8(pc['parts']['lits']) if isinstance(pc['parts']['lits'],bytes) else '?'}")
    else:
        print(f" RAW ds={b0['ds']}")
print("DONE_C_DETAIL")
