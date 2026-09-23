"""find_repeats_full — 8-mer repeats in full 8192 orig sea for 2657..2673."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import sea
o = sea(0xC0FFEE)
from collections import defaultdict
m = defaultdict(list)
for i in range(0, 8192-8):
    m[o[i:i+8]].append(i)
print("full-8192 collisions for 8-mers @2655..2675:")
for i in range(2655, 2676):
    pos = m[o[i:i+8]]
    print(f" @{i} {o[i:i+8].hex(' ')} n={len(pos)} {pos if len(pos)>1 else ''}")
# also 4-mer? rep matches len2+ don't need 8-mer. Check 2-byte: which positions have dist-1 len2+ (run)?
print("--- dist1 len2+ runs in 2600..2700 ---")
for i in range(2600, 2700):
    if o[i]==o[i-1]:
        # extend
        j=i
        while j<8192 and o[j]==o[i-1]:
            j+=1
        print(f" run @{i-1} len{j-(i-1)} byte={o[i-1]:02x}")
        # skip ahead? no, just report
