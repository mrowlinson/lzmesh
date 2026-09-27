#!/usr/bin/env python3
"""y-e01quad bed5d: blk0+blk1 crossing mine, seeds 61-100 (oracle takes).

Walk ORACLE takes (filler-skipped+stitched) blk0 (S=1,B0=16384) and blk1
(S=0,B1=32768); collect (block,remain,run1,ml1,decision,pred==cut?).
Pins remain-gate T in (34,43] and re-checks mlen-irrelevance.
"""
import subprocess, sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/port/tests/battery")
sys.path.insert(0, R + "/tmp/hint-um1")
from battery import corpus_for_seed
from u_mb import mb_takes, split

ORACLE = R + "/tmp/portrepo/oracle_probe"
SPLITMIN = 9
BUD = {0: 16384, 1: 32768}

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

def walk_blk(takes, n, cuts, blk, base, B):
    """Walk takes from base; return crossing (remain,run1,ml1,pred) or None."""
    cset = set(cuts) | {n}
    raw = [(M, r, l, isn) for (M, r, l, d, isn, sl, b) in takes if M > base]
    t1, carry = [], 0
    for (M, r, l, isn) in raw:
        if M in cset:
            carry += r
            continue
        t1.append((M, r + carry, l, isn))
        carry = 0
    if not t1:
        return None
    if blk == 0:
        # take#0 decoded run exact (cpos0=1); no pre-filler possible
        tk = [(r, l, isn) for (M, r, l, isn) in t1]
    else:
        # sea-holder shrunk: run' = M - base (h3_split post-cut state)
        tk = [(t1[0][0] - base, t1[0][2], t1[0][3])] + \
             [(r, l, isn) for (M, r, l, isn) in t1[1:]]
    costs = [1 + tok_esc(r, l, isn) + r + (5 if isn else 0)
             for (r, l, isn) in tk]
    S = 1 if blk == 0 else 0
    pos = 1 if blk == 0 else base
    cut = cuts[blk] if blk < len(cuts) else n
    for i, (run, ml, isn) in enumerate(tk):
        Sn = S + costs[i]
        posn = pos + run + ml
        if i + 1 < len(tk):
            run1, ml1, isn1 = tk[i + 1]
            Cb = Sn - (1 if blk == 0 else 0)
            rem1 = B - Cb
            if posn <= cut and Cb < B and rem1 < run1 \
               and rem1 >= SPLITMIN:
                return (rem1, run1, ml1, posn + rem1)
        S, pos = Sn, posn
        if pos > cut + 5000:
            break
    return None

fires, nonfires = [], []
for seed in range(61, 101):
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
        for blk in (0, 1):
            if blk >= len(cuts):
                continue
            cut = cuts[blk]
            if cut >= n:
                continue
            base = cuts[blk - 1] if blk > 0 else 0
            x = walk_blk(to, n, cuts, blk, base, BUD[blk])
            fill = [t for t in to if t[0] == cut]
            cls = "midsea" if fill else "flush"
            if x:
                rem1, run1, ml1, pred = x
                hit = (pred == cut)
                rec = (iid, blk, rem1, run1, ml1, cls, pred, cut)
                (fires if hit else nonfires).append(rec)
                print(f"{iid} b{blk} cut={cut} {cls} CROSS remain={rem1} "
                      f"run1={run1} ml1={ml1} pred={pred} "
                      f"{'HIT' if hit else 'MISS'}")
        sys.stdout.flush()

print("=== summary ===")
print(f"fires={len(fires)} nonfires={len(nonfires)}")
print("fire remains:", sorted(r[2] for r in fires))
print("nonfire remains:", sorted(r[2] for r in nonfires))
for r in nonfires:
    print("  NONFIRE:", r)
print("fire mlens:", sorted(set(r[4] for r in fires)))
