#!/usr/bin/env python3
"""R13 T2: H4 discriminant pins. REV-8 standing (v01-v08 refuse both
trees) + corpus near-miss pair TRUE diffs + single-byte b8 forge flips
both directions (f1 accept-identical, f2 refuse). Oracle verdict legs
on forges via in-wall oracle_probe (recorded, non-gating)."""
import hashlib, os, shutil, subprocess, sys

CR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/"
TL = CR + "tmp/testlane/"
V12 = TL + "vec-r12/"
VEC = TL + "vec-r13/"
OUT = TL + "out-r13/"
ORA = CR + "tmp/portrepo/oracle_probe"

def sha(b): return hashlib.sha256(b).hexdigest()

def run12(binpath, cap, path, outbase):
    for x in os.listdir(OUT):
        if x.startswith(outbase + ".") and x.endswith(".bin"):
            os.remove(OUT + x)
    p = subprocess.run([binpath, str(cap), OUT + outbase, path],
                       capture_output=True, text=True, timeout=120)
    ret = int(p.stdout.split()[0])
    op = OUT + "%s.0.bin" % outbase
    out = open(op, "rb").read() if os.path.exists(op) else None
    return ret, out

def oracle_verdict(data, n):
    env = dict(os.environ, DECODE_SIZE=str(n + 1024))
    p = subprocess.run([ORA, "dec", "e00"], input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=120, env=env)
    return p.returncode, p.stdout

fails = 0
log = []
# (a) REV-8 -> vec-r13 verbatim + standing redrive
vfiles = sorted(f for f in os.listdir(V12) if f.startswith("v0"))
assert len(vfiles) == 8, vfiles
for vf in vfiles:
    b = open(V12 + vf, "rb").read()
    shutil.copy(V12 + vf, VEC + vf)
    rl, ol = run12(TL + "redrive_r13live", 70000, VEC + vf, "t2l")
    rr, orr = run12(TL + "redrive_r13recon", 70000, VEC + vf, "t2r")
    good = rl == 0 and rr == 0 and ol is None and orr is None
    fails += (not good)
    log.append(f"STAND {vf} len={len(b)} b19={b[19:20].hex()} live={rl} "
               f"recon={rr} {'OK' if good else 'FAIL'}")
# (b) corpus near-miss TRUE diffs
pairs = [("s12-n000100-zeros.bin", "v01-s01-n100-sparse-0xe00-m13.bin"),
         ("s22-n000058-zeros.bin", "v01-s01-n100-sparse-0xe00-m13.bin"),
         ("s36-n000100-zeros.bin", "v03-s04-n63-sparse-0xe00-m31.bin")]
for i, (a, b) in enumerate(pairs, 1):
    x = open(VEC + a, "rb").read()
    y = open(VEC + b, "rb").read()
    d = [(j, x[j], y[j]) for j in range(min(len(x), len(y))) if x[j] != y[j]]
    d += [("len", len(x), len(y))] if len(x) != len(y) else []
    log.append(f"PAIR NM{i} {a} vs {b}: ndiff={len(d)} " +
               ",".join(f"{j}:{p:02x}>{q:02x}" if isinstance(j, int)
                         else f"len:{p}/{q}" for j, p, q in d))
# (c) forges
v01 = open(VEC + "v01-s01-n100-sparse-0xe00-m13.bin", "rb").read()
s12 = open(VEC + "s12-n000100-zeros.bin", "rb").read()
f1 = v01[:19] + b"\x06" + v01[20:]
f2 = s12[:19] + b"\x02" + s12[20:]
open(VEC + "d01-v01-b19-06.forge.bin", "wb").write(f1)
open(VEC + "d02-s12n100-b19-02.forge.bin", "wb").write(f2)
rl1, ol1 = run12(TL + "redrive_r13live", 70000, VEC + "d01-v01-b19-06.forge.bin", "t2f1l")
rr1, or1 = run12(TL + "redrive_r13recon", 70000, VEC + "d01-v01-b19-06.forge.bin", "t2f1r")
rl2, ol2 = run12(TL + "redrive_r13live", 70000, VEC + "d02-s12n100-b19-02.forge.bin", "t2f2l")
rr2, or2 = run12(TL + "redrive_r13recon", 70000, VEC + "d02-s12n100-b19-02.forge.bin", "t2f2r")
g1 = rl1 == 100 and rr1 == 100 and ol1 == or1 and ol1 is not None
g2 = rl2 == 0 and rr2 == 0 and ol2 is None and or2 is None
fails += (not g1) + (not g2)
if g1:
    open(VEC + "d01-v01-b19-06.forge.raw", "wb").write(ol1)
oc1, oo1 = oracle_verdict(f1, 100)
oc2, oo2 = oracle_verdict(f2, 100)
log.append(f"FORGE d01 v01-b19-06 sha={sha(f1)[:16]} live={rl1} recon={rr1} "
           f"out-sha={sha(ol1)[:16] if ol1 else '-'} oracle=rc{oc1}:{len(oo1)} "
           f"{'OK' if g1 else 'FAIL'}")
log.append(f"FORGE d02 s12n100-b19-02 sha={sha(f2)[:16]} live={rl2} "
           f"recon={rr2} oracle=rc{oc2}:{len(oo2)} {'OK' if g2 else 'FAIL'}")
# (d) v02 FAIL-leg byte check
v02 = open(VEC + "v02-s02-n65-sparse-0xe00-m31.bin", "rb").read()
log.append(f"FAILLE G v02 len={len(v02)} b19={v02[19:20].hex()} sig={v02[15:18].hex()}")
print("\n".join(log))
print(f"T2 discriminant fails={fails}")
open(OUT + "t2_log.txt", "w").write("\n".join(log) + "\n")
sys.exit(0 if fails == 0 else 1)
