"""run_b — margin curve 36..50 @P2000 e05 + e01 contrast."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import *

SIZES = list(range(36, 51))
POS = 2000

print("sz verdict enc margin fo L t l d flags bo sha match")
for sz in SIZES:
    data = island_input(sz, POS, "A")
    for algo in ["e05"]:
        tag = f"b_P{POS}_S{sz}_{algo}"
        r = run_enc(data, algo, tag)
        enc = r["enc"]; kv = r["kv"]
        w = walk(enc)
        b0 = w["blocks"][0] if w["blocks"] else {}
        if b0.get("tag") == 0x00:
            verdict = "R"
            margin = 8198 - len(enc)  # 0
            print(f"{sz:3d} {verdict} enc={len(enc)} margin={margin:+d} RAW sha={sha8(enc)} match={kv.get('match')}")
        else:
            pc = parse_comp(enc, b0)
            margin = 8198 - len(enc)
            print(f"{sz:3d} C enc={len(enc)} margin={margin:+d} fo={b0['fo']} L={pc['litc']} t={pc['tc']} l={pc['lc']} d={pc['dc']} f={pc['flags']:#x} bo={b0['bo']} sha={sha8(enc)} match={kv.get('match')}")
print("DONE_B")
