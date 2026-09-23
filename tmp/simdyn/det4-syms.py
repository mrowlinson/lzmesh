import struct, collections
SD = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/simdyn"
post = open(SD + "/scratch-post-r16.bin", "rb").read()
lens = list(post[18512:18768])
syms = list(post[18768:19024])
print(f"lens_nonzero={sum(1 for L in lens if L)} lens_max={max(lens)}")
print(f"syms_len={len(syms)} syms_uniq={len(set(syms))} syms_min={min(syms)} syms_max={max(syms)} syms_is_perm={sorted(syms) == list(range(256))}")
# group lens by value: which symbols have each length?
from collections import defaultdict
bylen = defaultdict(list)
for sym, L in enumerate(lens):
    if L:
        bylen[L].append(sym)
for L in sorted(bylen):
    print(f"len{L}_count={len(bylen[L])} syms={bylen[L][:12]}")
# check if syms order corresponds to sorted-by-length?
print(f"syms_first32={syms[:32]}")
# range-coder check: count 00 04 bigrams in post?
cnt0004 = sum(1 for i in range(len(post) - 1) if post[i] == 0 and post[i + 1] == 4)
print(f"count_0004_bigram={cnt0004}")
# FSE freq scan: look for 256×u16 summing to 1<<L?
import struct as st
for L in (8, 10, 12, 14, 16):
    target = 1 << L
    found = 0
    for off in range(0, 19024 - 512, 2):
        v = st.unpack_from('<256H', post, off)
        if sum(v) == target and v.count(0) < 248:
            print(f"FSE_cand off={off} L={L} nonzero={256 - v.count(0)}")
            found += 1
            if found > 3:
                break
    if not found:
        print(f"FSE_L{L}_none")
