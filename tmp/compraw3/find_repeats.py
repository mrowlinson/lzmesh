"""find_repeats — 8-mer repeats in orig sea, focus 2657..2673."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import sea
o = sea(0xC0FFEE)
# map 8-mer -> positions (first 4000 only, to limit)
from collections import defaultdict
m = defaultdict(list)
for i in range(0, 4000):
    mer = o[i:i+8]
    m[mer].append(i)
# repeats involving 2657..2673 window (8-mers starting 2650..2673)
print("8-mers starting 2650..2675, collisions in 0..4000:")
for i in range(2650, 2676):
    mer = o[i:i+8]
    pos = m[mer]
    if len(pos) > 1:
        print(f" @{i} {mer.hex(' ')} occurs at {pos}")
    else:
        print(f" @{i} {mer.hex(' ')} unique")
# also check island-edge mixed 8-mers (sea tail + A head) for collisions
# island at 2000 size41: mixed mers at 1993..1999 (sea[1993..1999]+A...)
print("--- island-edge mixed 8-mers (pos 1993..1999 + A head) collisions? ---")
for p in range(1993, 2000):
    mer = bytearray()
    for k in range(8):
        ap = p+k
        if ap >= 2000:
            mer.append(0x41)
        else:
            mer.append(o[ap])
    mer = bytes(mer)
    # search in sea 0..4000 (excluding island region itself, since island overwrites)
    hits = []
    for i in range(0, 4000):
        if i in range(1993, 2050):
            continue
        if o[i:i+8] == mer:
            hits.append(i)
    print(f" edge @{p} {mer.hex(' ')} sea-hits: {hits if hits else 'none'}")
