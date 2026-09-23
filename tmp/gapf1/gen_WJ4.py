#!/usr/bin/env python3
"""F1 WJ4 final: s5-neg-2/-3, s5d-L03, bx3-redo(D0=150) k=5,2,0. Own code."""
import os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f1_common import *
from gen_A_D import try_build, save, OUT
from gen_WJ2 import build_wc120

def build_s5neg(Lc, seed=0):
    # L0=9 M0(120,9)@170; M1 (60,Lc)@171 with Lc<ov=8 via post-hoc src cap.
    L0, D0, Dc, ps, p, q = 9, 120, 60, 98, 170, 171
    assert Lc < 8
    # build full then cap: use wc120 Δ=+1 (Lc=10) geometry then shorten? No: custom.
    n = q + 10 + 16
    b = ramp(n, seed)
    setup_match(b, ps, 60, 11)
    plant(b, p, D0, L0)
    cap_before(b, p, D0)
    assert plant_challenger(b, p, L0, q, 10, Dc)  # full overlap first
    # cap M1 at Lc: break M1src[Lc] (region[q+Lc] vs src[q+Lc-Dc])
    b[q + Lc - Dc] = b[q + Lc] ^ 0xFF
    if b[q + Lc - Dc] == b[q + Lc]:
        b[q + Lc - Dc] ^= 0x01
    cap_after(b, q, Dc, Lc)  # ensure end-cap too (region beyond)
    # NOTE cap_after forces region[q+Lc] != src[q+Lc-Dc]; but region[q+Lc] is M0tail/fixed?
    # q+Lc < p+L0 (inside overlap) for Lc<8: region[q+Lc] = M0 byte (fixed). cap_after may FLIP IT (breaking M0!).
    # Instead rely on src-cap only; verify M0 intact + M1==Lc.
    r0 = longest_at(b, p)
    assert r0 and r0[0] == (D0, L0), f"s5neg Lc={Lc}: at-p {r0[:4]}"
    rq = longest_at(b, q)
    assert (Dc, Lc) in rq[:4] and rq[0][1] == Lc, f"s5neg Lc={Lc}: at-q {rq[:4]}"
    return b, {"p": p, "q": q, "L0": L0, "Lc": Lc, "delta": Lc - L0, "seed": seed,
               "setup": True, "ps": ps}

def build_bx3b(k, seed=0):
    # S0@100 (60,11); M0 (150,12)@170 + runway k (src [20-k,20)); M1 (60,23)@171.
    D1, D0, ps, p, L0, L1 = 60, 150, 100, 170, 12, 23
    n = p + 1 + L1 + 16
    b = ramp(n, seed)
    setup_match(b, ps, D1, 11)
    plant(b, p, D0, L0)
    for j in range(1, k + 1):
        b[p - j] = b[p - D0 - j]
    force_neq(b, p - k - 1, p - D0 - k - 1)
    assert plant_challenger(b, p, L0, p + 1, L1, D1)
    cap_after(b, p + 1, D1, L1)
    r0 = longest_at(b, p)
    assert r0 and r0[0] == (D0, L0), f"bx3b k={k}: at-p {r0[:4]}"
    r1 = longest_at(b, p + 1)
    assert (D1, L1) in r1[:3] and r1[0][1] == L1, f"bx3b k={k}: at-p+1 {r1[:4]}"
    if k:
        ext = 0
        while ext < 14 and b[p - 1 - ext] == b[p - D0 - 1 - ext]: ext += 1
        assert ext == k, f"bx3b k={k} runway {ext}"
    return b, {"p": p, "k": k, "L1": L1, "seed": seed}

def main():
    man = []
    # s5neg DROPPED: M1 < L0-1 untestable (M0-tail len L0-1 shadows shorter +1; verified
    # at gen: at-q (120,8) > (60,7)). rep0 floor testable to Δ=-1 only (L01 LAZY ✓).
    b, m = try_build(build_wc120, '+1', 3, 3, cell="F1-M03")
    m["wave"] = "WJ-s5d"; m["pred"] = "NEW?(T=4)/REP?(rival-gate)"
    man.append(save("F1-M03", b, m))
    for i, k in enumerate([5, 2, 0]):
        cell = f"F1-M{i+4:02d}"
        b, m = try_build(build_bx3b, k, cell=cell)
        m["wave"] = "WJ-bx3b"; m["pred"] = "LAZY+1" if k == 0 else "TAKE-extended"
        man.append(save(cell, b, m))
    json.dump(man, open(os.path.join(OUT, "manifest_WJ4.json"), 'w'), indent=1)
    print(f"wrote {len(man)} entries WJ4")

if __name__ == "__main__":
    main()
