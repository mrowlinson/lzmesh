#!/usr/bin/env python3
"""M38 FLUSH3: R7R1-29 port-side byte-exact vs oracle CLI.
Vectors: tmp/impldec/u7_work/r7r1/*.bin (in-wall, n parsed from filename).
Oracle: tmp/portrepo/oracle_probe (in-wall, libcompression plumbing).
Port: m38_live + m38_recon (M38 source) + port_cli cross-check.
Zero contact with fullbattery/oraclecache/evidence/u6x/u6y-vec dirs."""
import os, re, subprocess, sys

CR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/"
W = CR + "tmp/merge/m38work/"
R7R1 = CR + "tmp/impldec/u7_work/r7r1/"
ORA = CR + "tmp/portrepo/oracle_probe"
PCLI = CR + "tmp/portrepo/port_cli"
OUT = W + "r7r1out/"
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
ok = 0
for fn in files:
    m = re.match(r"s\d+-n(\d+)-", fn)
    assert m, fn
    n = int(m.group(1))
    blob = open(R7R1 + fn, "rb").read()
    assert len(blob) == 51 and blob[:1] == b"\x01", (fn, len(blob))
    orc, oo = run_cli(ORA, "e00", blob, n + 1024)
    rlive, olive = run12(W + "m38_live", n + 1024, R7R1 + fn, "rl")
    rrecon, orecon = run12(W + "m38_recon", n + 1024, R7R1 + fn, "rr")
    prc, po = run_cli(PCLI, "e00", blob, n + 1024)
    good = (orc == 0 and len(oo) == n and rlive == n and olive == oo
            and rrecon == n and orecon == oo and prc == 0 and po == oo)
    ok += good
    if not good:
        print(f"  *** {fn} n={n} ora=rc{orc}:{len(oo)} live={rlive} "
              f"recon={rrecon} cli=rc{prc}:{len(po)} "
              f"liveB={olive == oo} reconB={orecon == oo} cliB={po == oo}")
print(f"R7R1-29 M38 byte-exact-vs-oracle {ok}/29 "
      f"(oracle+live+recon+port_cli, all byte-equal)")
sys.exit(0 if ok == 29 else 1)
