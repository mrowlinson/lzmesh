#!/usr/bin/env python3
# score_r4.py — join host_m38/host_m35/dut TSVs, emit verdict lines + counts.
# Usage: score_r4.py [dut.tsv] — always scores m38-vs-m35 too.
import sys

R4 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ios/round4"

def load(p):
    d = {}
    try:
        for ln in open(p):
            f = ln.rstrip("\n").split("\t")
            if len(f) >= 8:
                d[f[0]] = tuple(f[1:8])  # op,sel,pin,rc,len,sha,elen
    except FileNotFoundError:
        pass
    return d

m38 = load(R4 + "/work/host_m38.tsv")
m35 = load(R4 + "/work/host_m35.tsv")
print(f"host columns: m38={len(m38)} m35={len(m35)}")
drift = [k for k in m38 if k in m35 and m38[k][3:6] != m35[k][3:6]]
print(f"M35-vs-M38 drift legs: {len(drift)}")
for k in sorted(drift):
    a, b = m38[k], m35[k]
    print(f"  {k} {a[2]} m38=rc{a[3]}/{a[4]}B/{a[5]} m35=rc{b[3]}/{b[4]}B/{b[5]}")
if len(sys.argv) > 1:
    dut = load(sys.argv[1])
    print(f"dut legs: {len(dut)}")
    both = [k for k in dut if k in m38]
    ident = [k for k in both if dut[k][3:6] == m38[k][3:6] and dut[k][6] == m38[k][6] == "0"]
    dif = [k for k in both if k not in ident]
    print(f"DUT-vs-M38: IDENT={len(ident)} DIF={len(dif)}")
    for k in sorted(dif):
        a, b = dut[k], m38[k]
        print(f"  DIF {k} {a[2]} dut=rc{a[3]}/{a[4]}B/{a[5]}/e{a[6]} m38=rc{b[3]}/{b[4]}B/{b[5]}/e{b[6]}")
    # WATCH-29: dut legs whose pin starts with r7r1/
    w = sorted(k for k in dut if m38.get(k, ("", "", ""))[2].startswith("r7r1/"))
    wacc = [k for k in w if dut[k][3] == "0"]
    print(f"WATCH-29 on DUT: legs={len(w)} ACCEPT={len(wacc)}")
