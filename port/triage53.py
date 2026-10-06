#!/usr/bin/env python3
# triage53: oracle vs s2bf vs s2c1 on saved S2c1-FULL vectors. fast loop.
import os, subprocess, sys, glob
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
HERE = os.path.dirname(os.path.abspath(__file__))
S2BF = os.path.join(HERE, "port_cli_s2bf")
S2C1 = os.path.join(HERE, "port_cli_s2c1")
VDIR = os.path.join(HERE, "results/s2c1-full/vectors")
def run(cli, sel, data, env=None):
    e = dict(os.environ)
    if env: e.update(env)
    p = subprocess.run([cli, "enc", sel], input=data, capture_output=True, env=e, timeout=120)
    return p.returncode, p.stdout
vecs = sorted(glob.glob(os.path.join(VDIR, "*.bin")))
only = sys.argv[1:]  # optional basename filters
ndiff = nbase = 0
for v in vecs:
    bn = os.path.basename(v)
    if only and not any(o in bn for o in only):
        continue
    sel = bn.rsplit("-0x", 1)[1].split(".")[0]
    data = open(v, "rb").read()
    r1, o1 = run(ORACLE, sel, data)
    r2, o2 = run(S2BF, sel, data)
    r3, o3 = run(S2C1, sel, data)
    b_ok = (r1 == 0 and r2 == 0 and o1 == o2)
    c_ok = (r1 == 0 and r3 == 0 and o1 == o3)
    if not b_ok:
        nbase += 1
    if not c_ok:
        ndiff += 1
        print(f"DIFF {bn} size={len(data)} olen={len(o1)} bflen={len(o2)} c1len={len(o3)} rc={r1}/{r2}/{r3} s2bf_ok={b_ok}")
print(f"triage: {len(vecs)} vecs, s2c1_diff={ndiff} s2bf_diff={nbase}")
