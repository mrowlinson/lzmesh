#!/usr/bin/env python3
"""F1 generator part 1: WA backext, WB long, WC delta, WD masked/order. Own code."""
import os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f1_common import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "waves", "inputs")
os.makedirs(OUT, exist_ok=True)

SUFFIX_RUN = 96  # zero-run suffix forces compressed-win; parser-causal (after decision)

def save(cell, buf, meta):
    if not meta.get("nosuffix"):
        buf = bytearray(buf) + bytearray(SUFFIX_RUN)
        meta["suffix"] = SUFFIX_RUN
    path = os.path.join(OUT, f"{cell}.bin")
    open(path, 'wb').write(bytes(buf))
    meta.update({"cell": cell, "file": f"{cell}.bin", "len": len(buf)})
    return meta

# ---------- WA: backext k=0..8 ----------
def build_backext(k, seed=0):
    # M0 at p=48 len12 dist40; runway k bytes equal before; cap at p-k-1; end cap.
    n = 128; b = ramp(n, seed)
    p, L0, D0 = 48, 12, 40
    plant(b, p, D0, L0)
    for j in range(1, k + 1):
        b[p - j] = b[p - D0 - j]
    if p - k - 1 >= 0 and p - D0 - k - 1 >= 0:
        force_neq(b, p - k - 1, p - D0 - k - 1)
    cap_after(b, p, D0, L0)
    # verify: at p longest fresh == (40,12); no longer; +1 shorter (tail)
    r = longest_at(b, p)
    assert r and r[0] == (D0, L0), f"k={k} seed={seed}: at-p {r[:3]}"
    # backext runway check: count equal bytes before
    ext = 0
    while ext < 12 and b[p - 1 - ext] == b[p - D0 - 1 - ext]: ext += 1
    assert ext == k, f"k={k} runway got {ext}"
    # rep cleanliness: no runs (dist1 len>=2 anywhere near p)
    for q in (p - 2, p - 1, p + 1, p + 2):
        m = best_including(b, q, {1})
        assert m is None or m[1] < 9, f"rep-noise @{q}: {m}"
    return b, {"p": p, "L0": L0, "D0": D0, "k": k, "seed": seed}

# ---------- WB: long L=35..45 ----------
def build_long(L, seed=0):
    # S0 setup D1=60 at ps=80 len11; M0 at p=170 len L dist100; M1 at p+1 len L+6 dist60.
    D1, D0, ps, p = 60, 130, 80, 170
    L1 = L + 6
    n = p + 1 + L1 + 16
    b = ramp(n, seed)
    setup_match(b, ps, D1, 11)
    # M0 plant + caps (before-cap vs ramp: ensure no backext)
    plant(b, p, D0, L)
    cap_before(b, p, D0)
    # challenger via overlap helper (sets M1 source overlap to M0 tail, tail by copy)
    ok = plant_challenger(b, p, L, p + 1, L1, D1)
    assert ok, "challenger infeasible"
    cap_after(b, p + 1, D1, L1)
    # re-verify M0 length still L (challenger tail must not extend M0)
    r0 = longest_at(b, p)
    assert r0 and r0[0] == (D0, L), f"L={L} seed={seed}: at-p {r0[:4]}"
    r1 = longest_at(b, p + 1)
    # M1 must be present at (60, L1) as longest (or tied-longest)
    assert (D1, L1) in r1[:3] and r1[0][1] == L1, f"L={L}: at-p+1 {r1[:4]}"
    # setup intact: S0 still (60,11) longest at ps? (M1 source writes may touch? src range [111,111+L1) vs S0 [80,91): overlap! check)
    rs = longest_at(b, ps)
    assert (D1, 11) in [x for x in rs[:3]], f"L={L}: setup disturbed {rs[:4]}"
    # +2 must not beat M1 (keep +2 weak): require longest at p+2 < L1
    r2 = longest_at(b, p + 2)
    assert not r2 or r2[0][1] < L1, f"L={L}: +2 too strong {r2[:3]}"
    return b, {"p": p, "L0": L, "D0": D0, "D1": D1, "L1": L1, "ps": ps, "seed": seed}

# ---------- WC: delta edges ----------
def build_wc(which, L0, delta, direction, seed=0, DcNew=130):
    """which: '+1' or '+2'. direction: 'rep-vs-fresh' (M0 fresh, challenger rep),
    'fresh-vs-rep' (M0 rep, challenger fresh), 'new-vs-new' (both fresh)."""
    Drep, Dfresh0 = 60, 150
    ps, p = 100, 170
    Lc = L0 + delta
    q = p + 1 if which == '+1' else p + 2
    if direction == 'rep-vs-fresh':
        D0, Dc, need_setup = Dfresh0, Drep, True
    elif direction == 'fresh-vs-rep':
        D0, Dc, need_setup = Drep, 130, True
    else:
        D0, Dc, need_setup = Dfresh0, DcNew, False  # second fresh dist; no S0 (both fresh, recents moot)
        # need p-Dc>=0: q-Dc = 171-130=41 ok
    n = q + Lc + 16
    if n < p + L0 + 16: n = p + L0 + 16
    b = ramp(n, seed)
    if need_setup:
        setup_match(b, ps, Drep, 11)
    plant(b, p, D0, L0)
    cap_before(b, p, D0)
    ok = plant_challenger(b, p, L0, q, Lc, Dc)
    assert ok, "challenger infeasible"
    cap_after(b, q, Dc, Lc)
    r0 = longest_at(b, p)
    assert r0 and r0[0] == (D0, L0), f"wc {which} d={delta} {direction}: at-p {r0[:4]}"
    rq = longest_at(b, q)
    assert (Dc, Lc) in rq[:3] and rq[0][1] == Lc, f"wc: at-q {rq[:4]}"
    # the OTHER offset (+2 if which=+1) must be weak (< Lc)
    qo = p + 2 if which == '+1' else p + 1
    ro = longest_at(b, qo)
    assert not ro or ro[0][1] < Lc, f"wc: other offset too strong {ro[:3]}"
    return b, {"p": p, "q": q, "L0": L0, "D0": D0, "Dc": Dc, "Lc": Lc,
               "delta": delta, "which": which, "direction": direction, "seed": seed,
               "setup": need_setup, "ps": ps}

# ---------- WD: masked + order ----------
def build_masked(has1rep, has1fresh, has2rep, seed=0):
    # M0 fresh len16 dist100 at p=170; challengers len24 if present.
    # rep dist 60 (setup), fresh dist 130.
    Drep, D0, Df2 = 60, 150, 130
    ps, p, L0, Lc = 100, 170, 16, 24
    n = p + 2 + Lc + 16
    b = ramp(n, seed)
    setup_match(b, ps, Drep, 11)
    plant(b, p, D0, L0)
    cap_before(b, p, D0)
    if has1rep or has1fresh:
        Dc = Drep if has1rep else Df2
        assert plant_challenger(b, p, L0, p + 1, Lc, Dc)
        cap_after(b, p + 1, Dc, Lc)
    if has2rep:
        # +2 after +1 region exists: ADAPT (source=region, region untouched) to avoid
        # tail overwrite when dists differ (+1fresh vs +2rep).
        if has1rep or has1fresh:
            assert plant_challenger_adapt(b, p, L0, p + 2, Lc, Drep)
        else:
            assert plant_challenger(b, p, L0, p + 2, Lc, Drep)
        cap_after(b, p + 2, Drep, Lc)
    # verify M0 intact only if no challenger overwrote its cap byte... challenger tails
    # extend beyond M0; M0 length must remain L0.
    r0 = longest_at(b, p)
    assert r0 and r0[0] == (D0, L0), f"masked {has1rep,has1fresh,has2rep}: at-p {r0[:4]}"
    if has1rep or has1fresh:
        Dc = Drep if has1rep else Df2
        r1 = longest_at(b, p + 1)
        if has1rep and has2rep:
            # shared dist-60 tail: +1 extends by 1 (accepted, still always-win)
            assert any(d == Dc and L in (Lc, Lc + 1) for (d, L) in r1[:3]), f"masked: at-p+1 {r1[:4]}"
        else:
            assert (Dc, Lc) in r1[:3], f"masked: at-p+1 {r1[:4]}"
    else:
        r1 = longest_at(b, p + 1)
        assert not r1 or r1[0][1] < Lc - 6, f"masked: +1 should be dead {r1[:3]}"
    if has2rep:
        r2 = longest_at(b, p + 2)
        assert (Drep, Lc) in r2[:3], f"masked: at-p+2 {r2[:4]}"
    return b, {"p": p, "L0": L0, "D0": D0, "mask": (has1rep, has1fresh, has2rep), "seed": seed}

def build_order(repL, freshL, seed=0, L0=16, Df=120):
    # +1 has BOTH rep (60) len repL and fresh (130) len freshL. Align both sources
    # to M0 tail (overlap) then common tail. M0 fresh len16 dist100 at p=170.
    Drep, D0 = 60, 150
    ps, p = 100, 170
    q = p + 1
    Lm = max(repL, freshL)
    n = q + Lm + 16
    b = ramp(n, seed)
    setup_match(b, ps, Drep, 11)
    plant(b, p, D0, L0)
    cap_before(b, p, D0)
    # plant rep challenger first (aligns its source to M0 tail)
    assert plant_challenger(b, p, L0, q, repL, Drep)
    # now plant fresh challenger: overlap region bytes are now +1-region bytes;
    # plant_challenger sets fresh SOURCE to match region for overlap part.
    # For i in [q, p+L0): sets buf[i-Df] = buf[i] (buf[i] = rep-challenger bytes = M0 tail). ok.
    # For tail i in [p+L0, q+freshL): sets buf[i] = buf[i-Df] — OVERWRITES rep tail if freshL>repL!
    # To keep both lengths: require tail sources equal: pre-align fresh source tail to rep tail.
    # Pre-align: buf[q-Df : q-Df+freshL] tail part = rep region tail.
    # Simplest: handle after: re-plant rep tail if overwritten. Do ordered planting:
    # if freshL >= repL: plant fresh FIRST then rep (rep tail overwrites fresh tail -> breaks fresh).
    # Instead: pre-copy: set fresh source bytes = intended region bytes BEFORE planting region.
    # Intended region R[i] for i in [q,q+Lm): overlap part = M0 tail; tail part = free pattern F.
    # Set rep source = R, fresh source = R, then region = R. Implement directly:
    # (redo: restore region first)
    # Rebuild cleanly:
    b = ramp(n, seed)
    setup_match(b, ps, Drep, 11)
    plant(b, p, D0, L0)
    cap_before(b, p, D0)
    # intended region bytes:
    R = bytearray(Lm)
    for i in range(Lm):
        if q + i < p + L0:
            R[i] = b[q + i]  # M0 tail (fixed)
        else:
            R[i] = b[q - Drep + i]  # free: use rep-source ramp bytes as pattern
    # write both sources + region
    for i in range(repL):
        b[q - Drep + i] = R[i]
    for i in range(freshL):
        b[q - Df + i] = R[i]
    for i in range(Lm):
        b[q + i] = R[i]
    # Caps: shorter-inside-longer conflict resolved via SOURCE bytes (never region).
    if repL == freshL:
        cap_after(b, q, Drep, repL)
        cap_after(b, q, Df, freshL)
    else:
        Ls, Dl, Ll, DL = (repL, Drep, freshL, Df) if repL < freshL else (freshL, Df, repL, Drep)
        cap_after(b, q, DL, Ll)  # long end capped normally (region byte beyond both)
        # short capped at q+Ls (inside long region): need region != short-source;
        # region == long-source fixed, so force short-source to differ from long-source:
        if b[q + Ls - Dl] == b[q + Ls - DL]:
            b[q + Ls - Dl] = b[q + Ls - DL] ^ 0xFF
        # also short must not re-extend past Ls+1 via long pattern: check full short length
        # (short could match again at Ls+1 if sources realign; verify below catches it)
    r0 = longest_at(b, p)
    assert r0 and r0[0] == (D0, L0), f"order {repL}v{freshL}: at-p {r0[:4]}"
    rq = longest_at(b, q)
    have = {(d, L) for (d, L) in rq[:6]}
    assert (Drep, repL) in have, f"order: rep missing {rq[:5]}"
    assert (Df, freshL) in have, f"order: fresh missing {rq[:5]}"
    return b, {"p": p, "L0": L0, "repL": repL, "freshL": freshL, "seed": seed}

def try_build(fn, *args, cell="?", tries=24, **kw):
    last = None
    for seed in range(tries):
        try:
            return fn(*args, seed=seed, **kw)
        except AssertionError as e:
            last = e
    raise Void(f"{cell}: VOID after {tries} seeds: {last}")

MANY = []
def main():
    man = []
    # WA
    for k in range(0, 9):
        cell = f"F1-{1+k:03d}"
        b, m = try_build(build_backext, k, cell=cell)
        m["wave"] = "WA"; m["pred"] = f"EXT-{k}" if k < 8 else "CAP-7"
        man.append(save(cell, b, m))
    # WB L=35..45
    for i, L in enumerate(range(35, 46)):
        cell = f"F1-{10+i:03d}"
        b, m = try_build(build_long, L, cell=cell)
        m["wave"] = "WB"; m["pred"] = "LAZY+1" if L <= 39 else "TAKE"
        man.append(save(cell, b, m))
    # WC-a +1 rep-vs-fresh Δ=2,3,4,5,6
    deltas = [2, 3, 4, 5, 6]
    for i, d in enumerate(deltas):
        cell = f"F1-{21+i:03d}"
        b, m = try_build(build_wc, '+1', 20, d, 'rep-vs-fresh', cell=cell)
        m["wave"] = "WC-a"; m["pred"] = "TAKE" if d < 4 else "LAZY+1"
        man.append(save(cell, b, m))
    # WC-b +2 Δ=6,7,8,9
    for i, d in enumerate([6, 7, 8, 9]):
        cell = f"F1-{26+i:03d}"
        b, m = try_build(build_wc, '+2', 20, d, 'rep-vs-fresh', cell=cell)
        m["wave"] = "WC-b"; m["pred"] = "TAKE" if d < 8 else "LAZY+2"
        man.append(save(cell, b, m))
    # WC-c fresh-vs-rep Δ=4,3
    for i, d in enumerate([4, 3]):
        cell = f"F1-{30+i:03d}"
        b, m = try_build(build_wc, '+1', 20, d, 'fresh-vs-rep', cell=cell)
        m["wave"] = "WC-c"; m["pred"] = "LAZY+1" if d >= 4 else "TAKE"
        man.append(save(cell, b, m))
    # WC-d new-vs-new Δ=4
    b, m = try_build(build_wc, '+1', 20, 4, 'new-vs-new', cell="F1-032")
    m["wave"] = "WC-d"; m["pred"] = "LAZY+1?"
    man.append(save("F1-032", b, m))
    # WD-a masked
    masks = [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,0,1),(0,1,1)]
    preds = ["TAKE","LAZY+1","LAZY+1","LAZY+2","LAZY+1","LAZY+1"]
    for i, (mk, pr) in enumerate(zip(masks, preds)):
        cell = f"F1-{33+i:03d}"
        b, m = try_build(build_masked, *mk, cell=cell)
        m["wave"] = "WD-a"; m["pred"] = pr
        man.append(save(cell, b, m))
    # WD-b order
    for i, (rl, fl, pr) in enumerate([(24,24,"LAZY+1-rep"),(24,26,"LAZY+1-fresh?"),(26,24,"LAZY+1-rep")]):
        cell = f"F1-{39+i:03d}"
        b, m = try_build(build_order, rl, fl, cell=cell)
        m["wave"] = "WD-b"; m["pred"] = pr
        man.append(save(cell, b, m))
    # WD-c byte-compare marker: reuse 034 vs 035 (no new input; runner diffs)
    man.append({"cell": "F1-042", "wave": "WD-c", "file": None, "pred": "tok-dist-diff",
                "note": "diff F1-034 vs F1-035 token dists (rep vs fresh)"})
    json.dump(man, open(os.path.join(OUT, "manifest_A-D.json"), 'w'), indent=1)
    print(f"wrote {len(man)} entries A-D")

if __name__ == "__main__":
    main()
