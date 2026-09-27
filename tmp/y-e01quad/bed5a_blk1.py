#!/usr/bin/env python3
"""y-e01quad bed5a: blk1 spend walk on ORACLE takes (shrunk sea-holder).

For each quad cell: walk oracle blk1 takes from cut0 (S=0,pos=cut0,blk=1);
at each take-end report Cb_new/remain/M-cap; mark oracle cut1 decision.
Goal: what suppresses seacut at s04-blk1 (flush@48907) vs s07/s12/s13-blk1
(midsea@49013/48979/49014)?
"""
import subprocess, sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/port/tests/battery")
sys.path.insert(0, R + "/tmp/hint-um1")
from battery import corpus_for_seed
from u_mb import mb_takes, split

ORACLE = R + "/tmp/portrepo/oracle_probe"
B1, M1, SPLITMIN = 32768, 32774, 9
QUAD = {(4, 100000, "alphabet"), (7, 65535, "alphabet"),
        (12, 65536, "alphabet"), (13, 65535, "alphabet")}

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

for seed in (4, 7, 12, 13):
    for iid, data in corpus_for_seed(seed, "full"):
        parts = iid.split("-")
        if len(parts) != 3 or "p" in parts[1]:
            continue
        if (int(parts[0][1:]), int(parts[1][1:]), parts[2]) not in QUAD:
            continue
        n = len(data)
        ob = enc(ORACLE, "e01", data)
        to, _ = mb_takes(encbytes=ob)
        cuts = comp_cuts(ob)
        cut0, cut1 = cuts[0], cuts[1]
        # oracle blk1 takes: blk tag 1, M<cut1... plus filler at cut1 (blk1)
        # sea-holder: first take with M>=cut0 (its run spans cut0)
        t1 = [(M, r, l, isn) for (M, r, l, d, isn, sl, b) in to
              if M > cut0 and M <= cut1]
        # shrink sea-holder run: run' = M - cut0
        M0, r0, l0, isn0 = t1[0]
        assert M0 >= cut0
        shrunk = [(M0 - cut0, l0, isn0)] + [(r, l, isn) for (M, r, l, isn)
                                            in t1[1:]]
        costs = [1 + tok_esc(r, l, isn) + r + (5 if isn else 0)
                 for (r, l, isn) in shrunk]
        S, pos = 0, cut0
        # filler at cut1?
        fill = [t for t in to if t[0] == cut1 and t[6] == 1]
        print(f"=== {iid} cut0={cut0} cut1={cut1} "
              f"ocls1={'midsea' if fill else 'flush'} nt1={len(shrunk)}")
        for i, (run, ml, isn) in enumerate(shrunk):
            Sn = S + costs[i]
            posn = pos + run + ml
            if posn > cut1 + 2000:
                break
            tag = ""
            if i + 1 < len(shrunk):
                run1, ml1, isn1 = shrunk[i + 1]
                Cb_new = Sn  # blk1: no -1
                rem1 = B1 - Cb_new
                cn = costs[i + 1]
                mcap = Sn + cn > M1
                cross = (Cb_new < B1 and rem1 < run1
                         and rem1 >= SPLITMIN)
                if posn == cut1:
                    tag = f"<== CUT1 take-end (Cb={Cb_new} rem=N/A mcap={mcap})"
                elif cross and posn + rem1 == cut1:
                    tag = (f"<== CUT1 midsea (Cb={Cb_new} remain={rem1} "
                           f"run1={run1} ml1={ml1} isn1={isn1} mcap={mcap})")
                elif cross or mcap:
                    tag = (f"(Cb={Cb_new} rem1={rem1} run1={run1} ml1={ml1} "
                           f"cross={cross} mcap={mcap})")
            if tag:
                print(f"  take#{i} end={posn} run={run} ml={ml} isn={isn} {tag}")
            S, pos = Sn, posn
        print(f"  dbg: walk-end pos={pos} S={S} nt1={len(shrunk)} "
              f"lastM={t1[-1][0]} lastMml={t1[-1][0] + t1[-1][2]}")
        sys.stdout.flush()
