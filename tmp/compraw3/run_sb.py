"""run_suffix_bisect — which suffix bytes flip S41/S47 @P2000 e05?
Orig sea C0FFEE, alt 0x1. Suffix starts at POS+SZ. Replace suffix prefix of len K with alt, rest orig. Find minimal K that flips R->C. Then single-byte flips.
"""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import sea, run_enc, walk, sha8
ORIG=0xC0FFEE; ALT=0x1; POS=2000

def build(sz, k_alt_prefix):
    """orig sea, island at POS, suffix: first k_alt_prefix bytes from alt, rest orig."""
    o = sea(ORIG); a = sea(ALT)
    out = bytearray(8192)
    out[0:POS] = o[0:POS]
    out[POS:POS+sz] = b"A"*sz
    s0 = POS+sz
    for i in range(s0, 8192):
        if i - s0 < k_alt_prefix:
            out[i] = a[i]
        else:
            out[i] = o[i]
    return bytes(out)

for sz in [41,47]:
    print(f"=== S{sz} suffix-prefix bisect (K alt bytes after island) ===")
    # coarse: K = 0,1,2,4,8,16,32,64,128,256,512,1024, rest
    for k in [0,1,2,4,8,16,32,64,128,256,512,1024,2048,4096,6144]:
        if k > 8192-(POS+sz):
            continue
        data = build(sz, k)
        tag = f"sb_S{sz}_K{k}"
        r = run_enc(data, "e05", tag)
        enc = r["enc"]
        w = walk(enc)
        v = "R" if w["blocks"][0]["tag"]==0x00 else f"C{len(enc)}"
        print(f" K={k:5d} {v} sha={sha8(enc)}")
print("DONE_SB")
