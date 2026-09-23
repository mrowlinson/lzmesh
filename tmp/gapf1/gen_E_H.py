#!/usr/bin/env python3
"""F1 generator part 2: WE L9/E01/ladder, WF gap/size/tie, WG L5sub/plen2/s3/T3, WH slot/+3B/min9."""
import os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f1_common import *
from gen_A_D import build_wc, build_long, try_build, save, OUT

# ---------- WE-a: decoys ----------
def build_decoy(ndecoy, placement='earlier', seed=0):
    # base: S0 D1=60 @80; M0 fresh len16 dist100 @p=170; M1 +1 len22 dist60.
    # decoys: copies of M1's first 8B at dists [45,75,95][:ndecoy] (earlier: sources before p;
    # 'after': planted after M1 region as extra occurrences).
    D1, D0, ps, p, L0, L1 = 60, 150, 100, 170, 16, 22
    n = p + 1 + L1 + 64
    b = ramp(n, seed)
    setup_match(b, ps, D1, 11)
    plant(b, p, D0, L0)
    cap_before(b, p, D0)
    assert plant_challenger(b, p, L0, p + 1, L1, D1)
    cap_after(b, p + 1, D1, L1)
    prefix8 = bytes(b[p + 1:p + 9])
    if placement == 'earlier':
        # plant decoy copies at positions whose distance from (p+1) differs from 60:
        # decoy occurrence ending right before p+1's source? Simplest: overwrite 8B windows
        # at fixed spots with prefix8 (these become hash-chain rivals).
        spots = [56, 68, 80][:ndecoy]
        for s in spots:
            for i in range(8): b[s + i] = prefix8[i]
    else:
        spots = [p + 1 + L1 + 8, p + 1 + L1 + 24, p + 1 + L1 + 40][:ndecoy]
        for s in spots:
            for i in range(8): b[s + i] = prefix8[i]
    # verify M0/M1 still intended (decoys at 100..148 may overlap M0 source [70..86]? 100+ ok;
    # decoy at 100..108 vs M1 source [111..133]? no overlap. M0 source [70..86] untouched.)
    r0 = longest_at(b, p)
    assert r0 and r0[0] == (D0, L0), f"decoy{ndecoy}{placement}: at-p {r0[:4]}"
    r1 = longest_at(b, p + 1)
    assert (D1, L1) in r1[:4] and r1[0][1] == L1, f"decoy: at-p+1 {r1[:4]}"
    return b, {"p": p, "L0": L0, "L1": L1, "ndecoy": ndecoy, "placement": placement, "seed": seed}

# ---------- WE-b: E01 pair ----------
def build_e01pair(kill=False, seed=0):
    # S0 D=60 @80; M0 fresh len12 dist100 @p=170; M1 +1 rep len20 dist60.
    D1, D0, ps, p, L0, L1 = 60, 150, 100, 170, 12, 20
    n = p + 1 + L1 + 16
    b = ramp(n, seed)
    setup_match(b, ps, D1, 11)
    plant(b, p, D0, L0)
    cap_before(b, p, D0)
    assert plant_challenger(b, p, L0, p + 1, L1, D1)
    cap_after(b, p + 1, D1, L1)
    if kill:
        # 1B flip killing M1: break first byte of M1 region
        b[p + 1] = b[p + 1 - D1] ^ 0xFF
        if b[p + 1] == b[p + 1 - D1]: b[p + 1] ^= 0x01
    r0 = longest_at(b, p)
    if not kill:
        assert r0 and r0[0] == (D0, L0), f"e01pair: at-p {r0[:4]}"
        r1 = longest_at(b, p + 1)
        assert (D1, L1) in r1[:4], f"e01pair: at-p+1 {r1[:4]}"
    return b, {"p": p, "kill": kill, "seed": seed}

# ---------- WE-c: ladders ----------
def build_ladder(L, seed=0):
    # single fresh match len L dist40 at p=48, no competition. levels sweep observes take threshold.
    n = 128; b = ramp(n, seed)
    p, D0 = 48, 40
    plant(b, p, D0, L)
    cap_after(b, p, D0, L)
    cap_before(b, p, D0)
    r = longest_at(b, p)
    assert r and r[0] == (D0, L), f"ladder L={L}: {r[:3]}"
    return b, {"p": p, "L": L, "D0": D0, "seed": seed}

# ---------- WF-a: gap ----------
def build_gap(G, seed=0):
    # two len12 dist30 matches separated by gap G (second starts 12+G after first).
    n = 64 + 12 + G + 12 + 32; b = ramp(n, seed)
    pa, D, L = 64, 30, 12
    pb = pa + 12 + G
    plant(b, pa, D, L); cap_after(b, pa, D, L); cap_before(b, pa, D)
    plant(b, pb, D, L); cap_after(b, pb, D, L); cap_before(b, pb, D)
    ra = longest_at(b, pa); rb = longest_at(b, pb)
    assert ra and ra[0] == (D, L), f"gap{G}: at-a {ra[:3]}"
    assert rb and rb[0][1] == L and rb[0][0] == D, f"gap{G}: at-b {rb[:3]}"
    return b, {"pa": pa, "pb": pb, "G": G, "seed": seed}

# ---------- WF-b: size steps ----------
def build_size(S, seed=0):
    # ramp + matches every 100B (len12 dist50). deterministic prefix for size comparisons.
    b = ramp(S, seed)
    p = 60
    while p + 13 < S:
        plant(b, p, 50, 12); cap_after(b, p, 50, 12); cap_before(b, p, 50)
        p += 100
    return b, {"S": S, "seed": seed}

# ---------- WF-c: ties ----------
def build_tie(kind, seed=0):
    D1, D0, ps, p = 60, 150, 100, 170
    if kind == 'incumbent':  # +1rep len20 vs +0fresh len20
        L0 = Lc = 20
        n = p + 1 + Lc + 16; b = ramp(n, seed)
        setup_match(b, ps, D1, 11)
        plant(b, p, D0, L0); cap_before(b, p, D0)
        assert plant_challenger(b, p, L0, p + 1, Lc, D1)
        cap_after(b, p + 1, D1, Lc)
        assert longest_at(b, p)[0] == (D0, L0)
        assert (D1, Lc) in longest_at(b, p + 1)[:3]
        return b, {"kind": kind, "p": p, "seed": seed}
    if kind == 'plus1-order':  # reuse order builder 20v20
        from gen_A_D import build_order
        return build_order(20, 20, seed=seed)
    if kind == 'plus2-vs-plus1':  # +1rep20 and +2rep20
        from gen_A_D import build_masked
        return build_masked(1, 0, 1, seed=seed)
    if kind == 'two-fresh':  # two fresh same len at p: dists 150 and 130 len16, no S0
        L0 = 16; n = 260; b = ramp(n, seed)
        # region R = pattern; both sources = R
        R = bytes(b[8:8 + L0])
        for i in range(L0):
            b[p - D0 + i] = R[i]
            b[p - 130 + i] = R[i]
            b[p + i] = R[i]
        cap_after(b, p, D0, L0)
        # second dist cap: need b[p+L0] != b[p+L0-130] AND first-cap consistency:
        # b[p+L0] currently ramp; force differ from both sources if needed
        force_neq(b, p + L0, p + L0 - D0)
        # if that made it equal to other source, tweak other source instead
        if b[p + L0] == b[p + L0 - 130]:
            b[p + L0 - 130] = b[p + L0] ^ 0xFF
        r = longest_at(b, p)
        have = {(d, L) for (d, L) in r[:4]}
        assert (D0, L0) in have and (130, L0) in have, f"two-fresh: {r[:5]}"
        return b, {"kind": kind, "p": p, "seed": seed}
    if kind == 'text':  # text-fragment carrier tie (non-periodic real words)
        words = b"the quick brown fox jumps over the lazy dog. pack my box with five dozen liquor jugs! "
        rep = (words * 4)[:200]
        b = bytearray(rep)
        # plant tie: +0 fresh len12 dist=len(words)? copy words-block; +1 rep len12
        # setup: S0 @20 len10 dist 15? on text, brute-force may find longer unintended; verify.
        setup_match(b, 20, 15, 10)
        plant(b, p - 40, 100, 12); cap_after(b, p - 40, 100, 12)
        assert plant_challenger(b, p - 40, 12, p - 39, 12, 15)
        return b, {"kind": kind, "p": p - 40, "seed": seed}
    if kind == 'edge4':  # Δ=+4 exactly (reuse WC cell geometry, recorded separately)
        return build_wc('+1', 20, 4, 'rep-vs-fresh', seed=seed)
    raise Void(f"tie kind {kind}")

# ---------- WG-a: L5sub3 (reuse WC geometry, cross-level compare in runner) ----------
# cells reference WC-style builds; generate own copies for level-matrix.

# ---------- WG-b: plen2 ----------
def build_plen2(seed=0):
    # S0 D=60 @80 len11; at p=170 rep0 len2 only, fresh none>=9.
    D1, ps, p = 60, 100, 170
    n = p + 32; b = ramp(n, seed)
    setup_match(b, ps, D1, 11)
    b[p] = b[p - D1]; b[p + 1] = b[p + 1 - D1]
    force_neq(b, p + 2, p + 2 - D1)
    force_neq(b, p - 1, p - 1 - D1)
    r = longest_at(b, p)
    assert (D1, 2) in r[:4], f"plen2: {r[:4]}"
    assert not r or r[0][1] < 9 or r[0][0] == D1 and r[0][1] == 2, f"plen2 fresh-noise: {r[:4]}"
    # ensure no fresh>=9 at p
    fr = [x for x in r if x[0] != D1 and x[1] >= 9]
    assert not fr, f"plen2 fresh competes: {fr}"
    return b, {"p": p, "seed": seed}

# ---------- WG-c: short alone ----------
def build_short(L, seed=0):
    n = 128; b = ramp(n, seed)
    p, D0 = 48, 40
    plant(b, p, D0, L)
    cap_after(b, p, D0, L)
    cap_before(b, p, D0)
    r = longest_at(b, p)
    assert r and r[0] == (D0, L), f"short{L}: {r[:3]}"
    return b, {"p": p, "L": L, "seed": seed}

# ---------- WG-d: T3 pair ----------
def build_t3(kill=False, seed=0):
    # three matches: S0@40 d30, S1@90 d30, T@140 d30 len12; kill flips 2B at T site.
    n = 220; b = ramp(n, seed)
    for ps in (40, 90, 140):
        plant(b, ps, 30, 12); cap_after(b, ps, 30, 12); cap_before(b, ps, 30)
    if kill:
        b[140] ^= 0xFF; b[141] ^= 0xFF
    return b, {"kill": kill, "seed": seed}

# ---------- WH-a: E01 slot ----------
def build_slot(slot, seed=0):
    # setups to get recents [D3,D2,D1,1] with D1=40,D2=50,D3=60,D0extra=70; decision p=300:
    # target slot dist has len2, others killed (no 2B match), fresh none>=9.
    D = [40, 80, 60, 70]
    pss = [60, 110, 160, 210]
    p = 300; n = p + 32
    b = ramp(n, seed)
    for ps, dd in zip(pss, D):
        setup_match(b, ps, dd, 11)
    # after 4 setups recents=[70,60,50,40]; slot s dist = D[3-s].
    target = D[3 - slot]
    # kill all slot dists' 2B at p first (force first-byte mismatch), then plant target len2
    for dd in D:
        if b[p] == b[p - dd]:
            # kill by flipping region? region shared; instead flip SOURCE byte
            b[p - dd] = b[p] ^ 0xFF
    # now plant target: region bytes = target source bytes (2B)
    b[p] = b[p - target]; b[p + 1] = b[p + 1 - target]
    # re-kill others (region changed): ensure for dd != target, b[p] != b[p-dd] (first byte enough to deny len2)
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
        assert not any(d == dd and L >= 2 for (d, L) in r), f"slot{slot}: rival {dd} alive {r[:6]}"
    fr = [x for x in longest_at(b, p) if x[0] not in D and x[1] >= 9]
    assert not fr, f"slot{slot}: fresh noise {fr}"
    return b, {"p": p, "slot": slot, "target": target, "seed": seed}

# ---------- WH-b: +3B upstream ----------
def build_up3b(variant='base', seed=0):
    # base: S0@80 d60; M0@170 fresh len16 d100; M1 +1 rep len19 (Δ=+3, predicted losing).
    D1, D0, ps, p, L0, Lc = 60, 150, 100, 170, 16, 19
    n = p + 1 + Lc + 32
    b = ramp(n, seed)
    setup_match(b, ps, D1, 11)
    plant(b, p, D0, L0); cap_before(b, p, D0)
    assert plant_challenger(b, p, L0, p + 1, Lc, D1)
    cap_after(b, p + 1, D1, Lc)
    if variant == 'up-kill-S0':
        # 3B edit inside S0 region kills setup match
        b[ps] ^= 0xFF; b[ps + 1] ^= 0xFF; b[ps + 2] ^= 0xFF
    elif variant == 'down':
        # 3B edit downstream of decision (after M1 end)
        e = p + 1 + Lc + 4
        b[e] ^= 0xFF; b[e + 1] ^= 0xFF; b[e + 2] ^= 0xFF
    return b, {"variant": variant, "p": p, "seed": seed}

# ---------- WH-c: min9 ----------
def build_min9(kind, seed=0):
    if kind == 'rep5':
        # S0@100 d60; rep0 len5 alone at p=170, fresh none>=9
        D1, ps, p, L = 60, 100, 170, 5
        n = p + 32; b = ramp(n, seed)
        setup_match(b, ps, D1, 11)
        plant(b, p, D1, L)
        cap_after(b, p, D1, L); cap_before(b, p, D1)
        r = longest_at(b, p)
        assert (D1, L) in r[:4], f"min9-rep5: {r[:4]}"
        assert not [x for x in r if x[0] != D1 and x[1] >= 9], f"fresh noise {r[:4]}"
        return b, {"kind": kind, "p": p, "seed": seed}
    if kind == 'fresh5-plus1':
        # M0 fresh len9 d100 @170; +1 fresh len5 d130. +1 below min9: ignored?
        D0, Dc, p, L0, Lc = 100, 130, 170, 9, 5
        n = p + 1 + Lc + 32; b = ramp(n, seed)
        plant(b, p, D0, L0); cap_before(b, p, D0)
        assert plant_challenger(b, p, L0, p + 1, Lc, Dc)
        cap_after(b, p + 1, Dc, Lc)
        assert longest_at(b, p)[0] == (D0, L0)
        return b, {"kind": kind, "p": p, "seed": seed}
    if kind == 'e01-fresh5':
        # single fresh len5 alone (E01 level test in runner)
        return build_short(5, seed=seed)
    if kind == 'e01-rep2':
        return build_plen2(seed=seed)
    raise Void(kind)

def main():
    man = []
    # WE-a decoys F1-043..047: (0,earlier) control,(1,earlier),(2,earlier),(3,earlier),(2,after)
    cfgs = [(0,'earlier'),(1,'earlier'),(2,'earlier'),(3,'earlier'),(2,'after')]
    preds = ["L5==L9 LAZY","L5==L9 LAZY","L5TAKE/L9LAZY","L5TAKE/L9LAZY","L5==L9 LAZY"]
    for i, ((nd, pl), pr) in enumerate(zip(cfgs, preds)):
        cell = f"F1-{43+i:03d}"
        b, m = try_build(build_decoy, nd, pl, cell=cell)
        m["wave"] = "WE-a"; m["pred"] = pr
        man.append(save(cell, b, m))
    man.append({"cell": "F1-048", "wave": "WE-a", "file": None, "pred": "determinism",
                "note": "rerun F1-045 E05 twice, byte-compare"})
    # WE-b (true minimal pair: kill twin derived from SAME base bytes + 1B flip)
    b_base, m = try_build(build_e01pair, False, cell="F1-049")
    m["wave"] = "WE-b"; m["pred"] = "E01rep/E05lazy?"
    man.append(save("F1-049", b_base, m))
    bk = bytearray(b_base)
    pp, DD = m["p"], 60
    # tail flip at M1[11] (pp+12): M1 20->11, M0/side intact (shared-head flip would kill M0 too)
    bk[pp + 12] = bk[pp + 12 - DD] ^ 0xFF
    if bk[pp + 12] == bk[pp + 12 - DD]:
        bk[pp + 12] ^= 0x01
    # verify twin: M0 intact, M1 dead
    r0 = longest_at(bk, pp)
    assert r0 and r0[0] == (150, 12), f"e01pair-twin M0 {r0[:3]}"
    r1 = longest_at(bk, pp + 1)
    assert not any(d == DD and L >= 12 for (d, L) in r1[:4]), f"e01pair-twin M1 alive {r1[:4]}"
    mk = {"wave": "WE-b", "pred": "E05flips/E01same?", "p": pp, "kill": True,
          "twin": "F1-049+1B", "seed": m["seed"]}
    man.append(save("F1-050", bk, mk))
    # WE-c ladders: L=2..9 single inputs F1-051 (set), F1-052 = same set @L9, F1-053 E00, F1-054 diff
    for L in range(2, 10):
        b, m = try_build(build_ladder, L, cell=f"lad{L}")
        m["wave"] = "WE-c"; m["pred"] = "take?" if L >= 9 else "notake?"
        man.append(save(f"F1-051-L{L}", b, m))
    man.append({"cell": "F1-052", "wave": "WE-c", "file": None, "pred": "L9==L5 takes",
                "note": "rerun F1-051-L* @E09"})
    man.append({"cell": "F1-053", "wave": "WE-c", "file": None, "pred": "E00 lit-only",
                "note": "rerun F1-051-L9 @E00"})
    man.append({"cell": "F1-054", "wave": "WE-c", "file": None, "pred": "E00vsE01 differ",
                "note": "diff F1-051-L9 @E00 vs @E01"})
    # WF-a gap 40,45,50,55,60
    for i, G in enumerate([40, 45, 50, 55, 60]):
        cell = f"F1-{55+i:03d}"
        b, m = try_build(build_gap, G, cell=cell)
        m["wave"] = "WF-a"; m["pred"] = "flat-2tok"
        man.append(save(cell, b, m))
    # WF-b sizes
    for i, S in enumerate([1022, 1023, 1024, 1025, 1026, 2047, 2048]):
        _bt, _mt = build_size(S)
        b, m = _bt, {"S": S, "nosuffix": True}
        m["wave"] = "WF-b"
        man.append(save(f"F1-060-S{S}", b, m))
    man.append({"cell": "F1-060", "wave": "WF-b", "file": None, "pred": "SAME?",
                "note": "1022v1023v1024 prefix-compare @E05+E09"})
    man.append({"cell": "F1-061", "wave": "WF-b", "file": None, "pred": "SAME",
                "note": "1024v1025"})
    man.append({"cell": "F1-062", "wave": "WF-b", "file": None, "pred": "DIFF@2047?",
                "note": "2047v2048 @E09"})
    # WF-c ties
    for i, (kind, pr) in enumerate([('incumbent', "TAKE"), ('plus1-order', "rep"),
                                    ('plus2-vs-plus1', "+1"), ('two-fresh', "smalldist?"),
                                    ('text', "same-rule"), ('edge4', "LAZY")]):
        cell = f"F1-{63+i:03d}"
        if kind == 'plus1-order':
            from gen_A_D import build_order
            b, m = try_build(build_order, 20, 20, cell=cell)
        elif kind == 'plus2-vs-plus1':
            from gen_A_D import build_masked
            b, m = try_build(build_masked, 1, 0, 1, cell=cell)
        elif kind == 'edge4':
            b, m = try_build(build_wc, '+1', 20, 4, 'rep-vs-fresh', cell=cell)
        else:
            b, m = try_build(build_tie, kind, cell=cell)
        m["wave"] = "WF-c"; m["pred"] = pr; m["kind"] = kind
        man.append(save(cell, b, m))
    # WG-a L5sub3: Δ=3,3short,4short
    b, m = try_build(build_wc, '+1', 20, 3, 'rep-vs-fresh', cell="F1-069")
    m["wave"] = "WG-a"; m["pred"] = "TAKE both"; man.append(save("F1-069", b, m))
    b, m = try_build(build_wc, '+1', 10, 3, 'rep-vs-fresh', cell="F1-070")
    m["wave"] = "WG-a"; m["pred"] = "TAKE both"; man.append(save("F1-070", b, m))
    b, m = try_build(build_wc, '+1', 10, 4, 'rep-vs-fresh', cell="F1-071")
    m["wave"] = "WG-a"; m["pred"] = "LAZY both"; man.append(save("F1-071", b, m))
    # WG-b plen2
    b, m = try_build(build_plen2, cell="F1-072")
    m["wave"] = "WG-b"; m["pred"] = "notaken-mid"; man.append(save("F1-072", b, m))
    man.append({"cell": "F1-073", "wave": "WG-b", "file": None, "pred": "term-len2-all",
                "note": "meta: terminator census over WA..WF dumps"})
    # WG-c short alone 3,5,7,8
    for i, L in enumerate([3, 5, 7, 8]):
        cell = f"F1-{74+i:03d}"
        b, m = try_build(build_short, L, cell=cell)
        m["wave"] = "WG-c"; m["pred"] = "notaken"
        man.append(save(cell, b, m))
    # WG-d T3
    for i, kill in enumerate([False, True]):
        cell = f"F1-{78+i:03d}"
        _bt, _mt = build_t3(kill)
        b, m = _bt, dict(_mt, kill=kill)
        m["wave"] = "WG-d"
        man.append(save(cell, b, m))
    man.append({"cell": "F1-080", "wave": "WG-d", "file": None, "pred": "local@L9",
                "note": "rerun F1-078/079 @E09"})
    # WH-a slots
    for s in range(4):
        cell = f"F1-{81+s:03d}"
        b, m = try_build(build_slot, s, cell=cell)
        m["wave"] = "WH-a"; m["pred"] = "take" if s == 0 else "notake"
        man.append(save(cell, b, m))
    # WH-b up3b
    for i, v in enumerate(['base', 'up-kill-S0', 'down']):
        cell = f"F1-{85+i:03d}"
        _bt, _mt = build_up3b(v)
        b, m = _bt, dict(_mt, variant=v)
        # NOTE: build_up3b deterministic same-seed: variants comparable (same base bytes pre-edit)
        m["wave"] = "WH-b"; m["pred"] = ["gate-lose", "flip?", "same"][i]
        man.append(save(cell, b, m))
    # WH-c min9 (4 cells mapped to 088,089,090a,090b)
    kinds = ['rep5', 'fresh5-plus1', 'e01-fresh5', 'e01-rep2']
    cells = ["F1-088", "F1-089", "F1-090a", "F1-090b"]
    preds = ["taken(rep-exempt)", "ignored", "notaken@E01", "taken@E01"]
    for cell, kind, pr in zip(cells, kinds, preds):
        b, m = try_build(build_min9, kind, cell=cell)
        m["wave"] = "WH-c"; m["pred"] = pr; m["kind"] = kind
        man.append(save(cell, b, m))
    json.dump(man, open(os.path.join(OUT, "manifest_E-H.json"), 'w'), indent=1)
    print(f"wrote {len(man)} entries E-H")

if __name__ == "__main__":
    main()
