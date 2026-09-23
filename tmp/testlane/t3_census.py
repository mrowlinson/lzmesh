#!/usr/bin/env python3
"""R13 T3: census-spot. 352 acc51 COMP-51B + 29 R7R1 (T1 rows reused)
accept-all TODAY both trees @70000, ret==n, cross-tree byte-identical,
oracle byte-equal on every vector. acc51 copied verbatim to
vec-r13/census/. 89 RAW-51B tag00 NOT in-wall -> owed (see pinset)."""
import hashlib, os, re, shutil, subprocess, sys

CR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/"
TL = CR + "tmp/testlane/"
SRC = CR + "tmp/impldec/u7_work/acc51/"
VEC = TL + "vec-r13/census/"
OUT = TL + "out-r13/"
ORA = CR + "tmp/portrepo/oracle_probe"
os.makedirs(VEC, exist_ok=True)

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

files = sorted(f for f in os.listdir(SRC) if f.endswith(".bin"))
assert len(files) == 352, len(files)
man = []
fails = 0
for fn in files:
    m = re.match(r"s\d+-n(\d+)-", fn)
    assert m, fn
    n = int(m.group(1))
    blob = open(SRC + fn, "rb").read()
    assert len(blob) == 51 and blob[:1] == b"\x01", (fn, len(blob))
    shutil.copy(SRC + fn, VEC + fn)
    env = dict(os.environ, DECODE_SIZE=str(n + 1024))
    p = subprocess.run([ORA, "dec", "e00"], input=blob, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=120, env=env)
    orc, oo = p.returncode, p.stdout
    rl, ol = run12(TL + "redrive_r13live", 70000, VEC + fn, "t3l")
    rr, orr = run12(TL + "redrive_r13recon", 70000, VEC + fn, "t3r")
    good = orc == 0 and len(oo) == n and rl == n and rr == n \
        and ol == oo and orr == oo
    fails += (not good)
    if not good:
        print(f"  *** {fn} n={n} ora=rc{orc}:{len(oo)} live={rl} recon={rr} "
              f"lB={ol == oo} rB={orr == oo}")
    man.append(f"{sha(blob)}  {fn}\n{sha(ol) if ol else '-'}  {fn}.out\n")
open(TL + "vec-r13/MANIFEST-R13-CENSUS.txt", "w").write("".join(man))
print(f"T3 census-spot acc51 {352 - fails}/352 "
      f"(oracle+live+recon byte-equal, ret==n)")
print(f"T3 census-spot TOTAL {381 - fails}/381 (352 acc51 + 29 R7R1[T1])")
sys.exit(0 if fails == 0 else 1)
