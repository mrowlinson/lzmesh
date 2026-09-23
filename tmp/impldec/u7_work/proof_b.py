#!/usr/bin/env python3
"""u7 Task4 PROOF-B: CC-vectors (u6y vec-cc 128) pre/post verdict-freeze +
byte-exact accepts; ACC51-352 fixed-accept; R7R1-29 byte-exact vs oracle CLI."""
import os, subprocess

CR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/"
W = CR + "tmp/impldec/u7_work/"
CC = CR + "tmp/impldec/u6y_work/vec-cc/"
R7 = CR + "tmp/fullbattery/round7/"
ORA = CR + "tmp/fullbattery/oracle_probe"
os.makedirs(W + "outcc", exist_ok=True)

def run12(binpath, cap, files, outbase):
    for x in os.listdir(W + "outcc"):
        if x.startswith(outbase + ".") and x.endswith(".bin"):
            os.remove(W + "outcc/" + x)
    p = subprocess.run([binpath, str(cap), W + "outcc/" + outbase] + files,
                       capture_output=True, text=True, timeout=300)
    rets = {}
    for line in p.stdout.splitlines():
        t = line.split()
        if len(t) == 2 and t[0].lstrip("-").isdigit():
            rets[t[1]] = int(t[0])
    outs = {}
    for j, f in enumerate(files):
        op = W + "outcc/%s.%d.bin" % (outbase, j)
        if os.path.exists(op):
            outs[f] = open(op, "rb").read()
    return rets, outs

# 1) CC-64 pre/post @70000
cc = [CC + "c%03d.bin" % i for i in range(64)]
rp, op = run12(W + "redrive_r12_prefix", 70000, cc, "ccpre")
rf, of = run12(W + "redrive_live_fixed", 70000, cc, "ccfix")
same = sum(rp[f] == rf[f] for f in cc)
exact = 0
acc = 0
for f in cc:
    raw = open(f[:-4] + ".raw", "rb").read()
    if rf[f] > 0:
        acc += 1
        exact += (of[f] == raw and rf[f] == len(raw))
print(f"CC-64 pre/post-identical {same}/64 fixed-accepts {acc} byte-exact {exact}/{acc}")
for f in cc:
    if rp[f] != rf[f]:
        print(f"  *** CC DIFF {os.path.basename(f)} pre={rp[f]} post={rf[f]}")

# 2) ACC51-352 fixed @ds+1024
def run1(exe, path, cap):
    p = subprocess.run([exe, str(cap), path], stdout=subprocess.PIPE, timeout=60)
    return int(p.stdout.decode().split()[0])
files = sorted(os.listdir(W + "acc51"))
aok = 0
for fn in files:
    blob = open(W + "acc51/" + fn, "rb").read()
    ds = blob[1] | (blob[2] << 8) | (blob[3] << 16) | (blob[4] << 24)
    aok += (run1(W + "redrive_fixed", W + "acc51/" + fn, ds + 1024) == ds)
print(f"ACC51-352 fixed-accept {aok}/{len(files)}")

# 3) R7R1-29 byte-exact vs oracle CLI
rows = []
for ln in open(R7 + "dec_triage.log"):
    p = ln.split()
    if len(p) >= 7 and p[1] == "0xe00" and p[2].startswith("n="):
        rows.append((p[0], int(p[2][2:])))
rex = 0
for iid, n in rows:
    blob = open(W + f"r7r1/{iid}.bin", "rb").read()
    env = dict(os.environ, DECODE_SIZE=str(n + 1024))
    po = subprocess.run([ORA, "dec", "e00"], input=blob, stdout=subprocess.PIPE,
                        timeout=120, env=env)
    oo = po.stdout
    r, o = run12(W + "redrive_live_fixed", n + 1024, [W + f"r7r1/{iid}.bin"], "r7x")
    lo = o.get(W + f"r7r1/{iid}.bin")
    ok = (po.returncode == 0 and r[W + f"r7r1/{iid}.bin"] == n and lo == oo)
    rex += ok
    if not ok:
        print(f"  *** R7R1 {iid} mismatch")
print(f"R7R1-29 fixed byte-exact-vs-oracle {rex}/29")
