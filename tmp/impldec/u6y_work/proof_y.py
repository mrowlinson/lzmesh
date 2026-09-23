#!/usr/bin/env python3
"""u6y proof battery: R10-47 (ret==rawlen via added_r10.log) + REV-8 (refuse)
+ o79 (record + compare F10b) + mut-spot (agree-accept) on a given binary.
Usage: proof_y.py <redrive_bin> <cap>
Vectors/lists = lane u6x_redrive + fuzzdec-round artifacts (redrive-authorized
own-rig outputs; no port-source, no oracle/main contact).
"""
import re, subprocess, sys
BIN, CAP = sys.argv[1], sys.argv[2]
U6X = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/impldec/u6y_work/../u6x_redrive"
R10L = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round10/added_r10.log"
OUT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/impldec/u6y_work/out"

def run(files, ob):
    p = subprocess.run([BIN, CAP, ob] + files, capture_output=True, text=True, timeout=600)
    d = {}
    for line in p.stdout.splitlines():
        t = line.split()
        if len(t) == 2 and t[0].lstrip("-").isdigit():
            d[t[1]] = int(t[0])
    return d

import glob
# 1. valids
raw = {}
with open(R10L) as f:
    for line in f:
        m = re.match(r"\s+\('(\d+)', '([^']+)', '(0x[0-9a-f]+)', 'valid'\) raw=(\d+) stream=(\d+)", line)
        if m:
            raw[(m.group(1), m.group(2), m.group(3))] = int(m.group(4))
print(f"log valid rows: {len(raw)}")
vfiles = sorted(glob.glob(U6X + "/valid/*.bin"))
v = run(vfiles, OUT + "/pfx")
ok = bad = 0
for path, ret in sorted(v.items()):
    base = path.split("/")[-1]
    m = re.match(r"(\d\d)-(.+)-(0x[0-9a-f]+)-valid\.bin", base)
    key = (m.group(1), m.group(2), m.group(3))
    exp = raw.get(key)
    if exp is None:
        print(f"  NO-LOG-ROW {base}"); bad += 1
    elif ret != exp:
        print(f"  MISMATCH {base} ret={ret} raw={exp}"); bad += 1
    else:
        ok += 1
print(f"VALIDS ret==rawlen: {ok}/47 bad={bad} n={len(v)}")

# 2. REV-8 (file list from lane a8rev8.txt, col 2)
r8 = [l.split()[1] for l in open(U6X + "/a8rev8.txt") if l.split()]
r = run(r8, OUT + "/pfx8")
ref = sum(1 for x in r.values() if x == 0)
print(f"REV-8 refused: {ref}/{len(r)}")
for k, x in sorted(r.items()):
    if x != 0:
        print(f"  REOPENED {k} ret={x}")

# 3. o79 (file list from lane a8o79_a8.txt col 2; expected vals col 1)
o79 = {}
for l in open(U6X + "/a8o79_a8.txt"):
    t = l.split()
    if len(t) == 2:
        o79[t[1]] = int(t[0])
o = run(sorted(o79), OUT + "/pfxo")
ident = all(o.get(k) == v2 for k, v2 in o79.items()) and len(o) == len(o79)
print(f"O79 rows={len(o)} identical-to-F10b={ident} vals={sorted(o.values())}")

# 4. mut-spot (43 files from mutspot_files.txt; all oracle=ok => agree=accept)
mf = open(U6X + "/mutspot_files.txt").read().split()
mf = [x for x in mf if x.endswith(".bin")]
ma = run(mf, OUT + "/pfxm")
acc = sum(1 for x in ma.values() if x > 0)
print(f"MUT-SPOT n={len(ma)} accept={acc}")
for k, x in sorted(ma.items()):
    if x == 0:
        print(f"  STILLREF {k.split('/')[-1]}")
print("PROOF-DONE")
