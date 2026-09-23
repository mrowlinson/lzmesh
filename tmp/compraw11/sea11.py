#!/usr/bin/env python3
# sea11.py — correlate prefix(P) with sea context at island boundary.
import random, struct, os, csv
BASE="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw11"
def sea(total=8192, seed=400):
    r=random.Random(seed)
    return bytes(r.getrandbits(8) for _ in range(total))
S=sea(8192,400)
# load measured
rows=list(csv.DictReader(open(os.path.join(BASE,"MEASURED11.csv"))))
# compute prefix = lit-(TOTAL-S) for COMP single
def get_prefix(r):
    if "t2ln" not in r["det"]: return None
    # det like t2ln11lit8155d0 ...
    import re
    m=re.search(r'lit(\d+)',r["det"])
    if not m: return None
    lit=int(m.group(1))
    total=int(r["total"]); s=int(r["S"])
    return lit-(total-s)
print("P prefix sea_before8 sea_after8 c41_before8 c41_after8 b8hash?")
for r in sorted([x for x in rows if x["total"]=="8192"], key=lambda x:int(x["P"])):
    P=int(r["P"]); pre=get_prefix(r)
    pre_s=str(pre) if pre is not None else "RAW"
    b=S[max(0,P-8):P]
    a=S[P+40:P+48] if P+40+8<=8192 else S[P+40:]
    c41b=sum(1 for x in b if x==0x41)
    c41a=sum(1 for x in a if x==0x41)
    print(f"P{P:4d} pre={pre_s:>3} before={' '.join(f'{x:02x}' for x in b)} c41={c41b} after={' '.join(f'{x:02x}' for x in a)} c41={c41a} C={r['C']}")
