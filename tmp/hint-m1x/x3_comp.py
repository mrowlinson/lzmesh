#!/usr/bin/env python3
"""M1X x3: s07 companion — trial upstream miss at oracle #517/#518 (Q3329/Q3335).
Leg classification: atlas + KO + trial lift-scan. Predict trial+heal."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/m0")
from m0_common import oenc, enc, all_takes, lcp
TRIAL = [R + "/tmp/wt-x-tc2rework/port/port_cli", "enc", "e09"]
BASE = [R + "/tmp/wt-m1x-base/port/port_cli", "enc", "e09"]
VDIR = R + "/tmp/verify-w/m7-full/vectors"
V = open(f"{VDIR}/s07-n4095-alphabet-0xe09.bin", "rb").read()

ot = all_takes(oenc(V, "e09"), "O")
tt = all_takes(enc(TRIAL, V), "T")
bt = all_takes(enc(BASE, V), "B")
print(f"nt o/t/b = {len(ot)}/{len(tt)}/{len(bt)}")
print("oracle #510..525:")
for j in range(510, min(526, len(ot))):
    m, run, ml, d, nw = ot[j]
    print(f"  o t{j}: m={m} run={run} len={ml} d={d} Q={m+run} S={m+run-d} new={nw}")
print("trial takes m in [3300,3360):")
for j, (m, run, ml, d, nw) in enumerate(tt):
    if 3300 <= m <= 3360:
        print(f"  t t{j}: m={m} run={run} len={ml} d={d} Q={m+run} S={m+run-d} new={nw}")
print("base takes m in [3300,3360):")
for j, (m, run, ml, d, nw) in enumerate(bt):
    if 3300 <= m <= 3360:
        print(f"  b t{j}: m={m} run={run} len={ml} d={d} Q={m+run} S={m+run-d} new={nw}")

def atlas(V, q, top=8):
    cands = []
    for s in range(0, q):
        L = lcp(V, s, q)
        if L >= 3:
            cands.append((L, q - s, s))
    cands.sort(reverse=True)
    return cands[:top]

def ko_vec(V, i):
    d = bytearray(V); d[i] ^= 0xFF; return bytes(d)

def covering(takes, q):
    return [(j, t) for j, t in enumerate(takes) if t[0] + t[1] == q and t[2] >= 3]

for (Q, S, tag) in [(3329, 1989, "#517"), (3335, 276, "#518")]:
    print(f"===== oracle {tag} Q={Q} S={S} lcp={lcp(V, S, Q)} =====")
    print(f"  atlas@{Q}: {atlas(V, Q)}")
    kot = all_takes(oenc(ko_vec(V, S), "e09"), "K")
    print(f"  oracle KO@{S}: take@Q: {covering(kot, Q)[:2] if covering(kot, Q) else 'NONE (reads S)'}")
    ktt = all_takes(enc(TRIAL, ko_vec(V, S)), "K")
    print(f"  trial KO@{S}: take@Q: {covering(ktt, Q)[:2] if covering(ktt, Q) else 'NONE'} "
          f"(trial was {covering(tt, Q)[:2] if covering(tt, Q) else 'NONE'})")
    lifts = []
    for i in range(0, Q):
        try:
            pt = all_takes(enc(TRIAL, ko_vec(V, i)), "P")
        except Exception:
            continue
        for (jj, t) in covering(pt, Q):
            if t[0] + t[1] - t[3] == S:
                lifts.append(i)
    print(f"  trial lift-scan [0,{Q}): {len(lifts)} S-exact lifts: {lifts[:15]}")
