#!/usr/bin/env python3
"""r19memo arcs extract: guard/call/body line counts per level (2 encodes)."""
import json
import sys

N = '/Volumes/NVME/lzmesh-cleanroom/waves/r19-memo'
# (label, line): guards (g), calls (c), body heads (b)
SITES = [
    ('S1-g', 14140), ('S1-c', 14141),
    ('S2-g', 14149), ('S2-in', 14160), ('S2-c', 14161),
    ('S3-g', 14352), ('S3-c', 14357),
    ("S4'-g", 14401), ("S4'-c", 14403),
    ("S5'-g", 14429), ("S5'-c", 14430),
    ('S6-g', 14504), ('S6-in', 14510), ('S6-c', 14511),
    ('S7-arm', 14642), ('S7-in', 14649), ('S7-c', 14651),
    ('S8-g', 14780), ('S8-c', 14781),
    ('k2-body', 12770), ('t4-body', 13674),
]


def counts(lv):
    d = json.load(open(f'{N}/cov/mL{lv}.cov.json'))
    files = d['data'][0]['files']
    enc = next(f for f in files if f['filename'].endswith('enc_tip.c'))
    segs = enc['segments']
    # segments: [line, col, count, hasCount, isRegionEntry, ...]; take max
    # count covering each target line (region entries).
    out = {}
    for (label, ln) in SITES:
        best = 0
        for s in segs:
            if s[0] == ln and s[3]:
                best = max(best, s[2])
        out[label] = best
    return out


res = {lv: counts(lv) for lv in (1, 5, 9)}
hdr = f"{'site':8s} {'mL1':>12s} {'mL5':>12s} {'mL9':>12s}"
print(hdr)
for (label, ln) in SITES:
    print(f"{label:8s} {res[1][label]:12d} {res[5][label]:12d} "
          f"{res[9][label]:12d}  (L{ln})")
