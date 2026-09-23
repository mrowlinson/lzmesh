"""find_9mer — 9+ byte repeats in orig sea with one end in 2041..3100."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import sea
o = sea(0xC0FFEE)
from collections import defaultdict
# 8-mer map full
m = defaultdict(list)
for i in range(8192-8):
    m[o[i:i+8]].append(i)
# for each pos in 2041..3100, check if 8-mer repeats, extend to get match len
found = []
for i in range(2041, 3100):
    pos = m[o[i:i+8]]
    if len(pos) > 1:
        for j in pos:
            if j == i: continue
            # extend
            k = 8
            while i+k < 8192 and j+k < 8192 and o[i+k]==o[j+k]:
                k+=1
            # extend backwards?
            b = 0
            while i-b-1>=0 and j-b-1>=0 and o[i-b-1]==o[j-b-1]:
                b+=1
            if k >= 9 or True:
                found.append((i,j,k,b))
                break
        #else unique, skip
print(f"8-mer repeats in 2041..3100: {len(found)} positions")
for i,j,k,b in found[:20]:
    print(f" @{i} matches @{j} len_fwd={k} len_back={b} dist={abs(i-j)}")
if not found:
    print("NONE — no 8-mer repeats in 2041..3100 anywhere in 8192")
