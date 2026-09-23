#!/usr/bin/env python3
"""R23 BLOCK1: R7R1-29 port==oracle ACC byte-exact on M38 (4-way + M36-flip check).
Vectors: tmp/impldec/u7_work/r7r1/*.bin (29, n from filename).
Oracle: tmp/portrepo/oracle_probe (in-wall libcompression). Port: r23_live + r23_recon + port_cli.
Baseline: tmp/testlane/redrive_live (frozen M36) must REFUSE all 29 (flip proof)."""
import hashlib, os, re, subprocess, sys

CR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/"
W = CR + "tmp/compverify/round23/r23work/"
R7R1 = CR + "tmp/impldec/u7_work/r7r1/"
ORA = CR + "tmp/portrepo/oracle_probe"
PCLI = CR + "tmp/portrepo/port_cli"
M36 = CR + "tmp/testlane/redrive_live"
OUT = W + "out/"
os.makedirs(OUT, exist_ok=True)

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

files = sorted(f for f in os.listdir(R7R1) if f.endswith(".bin"))
assert len(files) == 29, len(files)
ok = flip = 0
for fn in files:
    m = re.match(r"s\d+-n(\d+)-", fn)
    assert m, fn
    n = int(m.group(1))
    blob = open(R7R1 + fn, "rb").read()
    vsha = hashlib.sha256(blob).hexdigest()[:16]
    assert len(blob) == 51 and blob[:1] == b"\x01", (fn, len(blob))
    orc, oo = run_cli(ORA, "e00", blob, n + 1024)
    rlive, olive = run12(W + "r23_live", n + 1024, R7R1 + fn, "b1l")
    rrecon, orecon = run12(W + "r23_recon", n + 1024, R7R1 + fn, "b1r")
    prc, po = run_cli(PCLI, "e00", blob, n + 1024)
    rm36, _ = run12(M36, 70000, R7R1 + fn, "b1m")
    good = (orc == 0 and len(oo) == n and rlive == n and olive == oo
            and rrecon == n and orecon == oo and prc == 0 and po == oo)
    ok += good
    flip += (rm36 == 0)
    osha = hashlib.sha256(oo).hexdigest()[:16] if orc == 0 else "-"
    print(f"{'OK  ' if good else 'FAIL'} {fn} n={n} vsha={vsha} osha={osha} "
          f"ora=rc{orc}:{len(oo)} live={rlive} recon={rrecon} cli=rc{prc}:{len(po)} m36={rm36}")
print(f"BLOCK1 R7R1-29: {ok}/29 4-way byte-exact (oracle+live+recon+cli), M36-refused(flip) {flip}/29")
sys.exit(0 if ok == 29 and flip == 29 else 1)
