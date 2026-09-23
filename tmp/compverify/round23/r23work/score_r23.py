#!/usr/bin/env python3
"""R12 redrive+score: every pin on M36-live + M35-recon TODAY.
Usage: score_r12.py  (paths fixed, sibling only, zero oracle contact)
Prints per-pin ret/bytes verdicts + sha; exit 1 on any expectation miss."""
import hashlib
import os
import subprocess
import sys

R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
T = R + "/tmp/testlane"
V = T + "/vec-r12"
OUT = R + "/tmp/compverify/round23/r23work/outpin"
os.makedirs(OUT, exist_ok=True)
LIVE = R + "/tmp/compverify/round23/r23work/r23_live"
RECON = R + "/tmp/compverify/round23/r23work/r23_recon"

fails = []


def sha(b):
    return hashlib.sha256(b).hexdigest()


def sha16(b):
    return sha(b)[:16]


def run(binpath, cap, files, outbase):
    for x in os.listdir(OUT):
        if x.startswith(os.path.basename(outbase) + ".") and x.endswith(".bin"):
            os.remove(os.path.join(OUT, x))
    p = subprocess.run([binpath, str(cap), outbase] + files,
                       capture_output=True, text=True, timeout=300)
    rets = {}
    for line in p.stdout.splitlines():
        t = line.split()
        if len(t) == 2 and t[0].lstrip("-").isdigit():
            rets[t[1]] = int(t[0])
    outs = {}
    for j, f in enumerate(files):
        op = "%s.%d.bin" % (outbase, j)
        if os.path.exists(op):
            with open(op, "rb") as fh:
                outs[f] = fh.read()
    return rets, outs


def check(name, cond, extra=""):
    print(("OK  " if cond else "FAIL") + " " + name + (" " + extra if extra else ""))
    if not cond:
        fails.append(name)


def fbytes(path):
    with open(path, "rb") as fh:
        return fh.read()


# ---------- BLOCK 1: refuse pins @70000 ----------
b1 = sorted(V + "/" + x for x in os.listdir(V)
            if x.endswith(".bin") and (x.startswith("r0") or x.startswith("r1"))) + \
    sorted(V + "/" + x for x in os.listdir(V)
           if x.endswith(".bin") and x.startswith("v0"))
print("== B1 refuse set: %d files ==" % len(b1))
rl, ol = run(LIVE, 70000, b1, OUT + "/b1live")
rr, orr = run(RECON, 70000, b1, OUT + "/b1recon")
b1id = {}
for f in b1:
    nm = os.path.basename(f)
    lv, rv = rl.get(f, -1), rr.get(f, -1)
    check("B1-refuse-both-" + nm, lv == 0 and rv == 0,
          "live=%s recon=%s sha=%s" % (lv, rv, sha16(fbytes(f))))
    b1id[nm] = (lv, rv, sha16(fbytes(f)))

# ---------- BLOCK 2a: vec-cc @70000 ----------
cc = [V + "/c%03d.bin" % i for i in range(64)]
print("== B2a cc set: 64 files ==")
rl, ol = run(LIVE, 70000, cc, OUT + "/ccalive")
rr, orr = run(RECON, 70000, cc, OUT + "/ccarecon")
cclog = []
for i in range(64):
    f = cc[i]
    nm = "c%03d" % i
    raw = fbytes(f[:-4] + ".raw")
    lv, rv = rl.get(f, -1), rr.get(f, -1)
    lo, ro = ol.get(f), orr.get(f)
    if i < 6:  # cc-replicas: ACCEPT byte-exact both trees
        ok = lv == len(raw) and rv == len(raw) and lo == raw and ro == raw
        check("B2a-cc-rep-exact-" + nm, ok,
              "ret=%s/%s rawlen=%d sha=%s" % (lv, rv, len(raw), sha16(fbytes(f))))
    else:  # cc-twins: scored per-pair below; record raw here
        cclog.append((nm, lv, rv, lo, ro, raw, sha16(fbytes(f))))
# pair scoring: (c006,c007)=(1B,OL) u=0 ... ascending u list
us = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18,
      19, 20, 21, 22, 23, 24, 25, 26, 27, 254]
acc_pairs = []
for k, u in enumerate(us):
    a = cclog[2 * k]
    b = cclog[2 * k + 1]
    la1, lr1, lo1, ro1 = a[1], a[2], a[3], a[4]
    la2, lr2, lo2, ro2 = b[1], b[2], b[3], b[4]
    agree = (la1 > 0) == (la2 > 0) and (lr1 > 0) == (lr2 > 0) and \
        (la1 > 0) == (lr1 > 0) and (la2 > 0) == (lr2 > 0)
    ident = True
    if la1 > 0:
        ident = lo1 == lo2 and ro1 == ro2 and lo1 == ro1
        acc_pairs.append(u)
    check("B2a-cc-twin-agree-u%d" % u, agree and ident,
          "1B=%s/%s OL=%s/%s eq=%s" % (la1, lr1, la2, lr2, ident))
print("B2a-cc-accept-pairs: %s" % acc_pairs)
check("B2a-cc-accept-exactly-u234", acc_pairs == [2, 3, 4], str(acc_pairs))

# ---------- BLOCK 2b: R19 CC subset @70000 ----------
r19 = [V + "/r19/r%03d.bin" % i for i in range(6, 12)] + \
      [V + "/r19/r%03d.bin" % i for i in range(18, 44)]
print("== B2b r19cc set: %d files ==" % len(r19))
rl, ol = run(LIVE, 70000, r19, OUT + "/r19live")
rr, orr = run(RECON, 70000, r19, OUT + "/r19recon")
for i in range(6, 12):
    f = V + "/r19/r%03d.bin" % i
    raw = fbytes(f[:-4] + ".raw")
    lv, rv = rl.get(f, -1), rr.get(f, -1)
    lo, ro = ol.get(f), orr.get(f)
    check("B2b-r19cc-rep-exact-r%03d" % i, lv == len(raw) and rv == len(raw) and
          lo == raw and ro == raw,
          "ret=%s/%s rawlen=%d sha=%s" % (lv, rv, len(raw), sha16(fbytes(f))))
ru = [0, 1, 2, 7, 8, 14, 16, 18, 19, 20, 21, 27, 254]
racc = []
for k, u in enumerate(ru):
    f1 = V + "/r19/r%03d.bin" % (18 + 2 * k)
    f2 = V + "/r19/r%03d.bin" % (19 + 2 * k)
    a1, r1 = rl.get(f1, -1), rr.get(f1, -1)
    a2, r2 = rl.get(f2, -1), rr.get(f2, -1)
    o1l, o1r = ol.get(f1), orr.get(f1)
    o2l, o2r = ol.get(f2), orr.get(f2)
    agree = (a1 > 0) == (a2 > 0) and (r1 > 0) == (r2 > 0) and \
        (a1 > 0) == (r1 > 0) and (a2 > 0) == (r2 > 0)
    check("B2b-r19cc-twin-agree-u%d" % u, agree,
          "1B=%s/%s OL=%s/%s" % (a1, r1, a2, r2))
    if a1 > 0:
        racc.append(u)
print("B2b-r19cc-accept-pairs: %s" % racc)
check("B2b-r19cc-accept-exactly-u181920", racc == [18, 19, 20], str(racc))
# u=20 == D1-exact: OL out == D1 native raw
d1raw = fbytes(V + "/r19/r000.raw")
o20 = ol.get(V + "/r19/r037.bin")
check("B2b-r19cc-u20-D1-exact", o20 == d1raw,
      "outlen=%s d1raw=%d" % (len(o20) if o20 else -1, len(d1raw)))
# accept-pair outlens 45B
for k, u in ((7, 18), (8, 19), (9, 20)):
    f1 = V + "/r19/r%03d.bin" % (18 + 2 * k)
    check("B2b-r19cc-acclen-u%d" % u, rl.get(f1) == 45, "ret=%s" % rl.get(f1))

# ---------- BLOCK 3: u18 twin @cap31 vs @70000 ----------
u18 = V + "/u18-tw1b.bin"
print("== B3 u18 twin ==")
r31l, o31l = run(LIVE, 31, [u18], OUT + "/u18c31live")
r31r, o31r = run(RECON, 31, [u18], OUT + "/u18c31recon")
r70l, o70l = run(LIVE, 70000, [u18], OUT + "/u18c70live")
r70r, o70r = run(RECON, 70000, [u18], OUT + "/u18c70recon")
a, b = r31l.get(u18, -1), r31r.get(u18, -1)
oa, ob = o31l.get(u18), o31r.get(u18)
check("B3-u18-cap31-acc-both", a == 31 and b == 31,
      "live=%s recon=%s" % (a, b))
check("B3-u18-cap31-out-ident", oa is not None and oa == ob,
      "sha=%s" % (sha16(oa) if oa else "NONE"))
c, d = r70l.get(u18, -2), r70r.get(u18, -2)
check("B3-u18-cap70k-refuse-both", c == 0 and d == 0,
      "live=%s recon=%s" % (c, d))
check("B3-u18-bin-sha", True, "sha=%s" % sha(fbytes(u18)))
if oa:
    print("B3-u18-cap31-out-sha256: %s" % sha(oa))

print("fails=%d" % len(fails))
sys.exit(1 if fails else 0)
