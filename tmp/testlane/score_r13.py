#!/usr/bin/env python3
"""R13 T4 scorer: verify EVERY pin TODAY, lane-only (vs minted .raw +
manifests). Exit 0 = all green. Log: out-r13/score_full.txt."""
import hashlib, os, re, subprocess, sys

CR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/"
TL = CR + "tmp/testlane/"
VEC = TL + "vec-r13/"
OUT = TL + "out-r13/"
LIVE = TL + "redrive_r13live"
RECON = TL + "redrive_r13recon"
ok = fail = 0
log = []

def sha(b): return hashlib.sha256(b).hexdigest()

def check(name, cond, detail=""):
    global ok, fail
    ok += bool(cond)
    fail += (not cond)
    log.append(f"{'OK ' if cond else 'FAIL'} {name} {detail}")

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

def drive(fn):
    rl, ol = run12(LIVE, 70000, fn, "scL")
    rr, orr = run12(RECON, 70000, fn, "scR")
    return rl, ol, rr, orr

# Freeze re-check
lp = open(CR + "tmp/portrepo/src/lzmesh_dec.c", "rb").read()
ln = open(CR + "tmp/impldec/lzmesh_dec.c", "rb").read()
check("freeze-port-549d27ab",
      sha(lp) == "549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3")
check("freeze-lane-ae4a7e46",
      sha(ln) == "ae4a7e46fcae55d8edd9ac931cb8e33c64f4b7cd495a963df9d8424a04bae36f")
# Manifest re-check
for mf, base in [("MANIFEST-R13.txt", VEC), ("MANIFEST-R13-CENSUS.txt", VEC + "census/")]:
    n = 0
    for line in open(VEC + mf):
        h, fn = line.split()
        if fn.endswith(".out"):
            n += len(h) == 64  # out-sha recorded; value verified in B3 loop
        else:
            n += os.path.exists(base + fn) and sha(open(base + fn, "rb").read()) == h
    total = sum(1 for _ in open(VEC + mf))
    check(f"manifest-{mf}", n == total, f"{n}/{total}")

# Block 1: 29 accept-exact vs minted .raw
t1 = [l.rstrip("\n").split("\t") for l in open(OUT + "t1_rows.tsv")]
for i, fn, n, bh, rh, *_ in t1:
    n = int(n)
    blob, raw = open(VEC + fn, "rb").read(), open(VEC + fn[:-4] + ".raw", "rb").read()
    rl, ol, rr, orr = drive(VEC + fn)
    check(f"B1-A{int(i):02d}-{fn}",
          sha(blob) == bh and sha(raw) == rh and rl == n and rr == n
          and ol == raw and orr == raw, f"ret={rl}/{rr}")
# Block 2: standing + fails + pairs + forges
for vf in sorted(f for f in os.listdir(VEC) if f.startswith("v0")):
    rl, ol, rr, orr = drive(VEC + vf)
    check(f"B2-stand-{vf[:3]}", rl == 0 and rr == 0 and ol is None and orr is None)
v02 = open(VEC + "v02-s02-n65-sparse-0xe00-m31.bin", "rb").read()
check("B2-F00-b19-00", v02[19] == 0 and v02[15:18] == bytes([2, 0, 0x80]))
exp_pairs = {
    "NM1": ("s12-n000100-zeros.bin", "v01-s01-n100-sparse-0xe00-m13.bin",
            [(19, 6, 2), (23, 0, 4), (26, 0x40, 0), (28, 0, 2)]),
    "NM2": ("s22-n000058-zeros.bin", "v01-s01-n100-sparse-0xe00-m13.bin",
            [(1, 0x3a, 0x64), (10, 0x36, 0x60), (19, 6, 2), (23, 0, 4),
             (28, 0, 2), (33, 0x80, 0), (46, 0x3a, 0x64)]),
    "NM3": ("s36-n000100-zeros.bin", "v03-s04-n63-sparse-0xe00-m31.bin",
            [(1, 0x64, 0x3f), (10, 0x60, 0x3b), (19, 6, 2), (25, 0, 8),
             (28, 0, 2), (34, 1, 0), (46, 0x64, 0x3f)]),
}
for nm, (a, b, exp) in exp_pairs.items():
    x, y = open(VEC + a, "rb").read(), open(VEC + b, "rb").read()
    d = [(j, x[j], y[j]) for j in range(len(x)) if x[j] != y[j]]
    check(f"B2-{nm}", d == exp and len(x) == len(y), f"ndiff={len(d)}")
f1 = open(VEC + "d01-v01-b19-06.forge.bin", "rb").read()
r1 = open(VEC + "d01-v01-b19-06.forge.raw", "rb").read()
rl, ol, rr, orr = drive(VEC + "d01-v01-b19-06.forge.bin")
check("B2-D01", sha(f1) == "0843dc422a4d4224811de6ac897a74bc7655cba9f302f06b006b92e2622fc267"
      and rl == 100 and rr == 100 and ol == r1 and orr == r1)
rl, ol, rr, orr = drive(VEC + "d02-s12n100-b19-02.forge.bin")
f2 = open(VEC + "d02-s12n100-b19-02.forge.bin", "rb").read()
check("B2-D02", sha(f2) == "d52beea8818195e28260c72f12957e20fd4a699aaa872628291f7777495ffe34"
      and rl == 0 and rr == 0 and ol is None and orr is None)
# Block 3: 352 census cross-tree + out-sha vs manifest
cman = {}
for line in open(VEC + "MANIFEST-R13-CENSUS.txt"):
    h, fn = line.split()
    cman[fn] = h
cfiles = sorted(f for f in os.listdir(VEC + "census/") if f.endswith(".bin"))
cn = 0
for fn in cfiles:
    n = int(re.match(r"s\d+-n(\d+)-", fn).group(1))
    blob = open(VEC + "census/" + fn, "rb").read()
    rl, ol, rr, orr = drive(VEC + "census/" + fn)
    good = (sha(blob) == cman[fn] and rl == n and rr == n and ol == orr
            and ol is not None and sha(ol) == cman[fn + ".out"])
    cn += good
    if not good:
        log.append(f"FAIL B3-census-{fn} ret={rl}/{rr}")
        fail += 1
        ok -= 0
check("B3-census-352", cn == 352, f"{cn}/352")
open(OUT + "score_full.txt", "w").write("\n".join(log) + "\n")
print(f"score_r13: {ok} OK, {fail} FAIL")
sys.exit(0 if fail == 0 else 1)
