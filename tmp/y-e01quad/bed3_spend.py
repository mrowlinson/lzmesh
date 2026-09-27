#!/usr/bin/env python3
"""y-e01quad bed3: replicate h3_split blk0 spend walk; predict F1-arm cutpos."""
import subprocess, sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
W = R + "/tmp/wt-y-e01quad"
sys.path.insert(0, R + "/port/tests/battery")
sys.path.insert(0, R + "/tmp/hint-um1")
from battery import corpus_for_seed
from u_mb import mb_takes

ORACLE = R + "/tmp/portrepo/oracle_probe"
PORT = W + "/port/port_cli"
CELLS = {(4, 100000, "alphabet"), (7, 65535, "alphabet"),
         (12, 65536, "alphabet"), (13, 65535, "alphabet")}
B0, M0, SPLITMIN, LSTAR = 16384, 16391, 9, 6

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

for seed in (4, 7, 12, 13):
    for iid, data in corpus_for_seed(seed, "full"):
        parts = iid.split("-")
        if len(parts) != 3 or "p" in parts[1]:
            continue
        if (int(parts[0][1:]), int(parts[1][1:]), parts[2]) not in CELLS:
            continue
        ob = enc(ORACLE, "e01", data)
        pb = enc(PORT, "e01", data)
        to, _ = mb_takes(encbytes=ob)
        tp, _ = mb_takes(encbytes=pb)
        # oracle blk0 cut = base of blk1 = ds0
        ocut = to[[t[6] for t in to].index(1)][0] - \
            to[[t[6] for t in to].index(1)][1] \
            if 1 in [t[6] for t in to] else None
        # simpler: first take of blk1 has M>=cut; cut = ? use run fill:
        # blk0 last take: M+? -> oracle filler M==cut
        ofill = [t for t in to if t[6] == 0][-1]
        oc0 = ofill[0]  # filler M == cut (bed2-proven)
        # port takes, drop final terminator (M==n)
        pt = [(t[1], t[2], t[4]) for t in tp if t[0] < len(data)]
        # walk
        S, pos = 1, 1
        base_cut, base_i = None, None
        costs = []
        for (run, ml, isn) in pt:
            e = tok_esc(run, ml, isn)
            costs.append(1 + e + run + (5 if isn else 0))
        arm_hits = []
        for i, (run, ml, isn) in enumerate(pt):
            Sn = S + costs[i]
            posn = pos + run + ml
            if i + 1 < len(pt):
                run1, ml1, isn1 = pt[i + 1]
                Cb_new = Sn - 1
                cn = costs[i + 1]
                # F1 seacut-lookahead hypothetical (L1 twin)
                rem1 = B0 - Cb_new
                if Cb_new < B0 and rem1 < run1 and rem1 >= SPLITMIN:
                    arm_hits.append((i + 1, ml1,
                                     "FIRES" if ml1 <= 3 else "L-GATED",
                                     posn + rem1))
                cut = None
                if Cb_new >= B0:
                    cut = "take-close"
                elif Sn + cn > M0:
                    cut = "M-cap"
                elif ml1 < LSTAR and isn1 and Cb_new + run1 > B0 - 1:
                    cut = "short-prosp"
                if cut and base_cut is None:
                    base_cut, base_i = posn, (i, cut)
                    if len(arm_hits) >= 2:
                        break
            S, pos = Sn, posn
        print(f"{iid}: oracle_cut0={oc0} port_cut0(base-pred)={base_cut}{base_i} "
              f"actual-port-cut0=?")
        for h in arm_hits[:4]:
            print(f"    arm take#{h[0]} mlen={h[1]} {h[2]} cutpos={h[3]} "
                  f"{'== ORACLE' if h[3] == oc0 else ''}")
        sys.stdout.flush()
