#!/usr/bin/env python3
"""p22-memo: multi-D 0-error box search over pre-eval signals (text+mixed)."""
import sys

HERE = __import__("os").path.dirname(__import__("os").path.abspath(__file__))


def sbof(d):
    return min(28, (d + 7).bit_length() - 4)


def load(nm):
    rows = []
    hdr = open(f"{HERE}/mg-{nm}.duel.tsv").readline().split()
    for l in open(f"{HERE}/mg-{nm}.duel.tsv").readlines()[1:]:
        rows.append(dict(zip(hdr, [int(x) for x in l.split()])))
    # recover litrun from sc identity (u3_score uses plain bitlen); verify
    bad = 0
    for r in rows:
        num = 4 * r["clen"] - (r["cdist"].bit_length() + 5) - r["sc"]
        if num % 4 != 0 or num < 0:
            bad += 1
            r["lit"] = -1
        else:
            r["lit"] = num // 4
    assert bad == 0, f"litrun reconstruct fail {bad}"
    return rows


def best_box(rows, dims):
    """dims: [(key, lo-grid, hi-bool)] skip iff all key>=T (or <=T if hi False).
    Coordinate ascent from the no-skip corner: try lowering each T to admit
    more rows while errors stay 0. Grid = deciles + extremes of err-row vals."""
    n = len(rows)
    errs = [r for r in rows if r["win"] != 0]
    grids = {}
    for key, hi in dims:
        v = sorted(set(x for r in errs
                       for x in ((r[key], r[key]+1) if hi else (r[key], r[key]-1))))
        grids[key] = v
    # start: T excludes everything (skip=0, err=0)
    T = {}
    for key, hi in dims:
        T[key] = (max(r[key] for r in rows) + 1) if hi else \
            (min(r[key] for r in rows) - 1)
    improved = True
    while improved:
        improved = False
        for key, hi in dims:
            cur = T[key]
            # candidate moves: next grid value toward admitting more
            cands = [g for g in grids[key] + [cur]
                     if (g < cur if hi else g > cur)]
            if not cands:
                continue
            nxt = max(cands) if hi else min(cands)
            # skip-set at nxt (must exclude ALL err rows for 0 error)
            def skip(r, k=key, t=nxt, h=hi):
                ok = (r[k] >= t) if h else (r[k] <= t)
                for k2, h2 in dims:
                    if k2 == k:
                        continue
                    ok = ok and ((r[k2] >= T[k2]) if h2 else (r[k2] <= T[k2]))
                return ok
            if any(skip(r) for r in errs):
                continue
            T[key] = nxt
            improved = True
    sk = sum(1 for r in rows if all(
        (r[k] >= T[k]) if h else (r[k] <= T[k]) for k, h in dims))
    return T, sk, n


BOXES = {}
for nm in ["text", "mixed"]:
    rows = load(nm)
    print(f"{nm}: n={len(rows)} err={sum(1 for r in rows if r['win']!=0)}",
          flush=True)
    for dims in [[("sc", True)], [("clen", True)], [("cdist", True)],
                 [("cdist", False)], [("lit", True)], [("lit", False)],
                 [("sc", True), ("clen", True)],
                 [("sc", True), ("cdist", True)],
                 [("sc", True), ("cdist", False)],
                 [("sc", True), ("lit", False)],
                 [("sc", True), ("clen", True), ("cdist", False)],
                 [("sc", True), ("clen", True), ("lit", False)]]:
        T, sk, n = best_box(rows, dims)
        print(f"  {dims}: skip={sk}/{n}={sk/n:.4f} T={T}", flush=True)
        BOXES[(nm, tuple((k, h) for k, h in dims))] = T
if nm == "mixed":
    ARMS = {a: load(a) for a in ["text", "mixed"]}
    for (anm, adims), T in BOXES.items():
        if len(adims) < 2:
            continue
        other = "mixed" if anm == "text" else "text"
        err = sum(1 for r in ARMS[other]
                  if all((r[k] >= T[k]) if h else (r[k] <= T[k])
                         for k, h in adims) and r["win"] != 0)
        sk = sum(1 for r in ARMS[other]
                 if all((r[k] >= T[k]) if h else (r[k] <= T[k])
                        for k, h in adims))
        print(f"XARM {anm}-box->{other}: skip={sk} errors={err} "
              f"{'HOLDS' if err == 0 else 'OVERFIT'}", flush=True)
