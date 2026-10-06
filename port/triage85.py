#!/usr/bin/env python3
# triage85: oracle vs port on narrow set (78 s2a + 5 s2b + 2 p2leg-exRED). fast loop.
import os, subprocess, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__))
ORACLE = os.path.join(HERE, "tests", "battery", "oracle_probe")
PORT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "port_cli")
VDIRS = ["results/s2a-full/vectors", "results/s2b-full/vectors",
         "results/s2c-p2-full17/vectors"]
def run(cli, sel, data, env=None):
    e = dict(os.environ); e.pop("LZMESH_T4_LAG", None)
    if env: e.update(env)
    p = subprocess.run([cli, "enc", sel], input=data, capture_output=True, env=e, timeout=120)
    return p.returncode, p.stdout, p.stderr[:200]
extra = {}
for a in sys.argv[2:]:
    if a.startswith("LAG="): extra["LZMESH_T4_LAG"] = a.split("=", 1)[1]
    elif a.startswith("ARM="): extra["LZMESH_S2A_ARM"] = a.split("=", 1)[1]
    elif a.startswith("O4="): extra["LZMESH_O4_REPM"] = a.split("=", 1)[1]
n = ndiff = 0
for vd in VDIRS:
    for v in sorted(glob.glob(os.path.join(HERE, vd, "*.bin"))):
        sel = v.rsplit("-0x", 1)[1].split(".")[0]
        data = open(v, "rb").read()
        r1, o1, _ = run(ORACLE, sel, data)
        r2, o2, e2 = run(PORT, sel, data, extra)
        n += 1
        if not (r1 == 0 and r2 == 0 and o1 == o2):
            ndiff += 1
            print(f"DIFF {os.path.basename(v)} olen={len(o1)} plen={len(o2)} rc={r1}/{r2}")
print(f"narrow85: {n} vecs, {ndiff} diff")
sys.exit(1 if ndiff else 0)
