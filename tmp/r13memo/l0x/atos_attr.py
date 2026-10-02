#!/usr/bin/env python3
# atos_attr.py — resolve sample leaf addrs to inline frames via atos.
import re, subprocess, sys
from collections import defaultdict
BIN = "/Volumes/NVME/r13pmu/enc_loop13tip-g"
smp = open(sys.argv[1]).read()
m = re.search(r"(0x[0-9a-f]+) -.*enc_loop13tip-g", smp)
load = m.group(1)
print("load", load)
jobs = []  # (count, [addrs])
for m in re.finditer(r"^\s*\+\s*!\s*(\d+)\s+\S+\s+\(in enc_loop13tip-g\)[^\[]*\[([0-9a-fx, ]+)\]", smp, re.M):
    n = int(m.group(1))
    addrs = [a.strip() for a in m.group(2).split(",") if a.strip().startswith("0x")]
    if addrs:
        jobs.append((n, addrs))
flat = [a for _, aa in jobs for a in aa]
print("addrs", len(flat))
r = subprocess.run(["atos", "-o", BIN, "-l", load] + flat, capture_output=True, text=True)
lines = r.stdout.splitlines()
assert len(lines) == len(flat), (len(lines), len(flat))
self_c = defaultdict(float)
line_c = defaultdict(float)
i = 0
for n, aa in jobs:
    w = n / len(aa)
    for _ in aa:
        ln = lines[i]
        i += 1
        # atos prints innermost-first: "sym (in bin) (file:line)" possibly multiple lines per addr? no: one line per addr unless -i. take first frame
        m2 = re.match(r"(\S+) \(in .*?\)(?: \((.*):(\d+)\))?", ln)
        if m2:
            self_c[m2.group(1)] += w
            if m2.group(2):
                line_c[(m2.group(1), m2.group(2).split("/")[-1], m2.group(3))] += w
        else:
            self_c["UNRESOLVED:" + ln[:40]] += w
tot = sum(self_c.values())
print(f"resolved_total={tot:.0f}")
for s, n in sorted(self_c.items(), key=lambda x: -x[1])[:30]:
    print(f"  {n:7.0f} {100*n/tot:5.1f}% {s}")
print("== top lines:")
for (s, f, ln), n in sorted(line_c.items(), key=lambda x: -x[1])[:30]:
    print(f"  {n:7.0f} {100*n/tot:5.1f}% {s}:{ln}")
