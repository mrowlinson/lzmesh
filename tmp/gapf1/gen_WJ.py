#!/usr/bin/env python3
"""F1 generator WJ: clean follow-ups. Own code.
WJ-bx backext proper-cap k=8,9,10; WJ-s6 step6 edge d=-1,0,+1 (L0=20);
WJ-s5 clean rep0@+1 d=0..6 (L0=9); WJ-s7 clean rep0@+2 d=4,6,8,9,10 (L0=9);
WJ-ord recency pair + fresh-only controls; WJ-nvn clean new-vs-new d=4,8."""
import os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f1_common import *
from gen_A_D import build_wc, build_order, try_build, save, OUT

def check_global_clean(buf, intended, thr=9):
    """intended: list of (pos, dist, len). Every >=thr match must be tail-family
    of an intended match (same dist, within [pos,pos+len), len <= remaining)."""
    n = len(buf)
    for p in range(n):
        for (d, L) in longest_at(buf, p, min_len=thr):
            ok = False
            for (pi, di, Li) in intended:
                if d == di and pi <= p < pi + Li and L <= Li - (p - pi):
                    ok = True; break
            if not ok:
                raise AssertionError(f"unintended ({d},{L})@{p} intended={intended}")

def build_backext_deep(k, seed=0):
    # anchor A=[16,36); M0 @p=56 len12 dist40; runway k; cap all-positive for k<=10.
    n = 144; b = ramp(n, seed)
    p, L0, D0 = 56, 12, 40
    plant(b, p, D0, L0)
    for j in range(1, k + 1):
        b[p - j] = b[p - D0 - j]
    assert p - k - 1 >= 0 and p - D0 - k - 1 >= 0
    force_neq(b, p - k - 1, p - D0 - k - 1)
    cap_after(b, p, D0, L0)
    r = longest_at(b, p)
    assert r and r[0] == (D0, L0), f"k={k}: at-p {r[:3]}"
    ext = 0
    while ext < 14 and b[p - 1 - ext] == b[p - D0 - 1 - ext]: ext += 1
    assert ext == k, f"k={k} runway got {ext}"
    return b, {"p": p, "L0": L0, "D0": D0, "k": k, "seed": seed}

def build_wc_clean(which, L0, delta, direction, seed=0, DcNew=130):
    b, m = build_wc(which, L0, delta, direction, seed=seed, DcNew=DcNew)
    # intended: S0@(100,60,11) if setup, M0, challenger, + known side if >=9
    intended = [(m["p"], m["D0"], L0), (m["q"], m["Dc"], m["Lc"])]
    if m.get("setup"):
        intended.append((m.get("ps", 100), 60, 11))
    # side match at challenger-src head (mirrors M0tail): dist dynamic
    src_head = m["q"] - m["Dc"]
    r = longest_at(b, src_head)
    if r and r[0][1] >= 9:
        intended.append((src_head, r[0][0], r[0][1]))
    check_global_clean(b, intended)
    # quiet neighbors: +1/+2 (whichever not challenger) must be < Lc
    return b, m

def main():
    man = []
    # WJ-bx k=8,9,10
    for i, k in enumerate([8, 9, 10]):
        cell = f"F1-J{1+i:02d}"
        b, m = try_build(build_backext_deep, k, cell=cell)
        m["wave"] = "WJ-bx"; m["pred"] = "CAP-7" if True else "?"
        man.append(save(cell, b, m))
    # WJ-s6 d=-1,0,+1 (L0=20 rep1/step6)
    for i, d in enumerate([-1, 0, 1]):
        cell = f"F1-J{4+i:02d}"
        b, m = try_build(build_wc_clean, '+1', 20, d, 'rep-vs-fresh', cell=cell)
        m["wave"] = "WJ-s6"; m["pred"] = "TAKE" if d < 0 else "LAZY+1"
        man.append(save(cell, b, m))
    # WJ-s5 L0=9 rep0 d=0..6
    for i, d in enumerate([0, 1, 2, 3, 4, 5, 6]):
        cell = f"F1-J{7+i:02d}"
        b, m = try_build(build_wc_clean, '+1', 9, d, 'rep-vs-fresh', cell=cell)
        m["wave"] = "WJ-s5"; m["pred"] = "TAKE" if d < 4 else "LAZY+1"
        # assert clean rep0: no side >=9
        r = longest_at(b, 111)
        assert not r or r[0][1] < 9, f"s5 d={d}: side alive {r[:2]}"
        man.append(save(cell, b, m))
    # WJ-s7 L0=9 +2rep0 d=4,6,8,9,10
    for i, d in enumerate([4, 6, 8, 9, 10]):
        cell = f"F1-J{14+i:02d}"
        b, m = try_build(build_wc_clean, '+2', 9, d, 'rep-vs-fresh', cell=cell)
        m["wave"] = "WJ-s7"; m["pred"] = "TAKE" if d < 8 else "LAZY+2"
        r = longest_at(b, 112)
        assert not r or r[0][1] < 9, f"s7 d={d}: side alive {r[:2]}"
        man.append(save(cell, b, m))
    # WJ-ord: rep0(60,14) vs fresh(14) early-130 / late-20 + fresh-only controls
    b, m = try_build(build_order, 14, 14, cell="F1-J19", L0=9, Df=120)
    m["wave"] = "WJ-ord"; m["pred"] = "rep-wins?"; m["kind"] = "early"
    man.append(save("F1-J19", b, m))
    b, m = try_build(build_order, 14, 14, cell="F1-J20", L0=9, Df=20)
    m["wave"] = "WJ-ord"; m["pred"] = "fresh-wins-if-probe?"; m["kind"] = "late"
    man.append(save("F1-J20", b, m))
    b, m = try_build(build_wc_clean, '+1', 9, 5, 'new-vs-new', cell="F1-J21", DcNew=130)
    m["wave"] = "WJ-ord"; m["pred"] = "LAZY+1-fresh"; m["kind"] = "early-only"
    man.append(save("F1-J21", b, m))
    b, m = try_build(build_wc_clean, '+1', 9, 5, 'new-vs-new', cell="F1-J22", DcNew=20)
    m["wave"] = "WJ-ord"; m["pred"] = "LAZY+1-fresh"; m["kind"] = "late-only"
    man.append(save("F1-J22", b, m))
    # WJ-nvn clean new-vs-new d=4,8 (L0=16)
    for i, d in enumerate([4, 8]):
        cell = f"F1-J{23+i:02d}"
        b, m = try_build(build_wc_clean, '+1', 16, d, 'new-vs-new', cell=cell)
        m["wave"] = "WJ-nvn"; m["pred"] = "LAZY+1"
        man.append(save(cell, b, m))
    json.dump(man, open(os.path.join(OUT, "manifest_WJ.json"), 'w'), indent=1)
    print(f"wrote {len(man)} entries WJ")

if __name__ == "__main__":
    main()
