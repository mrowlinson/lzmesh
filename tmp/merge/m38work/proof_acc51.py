#!/usr/bin/env python3
"""M38 FLUSH4b: ACC51-352 both M38 trees accept-exact (ret==ds, bytes equal).
Vectors: tmp/impldec/u7_work/acc51/ (in-wall). ds = u32le blob[1:5]."""
import os, subprocess, sys

CR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/"
W = CR + "tmp/merge/m38work/"
ACC = CR + "tmp/impldec/u7_work/acc51/"
OUT = W + "acc51out/"
os.makedirs(OUT, exist_ok=True)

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

files = sorted(f for f in os.listdir(ACC) if f.endswith(".bin"))
assert len(files) == 352, len(files)
ok = 0
for fn in files:
    blob = open(ACC + fn, "rb").read()
    ds = blob[1] | (blob[2] << 8) | (blob[3] << 16) | (blob[4] << 24)
    rl, ol = run12(W + "m38_live", ds + 1024, ACC + fn, "al")
    rr, orr = run12(W + "m38_recon", ds + 1024, ACC + fn, "ar")
    good = (rl == ds and rr == ds and ol == orr and ol is not None)
    ok += good
    if not good:
        print(f"  *** {fn} ds={ds} live={rl} recon={rr}")
print(f"ACC51-352 M38 accept-exact both-trees {ok}/352")
sys.exit(0 if ok == 352 else 1)
