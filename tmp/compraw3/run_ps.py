"""run_prefix_suffix — isolate prefix vs suffix for 41/47 holes @P2000 e05.
Orig sea C0FFEE. Variant A: orig prefix 0..2000, alt suffix 2000+ (seed 0x1).
Variant B: alt prefix, orig suffix. Island A at 2000.
"""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import sea, island_input, run_enc, walk, sha8, parse_comp, decode_lens
ORIG = 0xC0FFEE
ALT = 0x1
POS = 2000

def mixed_input(size, pos, prefix_seed, suffix_seed):
    pre = sea(prefix_seed)[:pos]
    # suffix sea from suffix_seed, but need bytes at absolute positions pos+size..
    # use suffix_seed sea shifted: take suffix_seed[pos+size : 8192] to preserve pos alignment
    suf_full = sea(suffix_seed)
    total = 8192
    out = bytearray(total)
    out[0:pos] = pre
    out[pos:pos+size] = b"A"*size
    out[pos+size:] = suf_full[pos+size:total]
    return bytes(out)

for sz in [41, 47, 38, 39]:
    for label, pseed, sseed in [("orig/orig", ORIG, ORIG), ("orig/alt", ORIG, ALT), ("alt/orig", ALT, ORIG), ("alt/alt", ALT, ALT)]:
        data = mixed_input(sz, POS, pseed, sseed)
        tag = f"ps_S{sz}_{label.replace('/','_')}"
        r = run_enc(data, "e05", tag)
        enc = r["enc"]
        w = walk(enc)
        b0 = w["blocks"][0]
        if b0["tag"]==0x00:
            print(f"S{sz} {label} e05 R enc={len(enc)}")
        else:
            pc = parse_comp(enc, b0)
            print(f"S{sz} {label} e05 C enc={len(enc)} L={pc['litc']} sha={sha8(enc)}")
print("DONE_PS")
