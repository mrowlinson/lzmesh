"""run_b_e01 — e01 margin curve 36..50 @P2000 for contrast."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import *
for sz in range(36, 51):
    data = island_input(sz, 2000, "A")
    tag = f"b_e01_P2000_S{sz}"
    r = run_enc(data, "e01", tag)
    enc = r["enc"]; kv = r["kv"]
    w = walk(enc)
    b0 = w["blocks"][0] if w["blocks"] else {}
    if b0.get("tag") == 0x00:
        print(f"{sz:3d} R enc={len(enc)} sha={sha8(enc)}")
    else:
        pc = parse_comp(enc, b0)
        print(f"{sz:3d} C enc={len(enc)} margin={8198-len(enc):+d} fo={b0['fo']} L={pc['litc']} t={pc['tc']} l={pc['lc']} d={pc['dc']} sha={sha8(enc)}")
print("DONE_B_E01")
