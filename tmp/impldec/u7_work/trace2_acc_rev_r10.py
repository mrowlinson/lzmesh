#!/usr/bin/env python3
"""u7 Task2 TRACE step2: lane-redrive accepted-51B pool (sim check) + parse
REV-8 (u6y_work/vec-rev8, allowed) + R10-47 (u6x_redrive/valid, allowed)."""
import subprocess, os, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/impldec/u7_work")
from trace_r7r1 import parse_blob  # noqa

CR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/"
W = CR + "tmp/impldec/u7_work/"

def run(exe, path, cap):
    p = subprocess.run([exe, str(cap), path], stdout=subprocess.PIPE, timeout=60)
    return int(p.stdout.decode().split()[0])

# 1) accepted pool on lane: expect ALL accept (sim said SKIP/OK only)
files = sorted(os.listdir(W + "acc51"))
acc_ok = 0
for fn in files:
    blob = open(W + "acc51/" + fn, "rb").read()
    d = parse_blob(blob)
    ds = d.get("ds", 0)
    r = run(W + "redrive_lane", W + "acc51/" + fn, ds + 1024)
    ok = (r == ds)
    acc_ok += ok
    if not ok:
        print(f"  *** {fn} ds={ds} lane={r} Q1={d.get('q1')} B1={d.get('b1')} L0={d.get('L0')}")
print(f"ACC51 lane-accept {acc_ok}/{len(files)}")

# 2) REV-8 parse + lane verdict (expect all refuse)
print("=== REV-8 ===")
for fn in sorted(os.listdir(CR + "tmp/impldec/u6y_work/vec-rev8")):
    blob = open(CR + "tmp/impldec/u6y_work/vec-rev8/" + fn, "rb").read()
    d = parse_blob(blob)
    ds = d.get("ds", 0)
    r = run(W + "redrive_lane", CR + "tmp/impldec/u6y_work/vec-rev8/" + fn, ds + 1024)
    print(f"{fn} stream={len(blob)} ds={ds} bo={d.get('bo')} fo={d.get('fo')} "
          f"modes={d.get('modes'):#06x} cnt={d.get('cnt')} huf={d.get('huf')} "
          f"shape={d.get('shape')} N={d.get('N')} tags={d.get('tags')} "
          f"L0={d.get('L0')} Q1={d.get('q1')} B1={d.get('b1')} lane={r}")

# 3) R10-47 parse + lane verdict (expect all accept exact)
print("=== R10-47 ===")
nok = 0
for fn in sorted(os.listdir(CR + "tmp/impldec/u6x_redrive/valid")):
    blob = open(CR + "tmp/impldec/u6x_redrive/valid/" + fn, "rb").read()
    d = parse_blob(blob)
    ds = d.get("ds", 0)
    r = run(W + "redrive_lane", CR + "tmp/impldec/u6x_redrive/valid/" + fn,
            (ds + 1024) if isinstance(ds, int) else 70000)
    ok = (r == ds)
    nok += ok
    if not ok or True:
        print(f"{fn} stream={len(blob)} ds={ds} bo={d.get('bo')} fo={d.get('fo')} "
              f"modes={d.get('modes')} cnt={d.get('cnt')} huf={d.get('huf')} "
              f"shape={d.get('shape')} N={d.get('N')} L0={d.get('L0')} "
              f"Q1={d.get('q1')} B1={d.get('b1')} lane={r} {'OK' if ok else '***'}")
print(f"R10-47 lane-accept {nok}/47")
