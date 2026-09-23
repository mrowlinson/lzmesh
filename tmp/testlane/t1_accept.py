#!/usr/bin/env python3
"""R13 T1: R7R1-29 ACCEPT pins. Oracle .raw minted TODAY via in-wall
oracle_probe; redrive TODAY on r13live (M38 port 549d27ab) + r13recon
(lane ae4a7e46) @70000 + port_cli 4th leg. Writes vec-r13/*.bin+*.raw."""
import hashlib, os, re, subprocess, sys

CR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/"
TL = CR + "tmp/testlane/"
SRC = CR + "tmp/impldec/u7_work/r7r1/"
VEC = TL + "vec-r13/"
OUT = TL + "out-r13/"
ORA = CR + "tmp/portrepo/oracle_probe"
PCLI = CR + "tmp/portrepo/port_cli"
os.makedirs(VEC, exist_ok=True)
os.makedirs(OUT, exist_ok=True)

def sha(b): return hashlib.sha256(b).hexdigest()

def run_cli(cli, sel, data, dec_size):
    env = dict(os.environ, DECODE_SIZE=str(dec_size))
    p = subprocess.run([cli, "dec", sel], input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=120, env=env)
    return p.returncode, p.stdout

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
assert len(files) == 29, len(files)
rows = []
fails = 0
for i, fn in enumerate(files):
    m = re.match(r"s\d+-n(\d+)-", fn)
    assert m, fn
    n = int(m.group(1))
    blob = open(SRC + fn, "rb").read()
    assert len(blob) == 51 and blob[:1] == b"\x01", (fn, len(blob))
    open(VEC + fn, "wb").write(blob)
    orc, oo = run_cli(ORA, "e00", blob, n + 1024)
    ok = orc == 0 and len(oo) == n
    open(VEC + fn[:-4] + ".raw", "wb").write(oo if ok else b"")
    rl, ol = run12(TL + "redrive_r13live", 70000, VEC + fn, "t1l")
    rr, orr = run12(TL + "redrive_r13recon", 70000, VEC + fn, "t1r")
    prc, po = run_cli(PCLI, "e00", blob, n + 1024)
    good = ok and rl == n and ol == oo and rr == n and orr == oo \
        and prc == 0 and po == oo
    fails += (not good)
    rows.append((i + 1, fn, n, sha(blob), sha(oo) if ok else "ORACLE-FAIL",
                 orc, rl, rr, prc, good))
    if not good:
        print(f"  *** {fn} n={n} ora=rc{orc}:{len(oo)} live={rl} "
              f"recon={rr} cli=rc{prc}:{len(po)}")
print(f"T1 R7R1-29 accept {29 - fails}/29 (oracle+live+recon+cli byte-equal)")
with open(OUT + "t1_rows.tsv", "w") as f:
    for r in rows:
        f.write("\t".join(map(str, r)) + "\n")
sys.exit(0 if fails == 0 else 1)
