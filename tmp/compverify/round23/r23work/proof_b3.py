#!/usr/bin/env python3
"""R23 BLOCK3a: REV-8 + Q8-census-30 + R10-47 + Q13-floors on M38.
REV-8/Q8: vec-r12 pins refuse 0/0 both trees @70000.
R10-47: u6x_redrive/valid 47 files; oracle ACC (live probe) + both trees byte-exact (sel+n from filename).
Floors: F1/F2/F3 forged from Q13-ANSWERS inline hex + C1/C2 vec-r12 controls; cap 1069; port both-trees + 1 live-oracle leg each."""
import hashlib, os, re, subprocess, sys

CR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/"
W = CR + "tmp/compverify/round23/r23work/"
V = CR + "tmp/testlane/vec-r12/"
U6X = CR + "tmp/impldec/u6x_redrive/valid/"
ORA = CR + "tmp/portrepo/oracle_probe"
OUT = W + "out/"
os.makedirs(OUT, exist_ok=True)
os.makedirs(W + "floors", exist_ok=True)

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

fails = []
def check(name, cond, extra=""):
    print(("OK  " if cond else "FAIL") + " " + name + (" " + extra if extra else ""))
    if not cond:
        fails.append(name)

# REV-8
rev = ["v01-s01-n100-sparse-0xe00-m13.bin", "v02-s02-n65-sparse-0xe00-m31.bin",
       "v03-s04-n63-sparse-0xe00-m31.bin", "v04-s07-n100-sparse-0xe00-m39.bin",
       "v05-s07-n128-period-0xe00-m13.bin", "v06-s09-n64-sparse-0xe00-m31.bin",
       "v07-s11-n256-alphabet-0xe00-m38.bin", "v08-s15-n64-sparse-0xe00-m38.bin"]
r8 = 0
for fn in rev:
    rl, _ = run12(W + "r23_live", 70000, V + fn, "b3v")
    rr, _ = run12(W + "r23_recon", 70000, V + fn, "b3w")
    r8 += (rl == 0 and rr == 0)
    if not (rl == 0 and rr == 0):
        print(f"  *** {fn} live={rl} recon={rr}")
check("REV-8 refuse 0/0 both trees", r8 == 8, f"{r8}/8")
v01sha = hashlib.sha256(open(V + rev[0], "rb").read()).hexdigest()
check("REV-8 v01 sha vs PINSET-R12", v01sha == "b6dd395739a94a1267bd17078bfda8dff8457c014f5ca5ce073358842590d01e", v01sha[:16])

# Q8-census-30 (18 pins)
q8 = ["r01-flip-rep.bin", "r02-u19-rep.bin", "r03-ol-u02.bin", "r04-ol-u03.bin",
      "r05-ol-u04.bin", "r06-ol-u18.bin", "r07-tw1b-u0.bin", "r08-tw1b-u1.bin",
      "r09-tw1b-u5.bin", "r10-tw1b-u27.bin", "r11-tw1b-u254.bin", "r12-ol-u0.bin",
      "r13-ol-u1.bin", "r14-ol-u5.bin", "r15-ol-u27.bin", "r16-ol-u254.bin",
      "r17-lit-ol.bin", "r18-n44-ol.bin"]
q = 0
for fn in q8:
    rl, _ = run12(W + "r23_live", 70000, V + fn, "b3q")
    rr, _ = run12(W + "r23_recon", 70000, V + fn, "b3e")
    q += (rl == 0 and rr == 0)
    if not (rl == 0 and rr == 0):
        print(f"  *** {fn} live={rl} recon={rr}")
check("Q8-census-30 refuse (18 pins / 30 legs)", q == 18, f"{q}/18")

# R10-47
files = sorted(f for f in os.listdir(U6X) if f.endswith(".bin"))
assert len(files) == 47, len(files)
selmap = {"0xe00": "e00", "0xe01": "e01", "0xe05": "e05", "0xe09": "e09"}
r10 = oref = 0
for fn in files:
    m = re.match(r"\d+-\S+-n(\d+)-\S+-(0xe0[0-9])-valid\.bin", fn)
    assert m, fn
    n, sel = int(m.group(1)), selmap[m.group(2)]
    blob = open(U6X + fn, "rb").read()
    orc, oo = run_cli(ORA, sel, blob, n + 1024)
    if not (orc == 0 and len(oo) == n):
        oref += 1
        print(f"  *** ORACLE {fn} sel={sel} n={n} rc={orc} len={len(oo)}")
        continue
    rl, ol = run12(W + "r23_live", n + 1024, U6X + fn, "b3l")
    rr, orr = run12(W + "r23_recon", n + 1024, U6X + fn, "b3r")
    good = (rl == n and ol == oo and rr == n and orr == oo)
    r10 += good
    if not good:
        print(f"  *** {fn} sel={sel} n={n} live={rl} recon={rr} liveB={ol == oo} reconB={orr == oo}")
check("R10-47 oracle ACC 47/47", oref == 0, f"oref={oref}")
check("R10-47 port==oracle byte-exact both trees", r10 == 47, f"{r10}/47")

# Q13-floors (forge from Q13-ANSWERS inline hex; C1/C2 = vec-r12 r19 controls)
F = {"F1": "012d00000018001800415858425907c740ffff000000000200000300070005000000ff",
     "F2": "012d00000018001800415858425907c740ff00010000000200000300070005000000ff",
     "F3": "012d00000018001800415858425907c740ff2c010000000200000300070005000000ff"}
fl = fo = 0
for name, hx in F.items():
    blob = bytes.fromhex(hx)
    p = W + f"floors/{name}.bin"
    open(p, "wb").write(blob)
    orc, oo = run_cli(ORA, "e05", blob, 1069)
    rl, _ = run12(W + "r23_live", 1069, p, "b3f")
    rr, _ = run12(W + "r23_recon", 1069, p, "b3g")
    fl += (rl == 0 and rr == 0)
    fo += (orc == 10 and len(oo) == 0)
    print(f"  floor-{name}: port live={rl} recon={rr} oracle=rc{orc}:{len(oo)}")
check("Q13-floors F1/F2/F3 refuse both trees (9/9 w/ oracle record)", fl == 3, f"{fl}/3")
check("Q13-floors live-oracle cross 3/3 REF", fo == 3, f"{fo}/3")
c1b = open(V + "r19/r006.bin", "rb").read()
orc, oo = run_cli(ORA, "e05", c1b, 1069)
rl, ol = run12(W + "r23_live", 1069, V + "r19/r006.bin", "b3c")
rr, orr = run12(W + "r23_recon", 1069, V + "r19/r006.bin", "b3d")
c1sha = hashlib.sha256(oo).hexdigest() if orc == 0 else "-"
check("Q13-C1 control ACC 45B sha49e3 x3", orc == 0 and len(oo) == 45 and c1sha.startswith("49e3aed362ab64a0") and rl == 45 and ol == oo and rr == 45 and orr == oo, c1sha[:16])
# C2-analog: Q12 r012 bytes are out-of-wall; use pinned frozen-refuse R01 (oracle rc10 x3 sels) as refuse-end control
orc2, oo2 = run_cli(ORA, "e01", open(V + "r01-flip-rep.bin", "rb").read(), 1069)
rl2, _ = run12(W + "r23_live", 1069, V + "r01-flip-rep.bin", "b3h")
rr2, _ = run12(W + "r23_recon", 1069, V + "r01-flip-rep.bin", "b3i")
check("Q13-C2-analog frozen-refuse both-refuse", orc2 == 10 and rl2 == 0 and rr2 == 0, f"ora=rc{orc2} live={rl2} recon={rr2}")

print(f"BLOCK3a: REV-8 {r8}/8, Q8-30 {q}/18 pins, R10-47 {r10}/47, floors {fl}/3 (+controls)")
sys.exit(0 if not fails else 1)
