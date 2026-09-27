#!/usr/bin/env python3
"""y-e01quad bed5b: blk1 crossing mine (all full+holdout n>=16384 e01).

Walk ORACLE takes blk1 from oracle cut0 (S=0,pos=cut0,B1=32768,M1=32774);
find sea-crossings; record (remain,run1,ml1,decision: midsea@pred?/flush?).
Pins the remain gate T (s04-blk1 remain=31 flush vs s07-blk1 remain=160 fire).
"""
import subprocess, sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/port/tests/battery")
sys.path.insert(0, R + "/tmp/hint-um1")
from battery import corpus_for_seed
from u_mb import mb_takes, split

ORACLE = R + "/tmp/portrepo/oracle_probe"
PORT = W = R + "/tmp/portrepo/oracle_probe"  # oracle takes only; port unused
B1, M1, SPLITMIN = 32768, 32774, 9

def enc(cli, sel, data):
    p = subprocess.run([cli, "enc", sel], input=data,
                       capture_output=True, timeout=300)
    assert p.returncode == 0
    return p.stdout

def esc1(rest):
    return 1 if rest <= 254 else 5

def tok_esc(run, mlen, is_new):
    e = 0
    if run >= 3:
        e += esc1(run - 3)
    if mlen >= 2:
        mc = mlen - 2
        if is_new:
            if mc > 30:
                e += esc1(mc - 31)
        else:
            if mc > 6:
                e += esc1(mc - 7)
    return e

def comp_cuts(b):
    cuts, acc = [], 0
    for typ, off, ln, ds in split(b):
        if typ == "END":
            break
        acc += ds
        if typ == "COMP":
            cuts.append(acc)
    return cuts

fires, nonfires = [], []
for seed in list(range(17)) + list(range(17, 21)):
    for iid, data in corpus_for_seed(seed, "full"):
        parts = iid.split("-")
        if len(parts) != 3 or "p" in parts[1]:
            continue
        n = int(parts[1][1:])
        if n < 16384:
            continue
        ob = enc(ORACLE, "e01", data)
        to, _ = mb_takes(encbytes=ob)
        cuts = comp_cuts(ob)
        if len(cuts) < 2:
            continue
        cut0, cut1 = cuts[0], cuts[1]
        fill1 = [t for t in to if t[0] == cut1]
        cls1 = "midsea" if fill1 else "flush"
        # blk1 takes: M in (cut0, ...]; need sea-holder past cut1 too.
        # Drop fillers (M==cut or M==n: framing records, not parse takes)
        # and stitch their runs into the next take.
        cset = set(cuts) | {n}
        raw = [(M, r, l, isn) for (M, r, l, d, isn, sl, b) in to
               if M > cut0]
        t1 = []
        carry = 0
        for (M, r, l, isn) in raw:
            if M in cset:
                carry += r
                continue
            t1.append((M, r + carry, l, isn))
            carry = 0
        if not t1:
            continue
        shrunk = [(t1[0][0] - cut0, t1[0][2], t1[0][3])] + \
                 [(r, l, isn) for (M, r, l, isn) in t1[1:]]
        costs = [1 + tok_esc(r, l, isn) + r + (5 if isn else 0)
                 for (r, l, isn) in shrunk]
        S, pos = 0, cut0
        found = None
        for i, (run, ml, isn) in enumerate(shrunk):
            Sn = S + costs[i]
            posn = pos + run + ml
            if posn > cut1 and found is None and i > 0:
                pass
            if i + 1 < len(shrunk):
                run1, ml1, isn1 = shrunk[i + 1]
                Cb_new = Sn
                rem1 = B1 - Cb_new
                if posn <= cut1 and Cb_new < B1 and rem1 < run1 \
                   and rem1 >= SPLITMIN:
                    pred = posn + rem1
                    hit = (pred == cut1)
                    found = (rem1, run1, ml1, isn1, pred, hit)
                    break
            S, pos = Sn, posn
            if pos > cut1 + 5000:
                break
        if found:
            rem1, run1, ml1, isn1, pred, hit = found
            rec = (iid, rem1, run1, ml1, cls1, pred, cut1)
            (fires if hit else nonfires).append(rec)
            print(f"{iid} cut1={cut1} {cls1} CROSS remain={rem1} run1={run1} "
                  f"ml1={ml1} pred={pred} {'HIT' if hit else 'MISS(+flush?)'}")
        elif cls1 == "midsea":
            print(f"{iid} cut1={cut1} midsea NO-CROSS??")
        sys.stdout.flush()

print("=== summary ===")
print(f"fires={len(fires)} nonfires={len(nonfires)}")
if fires:
    print("fire remains:", sorted(r[1] for r in fires))
if nonfires:
    print("nonfire remains:", sorted(r[1] for r in nonfires))
    for r in nonfires:
        print("  NONFIRE:", r)
