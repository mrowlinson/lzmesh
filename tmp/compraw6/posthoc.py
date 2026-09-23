"""posthoc.py: byte-only analysis of why takes didn't fire. No encoder."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from c6lib import SEEDS, P, gen_input, gen_sea

for seed in SEEDS:
    S = 41
    d = gen_input(seed, S)
    end = P + S
    n = len(d)
    # global 3-mer repeat census (whole input, incl island-overlap, excl 414141)
    pos_of = {}
    for p in range(n - 2):
        k = d[p:p + 3]
        if k == b'\x41\x41\x41':
            continue
        pos_of.setdefault(k, []).append(p)
    reps = {k: v for k, v in pos_of.items() if len(v) >= 2}
    print(f"seed={seed}: distinct repeated 3-mers (excl 41^3) = {len(reps)}")
    for k, ps in sorted(reps.items(), key=lambda kv: kv[1][1]):
        a, b = ps[0], ps[1]
        back = (a > 0 and d[a-1] == d[b-1])
        # full forward len
        L = 0
        while b+L < n and d[a+L] == d[b+L]:
            L += 1
        where = "DOWN" if b >= end else ("UP" if b+3 <= P else "EDGE/ISL")
        print(f"  mer={k.hex()} src={a} dst={b} dist={b-a} fwdlen={L} backext={int(back)} cnt={len(ps)} {where} lit1={b-end}")
