#!/usr/bin/env python3
"""run_supp2.py — crossover, first-match, pos-sweep, rep-seed, short-scan.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_grid2 as R
from cell_builder import build_cell, plant_equalities, mlen
from gen_contested import lcg_fill
import json

HERE = os.path.dirname(os.path.abspath(__file__))

def crossover():
    # far-longer vs near-short: find flip point. Ln<=dn (P fresh).
    for (Ln, Lf) in [(9,20),(9,24),(9,28),(9,32),(12,20),(12,24),(12,28),(12,32)]:
        b, m = R.build_tradeoff_cell(300, 200, 16, Ln, 48, Lf)
        R.do_cell(f"s3-cross-n16x{Ln}-f48x{Lf}", b, 200, [16, 48], f"{Ln}v{Lf}", "supp2-cross", m, 0x1234)
    for (Ln, Lf) in [(12,24),(12,28),(12,32)]:
        b, m = R.build_tradeoff_cell(300, 200, 20, Ln, 60, Lf)
        R.do_cell(f"s3-cross-n20x{Ln}-f60x{Lf}", b, 200, [20, 60], f"{Ln}v{Lf}", "supp2-cross", m, 0x1234)

def firstmatch_clean():
    # P=d1+1: no Q-matches possible (Q1=1, no valid long distances), recent=[1,1,1,1] at P.
    for (d1, d2, L) in [(12,40,12),(16,48,12),(20,60,12),(12,40,9),(16,48,16)]:
        P = d1 + 1
        b, m = build_cell(300, P, [d1, d2], L)
        R.do_cell(f"s3-first-d{d1}-{d2}-L{L}-P{P}", b, P, [d1, d2], L, "supp2-first", m, 0x1234)

def firstmatch_periodic():
    # N=8000 P=5000 sweep (first-match regime, periodic spans)
    for (d1, d2) in [(4,20),(8,40)]:
        for L in [9,12,16,20,24,28,32]:
            b, m = build_cell(8000, 5000, [d1, d2], L)
            R.do_cell(f"s3-fm5000-d{d1}-{d2}-L{L:02d}", b, 5000, [d1, d2], L, "supp2-fm", m, 0x1234)

def possweep():
    # identical 300B contest block at different offsets in N=8000. Local bytes identical.
    for (d1, d2, L) in [(12,40,12),(4,20,12)]:
        base, m0 = build_cell(300, 200, [d1, d2], L)
        for off in [0, 1000, 2000, 4000]:
            big = bytearray(lcg_fill(8000, 0x777))
            big[off:off+300] = bytes(base[0:300])
            P = off + 200
            # meta: shift spans
            shift = off
            meta = {"helpers": [(h+shift, dh, Lh) for (h, dh, Lh) in m0["helpers"]],
                    "contest_span": [c+shift for c in m0["contest_span"]]}
            R.do_cell(f"s3-pos{off}-d{d1}-{d2}-L{L}", big, P, [d1, d2], L, "supp2-pos", meta, 0x1234)

def repseed():
    # seed recent[0] via match ending exactly at P (Qs+Ls=P), then contest (12,40)L12.
    # seed d=40 (far->rep0) / d=12 (near->rep0) / d=28 (irrelevant, control).
    for dseed in [40, 12, 28]:
        # contest at P=200; seed at Qs=188 Ls=12 ends 200. But Qs=188 == near-copy start (contest span starts 160)!
        # Seed would overwrite contest bytes. Move contest: P=240, seed Qs=228 Ls=12 ends 240.
        # Contest span [200,253). Seed span [Qs-dseed, Qs+Ls): dseed=40: [188,240) OVERLAPS contest span [200,253)!
        # Seed source must avoid contest span: Qs-dseed >= ... Qs=228, dseed=40 -> source 188..199, contest starts 200. OK disjoint!
        # dseed=12: source 216..227 INSIDE contest span [200,253). BAD. Use different Qs per dseed:
        # general: Qs = P-12 (ends at P), source Qs-dseed..Qs-dseed+11 must avoid [P-40, P+13).
        # dseed=40: source [P-52,P-41), contest [P-40,...). Disjoint ✓.
        # dseed=12: source [P-24,P-13) inside contest [P-40,P+13). BAD -> shift seed: Qs2 = P-28, Ls=12 ends P-16, gap 16 lits. Recent still [12] if no matches in gap (filler random ✓, but gap overlaps contest span [P-40,P+13)? Gap [P-16,P) inside span! Gap bytes = contest equalities (near copy tail?) P-16..P-1: near copy [P-12,P) covers P-12..P-1. Gap has pattern bytes -> matches in gap? At Q in gap: d? e.g. Q=P-12 (near start): d28 len12 -> MATCHES (single). Recent becomes [28], not [12]! Seed evicted. Hmm.
        # Alternative for dseed=12: seed BEFORE contest span entirely: Qs+Ls <= P-40 (span start), then contest's own Q1 (d28) still fires at P-12 -> recent [28] at P. Seed evicted anyway by Q1!
        # Q1 (near start, single d28) ALWAYS fires (len12) right before P (ends at P). So recent at P ALWAYS [28,...] in clean construction. To seed different recent, must KILL Q1: make Q1's match shorter than 9? Q1 d28 len = Ln (shared pattern). If Ln<9... but contest needs Ln>=9 at P. Ln is same pattern (near copy == current over Ln). Q1 len = Ln >= 9. Always fires. FUNDAMENTAL: clean construction always has Q1->recent[d2-d1].
        # Workaround: place seed AFTER Q1 but BEFORE P? Gap between Q1+Ln=P (adjacent, no room). No room. 
        # Alternative: seed recent via REP-propagating Q1? Q1 winner d28 new. No.
        # PRAGMATIC: accept natural [28] and instead test rep directly in FIRST-match regime (no Q1): P=d1+1 cells have no Q1.
        # Seed before P in first-regime: P=13 (12,40): seed Qs=1? Ls=12 ends 13=P. Qs=1: source 1-40<0 invalid for dseed=40. dseed must be <= Qs. Qs=1: only d=1. Useless.
        # First-regime + seed needs bigger P with no Q1: impossible (Q1=P-d1>=1 always has d(d2-d1) len Ln... unless d2-d1 > Q1 (invalid)! Q1=P-d1, seed-dist d2-d1=28 valid iff 28<=Q1 iff P>=d1+28. For P=d1+1: Q1=1 <28 invalid ✓ no Q1 (that's why first-regime works). Seed at Qs with Qs+Ls=P, dseed<=Qs: want dseed=40: Qs>=40, P=Qs+Ls>=52. But P>=52 > d1+1=13 -> Q1=P-12>=40: d28 valid (>=1... 28<=Q1? Q1>=40 ✓) -> Q1 fires. CONFLICT: seeding far needs big P, big P enables Q1.
        # RESOLUTION: kill Q1 by capping ITS length <9 while keeping P's contest >=9: Q1 (near start) sees d28 with len = overlap(near-copy, far-copy alignment) — Q1 len = Ln always (full near copy == far copy). Unless... make near copy != far copy beyond 8 bytes, but both == current over L? current==near over Ln AND current==far over Lf, with near==far only over first 8? current[0:8]==near[0:8]==far[0:8]; current[8:L]==near[8:L]; far[8:L] must == current[8:L] too (contest needs far len Lf>=9 at P: s[P:P+Lf]==s[P-40:P-40+Lf]). So far[8:Lf]==current[8:Lf]==near[8:...]. near==far over L. Q1 len L. UNAVOIDABLE. Q1 always len Ln.
        # => rep-seed experiment as designed is infeasible in clean window. REDESIGN: seed recent[0]=X where X matches at P as REP ALTERNATIVE to new-new contest: irrelevant — recent is [28] naturally; at P, rep28 = s[P-28:P-28+L] vs s[P:P+L]: P-28..: filler (before near copy? P-28 < P-12 ✓ filler) -> rep28 len 0 at P. So rep slots never compete at P in clean construction (recent=[28,..] + older). To make rep compete, need recent[d] with d in ties@P (d1/d2). Only via prior d1/d2 match. Prior d1/d2 matches before P: Q1 is d28 (not d1/d2). Helpers after P. Filler none. => rep NEVER competes in clean construction. The rep-vs-new question must be tested in PERIODIC regime (where d1 recurs: e.g. (8,40) cells showed rep1/rep0 d8 wins at P! L16: rep1 d8; L30/31: rep0 d8). THERE rep won (distance 8 == d1). So rep-vs-new evidence EXISTS in phase A: when d1 is recent (via earlier periodic matches), encoder uses rep (cheaper) for same distance. No separate seed needed. SKIP repseed, cite A-cells.
        pass
    # (documented infeasible; rep evidence from periodic A-cells instead)
    print("repseed: infeasible in clean window (Q1 always sets recent[d2-d1]); rep evidence via periodic A-cells")

def short_scan():
    for d in [1, 2, 3, 4, 5, 6, 7, 8, 12, 16, 24, 32]:
        Ls = [L for L in [2, 3, 4, 5, 6, 7, 8, 9, 10] if L <= d]
        if d >= 9:
            Ls += [12, 16]
        for L in Ls:
            b, m = build_cell(300, 200, [d], L)
            R.do_cell(f"s3-short-d{d:02d}-L{L:02d}", b, 200, [d], L, "supp2-short", m, 0x1234)

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "cross"): crossover()
    if which in ("all", "first"): firstmatch_clean()
    if which in ("all", "fm"): firstmatch_periodic()
    if which in ("all", "pos"): possweep()
    if which in ("all", "rep"): repseed()
    if which in ("all", "short"): short_scan()
    json.dump(R.results, open(os.path.join(HERE, f"results2_supp2_{which}.json"), "w"), indent=1)
    for r in R.results:
        print(f"{r['cell']} enc={r.get('enc_len')} {r.get('accept')} rt={r.get('roundtrip')} "
              f"solved={r.get('solved')} winner={r.get('winner_at_P')} ties9={r.get('ties_at_9')}")
    R.RAWLOG.close()
