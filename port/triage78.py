#!/usr/bin/env python3
# triage78: oracle vs port on the 78 saved S2a-FULL vectors. fast loop.
import os, subprocess, sys, glob
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
PORT = sys.argv[1] if len(sys.argv) > 1 else "./port_cli"
VDIR = "results/s2a-full/vectors"
def run(cli, sel, data, env=None):
    e = dict(os.environ); e.pop("LZMESH_T4_LAG", None)
    if env: e.update(env)
    p = subprocess.run([cli, "enc", sel], input=data, capture_output=True, env=e, timeout=60)
    return p.returncode, p.stdout, p.stderr[:200]
vecs = sorted(glob.glob(os.path.join(VDIR, "*-0xe09.bin")))
ndiff = 0
for v in vecs:
    data = open(v, "rb").read()
    extra = {}
    for a in sys.argv[2:]:
        if a.startswith("LAG="):
            extra["LZMESH_T4_LAG"] = a.split("=")[1]
        elif a.startswith("ARM="):
            extra["LZMESH_S2A_ARM"] = a.split("=")[1]
    r1, o1, _ = run(ORACLE, "e09", data)
    r2, o2, e2 = run(PORT, "e09", data, extra)
    ok = (r1 == 0 and r2 == 0 and o1 == o2)
    if not ok:
        ndiff += 1
        print(f"DIFF {os.path.basename(v)} olen={len(o1)} plen={len(o2)} rc={r1}/{r2}")
print(f"triage: {len(vecs)} vecs, {ndiff} diff")
