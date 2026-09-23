#!/usr/bin/env python3
# gen_table.py — render per-leg markdown table from host_m38.tsv + dut full/partial.
import sys, glob

R4 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ios/round4"

def load(p):
    d = {}
    for ln in open(p):
        f = ln.rstrip("\n").split("\t")
        if len(f) >= 9:
            d[f[0]] = f
    return d

m38 = load(R4 + "/work/host_m38.tsv")
dut = {}
for p in sorted(glob.glob(R4 + "/work/dut.*.tsv")):
    dut.update(load(p))
print(f"legs rendered: dut={len(dut)}/179", file=sys.stderr)
print("| leg | pin | M38 exp (rc/len/sha16) | DUT got (rc/len/sha16) | v |")
print("|---|---|---|---|---|")
order = sorted(m38, key=lambda k: (k[0], int(k[1:])))
for k in order:
    a = m38[k]
    exp = f"rc{a[4]}/{a[5]}B/{a[6]}"
    if k in dut:
        b = dut[k]
        got = f"rc{b[4]}/{b[5]}B/{b[6]}"
        v = "IDENT" if (b[4:7] == a[4:7] and b[7] == a[7] == "0") else "DIF"
    else:
        got, v = "-", "…"
    print(f"| {k} | {a[3]} | {exp} | {got} | {v} |")
