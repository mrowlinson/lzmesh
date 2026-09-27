#!/usr/bin/env python3
"""y-e01quad bed4: L1 sea-crossing mine (all full-tier n>=16384) + quad blk1 test.

For each input: enc e01 both sides; decode takes; walk PORT takes blk0
spend; find sea-crossings (Cb<B0, remain<run, remain>=9); classify oracle
cut0 (mid-sea? take-end? cutpos==pred?) vs crossing-take mlen.
Then quad blk1: walk ORACLE takes with blk=1 (S=0,B1) predict cut1.
"""
import subprocess, sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
W = R + "/tmp/wt-y-e01quad"
sys.path.insert(0, R + "/port/tests/battery")
sys.path.insert(0, R + "/tmp/hint-um1")
from battery import corpus_for_seed
from u_mb import mb_takes

ORACLE = R + "/tmp/portrepo/oracle_probe"
PORT = W + "/port/port_cli"
B0, B1, M0, SPLITMIN = 16384, 32768, 16391, 9
QUAD = {(4, 100000), (7, 65535), (12, 65536), (13, 65535)}

def enc(cli, sel, data):
    p = subprocess.run([cli, "enc", sel], input=data,
                       capture_output=True, timeout=300)
    assert p.returncode == 0, (cli, p.returncode)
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
    """Cumulative COMP cuts from split()."""
    from u_mb import split
    cuts, acc = [], 0
    for typ, off, ln, ds in split(b):
        if typ == "END":
            break
        acc += ds
        if typ == "COMP":
            cuts.append(acc)
    return cuts

rows = []
for seed in range(17, 21):
    for iid, data in corpus_for_seed(seed, "full"):
        parts = iid.split("-")
        if len(parts) != 3 or "p" in parts[1]:
            continue
        n = int(parts[1][1:])
        if n < 16384:
            continue
        ob = enc(ORACLE, "e01", data)
        pb = enc(PORT, "e01", data)
        to, _ = mb_takes(encbytes=ob)
        tp, _ = mb_takes(encbytes=pb)
        ocuts = comp_cuts(ob)
        pcuts = comp_cuts(pb)
        oc0 = ocuts[0] if ocuts and (len(ocuts) > 1 or ocuts[0] < n) else n
        pc0 = pcuts[0] if pcuts and (len(pcuts) > 1 or pcuts[0] < n) else n
        # walk GLOBAL port takes (h3_split input), drop terminator M==n
        pt = [(r, l, isn) for (M, r, l, d, isn, sl, b) in tp if M < n]
        costs = [1 + tok_esc(r, l, isn) + r + (5 if isn else 0)
                 for (r, l, isn) in pt]
        S, pos = 1, 1
        crossings = []
        for i, (run, ml, isn) in enumerate(pt):
            Sn = S + costs[i]
            posn = pos + run + ml
            if i + 1 < len(pt):
                run1, ml1, isn1 = pt[i + 1]
                Cb_new = Sn - 1
                rem1 = B0 - Cb_new
                if Cb_new < B0 and rem1 < run1 and rem1 >= SPLITMIN:
                    crossings.append((i + 1, ml1, isn1, run1, rem1,
                                      posn + rem1))
            S, pos = Sn, posn
        # classify oracle cut0
        if oc0 >= n:
            cls = "single"
        else:
            # mid-sea iff oracle filler at cut0 (bed2 rule)
            fill = [t for t in to if t[0] == oc0 and t[6] == 0]
            cls = "midsea" if fill else "takeend"
        pred = crossings[0][5] if crossings else None
        match = (pred == oc0) if pred is not None and oc0 < n else None
        isquad = (seed, n) in QUAD
        rows.append((iid, n, len(ob), len(pb), ob == pb, oc0,
                     pc0, cls,
                     [(c[1], c[3], c[5]) for c in crossings[:2]],
                     pred, match, isquad))
        print(f"{iid} n={n} {'IDENT' if ob == pb else 'DIFF'} oc0={oc0} "
              f"pc0={pc0} ocls={cls} x={[ (c[1],c[3],c[5]) for c in crossings[:2]]} "
              f"pred={pred} match={match}{' QUAD' if isquad else ''}")
        sys.stdout.flush()

print("=== summary ===")
mid = [r for r in rows if r[7] == "midsea"]
te = [r for r in rows if r[7] == "takeend"]
sg = [r for r in rows if r[7] == "single"]
print(f"cells={len(rows)} midsea={len(mid)} takeend={len(te)} single={len(sg)}")
# crossing-mlen histogram vs oracle class
from collections import Counter
print("midsea crossing-mlen:", Counter(r[8][0][0] for r in mid if r[8]))
print("takeend crossing-mlen:", Counter(r[8][0][0] for r in te if r[8]))
print("midsea w/o crossing:", [r[0] for r in mid if not r[8]])
print("takeend w/ crossing:", [(r[0], r[8], r[5]) for r in te if r[8]])
print("pred==oc0:", sum(1 for r in rows if r[10] is True), "/",
      sum(1 for r in rows if r[10] is not None))
print("mismatch:", [(r[0], r[9], r[5], r[8]) for r in rows
                    if r[10] is False])
