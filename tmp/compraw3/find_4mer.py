"""find_4mer — 4-byte prefix collisions for poison 8-mers."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import sea
o = sea(0xC0FFEE)
from collections import defaultdict
m4 = defaultdict(list)
for i in range(8192-4):
    # skip island region? No, search orig sea full
    m4[o[i:i+4]].append(i)
for i in [2657,2658,2659,2660,2661,2662,2663,2664,2665,2666,2667,2668,2669,2670,2671]:
    key = o[i:i+4]
    pos = m4[key]
    print(f"@{i} {key.hex(' ')} n={len(pos)} {pos[:10]}")
