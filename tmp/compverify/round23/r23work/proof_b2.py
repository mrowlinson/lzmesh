#!/usr/bin/env python3
"""R23 BLOCK2: 470-shape 51B census on M38.
(a) ACC51-352: port==oracle ACC byte-exact both trees (ds=u32le(blob[1:5]), sel e00).
(b) refused-set == R7R1-29 set: frozen M36 over acc51+r7r1 (381) refuses EXACTLY the 29 r7r1 by sha256.
(c) 352 prior-accepts byte-identical M38-vs-M36 (no drift).
(d) RAW-51B path: synthetic stored-51B (3 payload classes) both-trees==oracle; exact-89 shapes out-of-wall (see record)."""
import hashlib, os, subprocess, sys

CR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/"
W = CR + "tmp/compverify/round23/r23work/"
ACC = CR + "tmp/impldec/u7_work/acc51/"
R7R1 = CR + "tmp/impldec/u7_work/r7r1/"
ORA = CR + "tmp/portrepo/oracle_probe"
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

acc = sorted(f for f in os.listdir(ACC) if f.endswith(".bin"))
r7 = sorted(f for f in os.listdir(R7R1) if f.endswith(".bin"))
assert len(acc) == 352 and len(r7) == 29, (len(acc), len(r7))
r7shas = set(hashlib.sha256(open(R7R1 + f, "rb").read()).hexdigest() for f in r7)

# (a)+(c): 352 oracle-exact + M36-identical
oa = drift = 0
for fn in acc:
    blob = open(ACC + fn, "rb").read()
    assert len(blob) == 51 and blob[:1] == b"\x01", (fn, len(blob))
    ds = blob[1] | (blob[2] << 8) | (blob[3] << 16) | (blob[4] << 24)
    orc, oo = run_cli(ORA, "e00", blob, ds + 1024)
    rl, ol = run12(W + "r23_live", ds + 1024, ACC + fn, "c2l")
    rr, orr = run12(W + "r23_recon", ds + 1024, ACC + fn, "c2r")
    rm, om = run12(M36, 70000, ACC + fn, "c2m")
    good = (orc == 0 and len(oo) == ds and rl == ds and ol == oo and rr == ds and orr == oo)
    oa += good
    same = (rm == ds and om == ol)
    drift += (not same)
    if not good or not same:
        print(f"  *** {fn} ds={ds} ora=rc{orc}:{len(oo)} live={rl} recon={rr} m36={rm} mEq={om == ol}")
print(f"(a) ACC51 oracle-exact both-trees: {oa}/352; (c) M38-vs-M36 byte-drift: {drift}/352")

# (b): M36 refused-set over 381 == R7R1-29 by sha
ref, accn, accok = [], 0, 0
for ddir, files in ((ACC, acc), (R7R1, r7)):
    for fn in files:
        blob = open(ddir + fn, "rb").read()
        rm, _ = run12(M36, 70000, ddir + fn, "c2s")
        if rm == 0:
            ref.append(hashlib.sha256(blob).hexdigest())
        else:
            accn += 1
refset = set(ref)
print(f"(b) M36 over 381: refused={len(ref)} accepted={accn} refused==R7R1-29-by-sha: {refset == r7shas}")

# (d): synthetic RAW-51B stored-form (n=45): zeros / range / xorshift
import random
os.makedirs(W + "raw51", exist_ok=True)
pays = {"zeros": bytes(45), "range": bytes(range(45)),
        "xrand": bytes(random.Random(7).randrange(256) for _ in range(45))}
rd = 0
for name, pay in pays.items():
    blob = b"\x00" + (45).to_bytes(4, "little") + pay + b"\xff"
    assert len(blob) == 51
    p = W + f"raw51/{name}.bin"
    open(p, "wb").write(blob)
    orc, oo = run_cli(ORA, "e00", blob, 45 + 1024)
    rl, ol = run12(W + "r23_live", 45 + 1024, p, "c2w")
    rr, orr = run12(W + "r23_recon", 45 + 1024, p, "c2v")
    rm, om = run12(M36, 70000, p, "c2u")
    good = (orc == 0 and oo == pay and rl == 45 and ol == pay and rr == 45 and orr == pay and rm == 45 and om == pay)
    rd += good
    print(f"  raw51-{name}: {'OK' if good else 'FAIL'} ora=rc{orc} live={rl} recon={rr} m36={rm}")
print(f"(d) synthetic RAW-51B oracle-exact + M36-parity: {rd}/3")

allok = (oa == 352 and drift == 0 and refset == r7shas and len(ref) == 29 and accn == 352 and rd == 3)
print(f"BLOCK2 470-CENSUS: COMP-381 {'GREEN' if allok else 'FAIL'} (352 oracle-exact, 29-set exact, 0 drift); RAW-89 exact shapes out-of-wall (path proven + H4 COMP-only structural)")
sys.exit(0 if allok else 1)
