"""run_c — alignment: sizes x pos P2000±8, e05."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import *
SIZES = [38,39,40,41,42,46,47,48]
POSLO, POSHI = 1992, 2008
ALGO = "e05"
# header
print("pos\\"+"sz " + " ".join(f"{s:>4d}" for s in SIZES))
for pos in range(POSLO, POSHI+1):
    cells = []
    for sz in SIZES:
        data = island_input(sz, pos, "A")
        tag = f"c_P{pos}_S{sz}"
        r = run_enc(data, ALGO, tag)
        enc = r["enc"]
        w = walk(enc)
        v = "R" if w["blocks"][0]["tag"]==0x00 else "C"
        # enc size for C, else R
        if v=="C":
            cells.append(f"{len(enc)}")
        else:
            cells.append("   R")
    print(f"{pos} " + " ".join(f"{c:>4s}" for c in cells))
print("DONE_C")
