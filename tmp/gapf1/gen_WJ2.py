#!/usr/bin/env python3
"""F1 generator WJ2: bx2/bx3/s6b/s5b/s7b/code/WE-a2/WF-b2/WH-a-redo. Own code."""
import os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f1_common import *
from gen_A_D import build_wc, build_order, try_build, save, OUT
from gen_WJ import check_global_clean

def build_backext_deep2(k, seed=0):
    # A=[32,52); M0 @p=72 len12 dist40; runway k<=24; cap positive.
    n = 160; b = ramp(n, seed)
    p, L0, D0 = 72, 12, 40
    assert p - k - 1 >= 0 and p - D0 - k - 1 >= 0, f"k={k} cap oob"
    plant(b, p, D0, L0)
    for j in range(1, k + 1):
        b[p - j] = b[p - D0 - j]
    force_neq(b, p - k - 1, p - D0 - k - 1)
    cap_after(b, p, D0, L0)
    r = longest_at(b, p)
    assert r and r[0] == (D0, L0), f"k={k}: at-p {r[:3]}"
    ext = 0
    while ext < 30 and b[p - 1 - ext] == b[p - D0 - 1 - ext]: ext += 1
    assert ext == k, f"k={k} runway got {ext}"
    return b, {"p": p, "L0": L0, "D0": D0, "k": k, "seed": seed}

def build_bx3(k, seed=0):
    # S0@100 (60,11); M0 (40,12)@170 + runway k; M1 (60,23)@171. Tests take-immediately.
    D1, D0, ps, p, L0, L1 = 60, 40, 100, 170, 12, 23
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
    assert r0 and r0[0] == (D0, L0), f"bx3 k={k}: at-p {r0[:4]}"
    r1 = longest_at(b, p + 1)
    assert (D1, L1) in r1[:3] and r1[0][1] == L1, f"bx3 k={k}: at-p+1 {r1[:4]}"
    ext = 0
    while ext < 14 and b[p - 1 - ext] == b[p - D0 - 1 - ext]: ext += 1
    assert ext == k, f"bx3 k={k} runway {ext}"
    return b, {"p": p, "k": k, "L1": L1, "seed": seed}

def build_wc120(which, L0, delta, seed=0):
    import gen_A_D as A
    # D0=120 aligned geometry: side@(q-60) becomes (60,ov) rep0, preserving recents.
    # S0@98 (NOT 100): gap [109,111) kills the dist60 shadow (S0[10]+M1src mirroring M0+1).
    Drep, D0, ps, p = 60, 120, 98, 170
    Lc = L0 + delta
    q = p + 1 if which == '+1' else p + 2
    Dc = Drep
    n = q + Lc + 16
    if n < p + L0 + 16: n = p + L0 + 16
    b = ramp(n, seed)
    setup_match(b, ps, Drep, 11)
    plant(b, p, D0, L0)
    cap_before(b, p, D0)
    ok = plant_challenger(b, p, L0, q, Lc, Dc)
    assert ok, "challenger infeasible"
    cap_after(b, q, Dc, Lc)
    r0 = longest_at(b, p)
    assert r0 and r0[0] == (D0, L0), f"wc120 {which} d={delta}: at-p {r0[:4]}"
    rq = longest_at(b, q)
    assert (Dc, Lc) in rq[:3] and rq[0][1] == Lc, f"wc120: at-q {rq[:4]}"
    m = {"p": p, "q": q, "L0": L0, "D0": D0, "Dc": Dc, "Lc": Lc,
         "delta": delta, "which": which, "direction": 'rep-vs-fresh', "seed": seed,
         "setup": True, "ps": ps}
    # global clean: S0 + aligned side (60,ov) + M0 + M1
    intended = [(ps, 60, 11), (p, D0, L0), (q, Dc, Lc)]
    src_head = q - Dc
    r = longest_at(b, src_head)
    if r and r[0][1] >= 9:
        intended.append((src_head, r[0][0], r[0][1]))
    # side may be len8/7 (taken but <9): add if >=7 (known floor <=7)
    elif r and r[0][1] >= 7:
        intended.append((src_head, r[0][0], r[0][1]))
    # use thr=7 clean check (floor unknown below 7; flag stragglers >=7)
    n_ = len(b)
    for pp in range(n_):
        for (d, L) in longest_at(b, pp, min_len=7):
            okk = any(d == di and pi <= pp < pi + Li and L <= Li - (pp - pi)
                      for (pi, di, Li) in intended)
            if not okk:
                raise AssertionError(f"unintended ({d},{L})@{pp}")
    return b, m

def build_decoy_late(ndecoy, seed=0):
    # S0@100 (60,11); M0 (150,16)@170; M1 (60,22)@171; late decoys @135/145/155.
    D1, D0, ps, p, L0, L1 = 60, 150, 100, 170, 16, 22
    n = p + 1 + L1 + 64
    b = ramp(n, seed)
    setup_match(b, ps, D1, 11)
    plant(b, p, D0, L0)
    cap_before(b, p, D0)
    assert plant_challenger(b, p, L0, p + 1, L1, D1)
    cap_after(b, p + 1, D1, L1)
    prefix8 = bytes(b[p + 1:p + 9])
    for sPos in [135, 145, 155][:ndecoy]:
        for i in range(8): b[sPos + i] = prefix8[i]
    r0 = longest_at(b, p)
    assert r0 and r0[0] == (D0, L0), f"decoyl{ndecoy}: at-p {r0[:4]}"
    r1 = longest_at(b, p + 1)
    assert (D1, L1) in r1[:4] and r1[0][1] == L1, f"decoyl: at-p+1 {r1[:4]}"
    return b, {"p": p, "L0": L0, "L1": L1, "ndecoy": ndecoy, "seed": seed}

def lcg_fill(n, seed):
    out = bytearray(n)
    x = (seed + 1) & 0x7fffffff or 1
    for i in range(n):
        x = (1103515245 * x + 12345) & 0x7fffffff
        out[i] = ((x >> 16) % 251) + 1
    return out

def build_slot_lcg(slot, seed=0):
    D = [40, 80, 60, 70]
    pss = [60, 110, 160, 210]
    p = 300; n = p + 32
    b = lcg_fill(n, seed)
    for ps, dd in zip(pss, D):
        setup_match(b, ps, dd, 11)
    target = D[3 - slot]
    for dd in D:
        if b[p] == b[p - dd]:
            b[p - dd] = b[p] ^ 0xFF
    b[p] = b[p - target]; b[p + 1] = b[p + 1 - target]
    for dd in D:
        if dd == target: continue
        if b[p] == b[p - dd]:
            b[p - dd] = b[p] ^ 0xFF
    force_neq(b, p + 2, p + 2 - target)
    r = longest_at(b, p, min_len=2)
    have = {(d, L) for (d, L) in r[:8]}
    assert (target, 2) in have, f"slot{slot}: target missing {r[:6]}"
    for dd in D:
        if dd == target: continue
        assert not any(d == dd and L >= 2 for (d, L) in r), f"slot{slot}: rival {dd} alive"
    fr = [x for x in longest_at(b, p) if x[0] not in D and x[1] >= 9]
    assert not fr, f"slot{slot}: fresh noise {fr}"
    # global: no period-251 self-match at 251
    r251 = longest_at(b, 251)
    assert not r251 or r251[0][1] < 9, f"slot{slot}: period ghost {r251[:2]}"
    return b, {"p": p, "slot": slot, "target": target, "seed": seed}

def build_size2046():
    from gen_E_H import build_size
    return build_size(2046)

def main():
    man = []
    for i, k in enumerate([12, 16, 20, 24]):
        cell = f"F1-K{i+1:02d}"
        b, m = try_build(build_backext_deep2, k, cell=cell)
        m["wave"] = "WJ-bx2"; m["pred"] = "EXT-full?"
        man.append(save(cell, b, m))
    for i, k in enumerate([5, 2]):
        cell = f"F1-K{i+5:02d}"
        b, m = try_build(build_bx3, k, cell=cell)
        m["wave"] = "WJ-bx3"; m["pred"] = "TAKE-extended(skip? Elm)"
        man.append(save(cell, b, m))
    for i, d in enumerate([0, 1, 2]):
        cell = f"F1-K{i+7:02d}"
        b, m = try_build(build_wc, '+1', 16, d, 'new-vs-new', cell=cell)
        m["wave"] = "WJ-s6b"; m["pred"] = "TAKE" if d < 2 else "LAZY+1"
        man.append(save(cell, b, m))
    for i, d in enumerate([0, 1, 2, 3, 4, 5, 6]):
        cell = f"F1-K{i+10:02d}"
        b, m = try_build(build_wc120, '+1', 9, d, cell=cell)
        m["wave"] = "WJ-s5b"; m["pred"] = "TAKE" if d < 1 else "LAZY+1"
        man.append(save(cell, b, m))
    for i, d in enumerate([1, 2, 3, 4, 6, 8, 9, 10]):
        cell = f"F1-K{i+17:02d}"
        b, m = try_build(build_wc120, '+2', 9, d, cell=cell)
        m["wave"] = "WJ-s7b"; m["pred"] = "record"
        man.append(save(cell, b, m))
    for i, (rl, fl, df, pr, kind) in enumerate([
            (14, 14, 100, "rep-REP?", "tie-early"),
            (14, 14, 20, "fresh-NEW?", "tie-late"),
            (14, 10, 100, "rep-?", "rep-longer")]):
        cell = f"F1-K{i+25:02d}"
        b, m = try_build(build_order, rl, fl, cell=cell, L0=3, Df=df)
        m["wave"] = "WJ-code"; m["pred"] = pr; m["kind"] = kind
        # assert sides dead (len2)
        man.append(save(cell, b, m))
    for i, nd in enumerate([0, 1, 2, 3]):
        cell = f"F1-K{i+28:02d}"
        b, m = try_build(build_decoy_late, nd, cell=cell)
        m["wave"] = "WE-a2"; m["pred"] = "LAZYboth" if nd == 0 else "L5TAKE/L9LAZY"
        man.append(save(cell, b, m))
    _bt, _mt = build_size2046()
    man.append(save("F1-K32", _bt, dict(_mt, wave="WF-b2", pred="step@2046?", nosuffix=True)))
    for s in range(4):
        cell = f"F1-K{33+s:02d}"
        b, m = try_build(build_slot_lcg, s, cell=cell)
        m["wave"] = "WH-a2"; m["pred"] = "take@E01" if s == 0 else "notake@E01"
        man.append(save(cell, b, m))
    json.dump(man, open(os.path.join(OUT, "manifest_WJ2.json"), 'w'), indent=1)
    print(f"wrote {len(man)} entries WJ2")

if __name__ == "__main__":
    main()
