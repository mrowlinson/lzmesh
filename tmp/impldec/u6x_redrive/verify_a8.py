#!/usr/bin/env python3
"""u6x-a8 verify: ret==raw exact (47), REV-8 8/8, o79 identical, mut-spot agree-direction."""
import re, sys
R10L = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round10/added_r10.log"
OUT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/impldec/u6x_redrive/"
def load_ret(path):
    d = {}
    with open(path) as f:
        for line in f:
            p = line.split()
            if len(p) != 2: print(f"BADLINE {path}: {line.strip()}"); continue
            d[p[1]] = int(p[0])
    return d
# raw sizes from log
raw = {}
with open(R10L) as f:
    for line in f:
        m = re.match(r"\s+\('(\d+)', '([^']+)', '(0x[0-9a-f]+)', 'valid'\) raw=(\d+) stream=(\d+)", line)
        if m: raw[(m.group(1), m.group(2), m.group(3))] = int(m.group(4))
print(f"log valid rows: {len(raw)}")
# 1. valids ret==raw
v = load_ret(OUT + "a8valid.txt")
ok = bad = 0
for path, ret in sorted(v.items()):
    base = path.split("/")[-1]
    m = re.match(r"(\d\d)-(.+)-(0x[0-9a-f]+)-valid\.bin", base)
    key = (m.group(1).lstrip("0") or "0", m.group(2), m.group(3))
    # shard key in log is unpadded ('00' stays '00'? log shows '00'..'07' padded)
    key = (m.group(1), m.group(2), m.group(3))
    exp = raw.get(key)
    if exp is None: print(f"  NO-LOG-ROW {base}"); bad += 1
    elif ret != exp: print(f"  MISMATCH {base} ret={ret} raw={exp}"); bad += 1
    else: ok += 1
print(f"VALIDS ret==raw: {ok}/47 bad={bad}")
# 2. REV-8
r = load_ret(OUT + "a8rev8.txt")
ref = sum(1 for x in r.values() if x == 0)
print(f"REV-8 refused: {ref}/{len(r)}" + ("" if ref == len(r) == 8 else f"  FAIL: {r}"))
# 3. o79 identical pre/post
b = load_ret(OUT + "a8o79_base.txt"); a = load_ret(OUT + "a8o79_a8.txt")
ident = all(b.get(k) == a.get(k) for k in set(b) | set(a)) and len(b) == len(a)
print(f"O79 rows={len(a)} identical={ident} vals={sorted(a.values())}")
# 4. mut-spot agree-direction (all sampled oracle=ok => accept=agree)
mb = load_ret(OUT + "a8mut_base.txt"); ma = load_ret(OUT + "a8mut_a8.txt")
assert set(mb) == set(ma), "mut file set differs"
n = len(ma)
acc_b = sum(1 for x in mb.values() if x > 0); acc_a = sum(1 for x in ma.values() if x > 0)
flips_up = [k for k in ma if mb[k] == 0 and ma[k] > 0]
flips_dn = [k for k in ma if mb[k] > 0 and ma[k] == 0]
print(f"MUT-SPOT n={n} accept base={acc_b} a8={acc_a} flip-up={len(flips_up)} flip-down={len(flips_dn)}")
for k in flips_up: print(f"  UP {k.split('/')[-1]} 0->{ma[k]}")
for k in flips_dn: print(f"  DOWN {k.split('/')[-1]} {mb[k]}->0")
print("VERIFY_DONE")
