#!/usr/bin/env python3
"""recompute26x.py: INDEPENDENT 2nd-method recompute for r26-matrix (flex7).

Written from LANE-spec text + TSV data layout ONLY. Zero lane-script reuse
(never read recompute25/26.py, r*_cmp_check.py, r*_uplift_exact.py,
holdcheck26.py). Proves the arithmetic, not the scripts.

Rules (all reverse-derived from committed data + LANE text, then asserted):
- rate MiB/s = size_bytes * 1e9 / (ns * 2**20); ns==0 rows skipped (WARN).
- median = pooled median over runs; band = p10-p90 linear (q*(n-1)) interp.
- SEP iff bands strictly disjoint; else OVERLAP. direction = faster median.
- gap/uplift % = (new-base)/base*100 on medians.
- ranking = stable sort by round(gap,1) asc over canonical cell order.
- drop-1 = drop FIRST rep (first data row) per cell per run file
  (droprep1.py docstring, R23 methodology standard; positional, both sides).
- rel% = 100*(p1-p0)/p0; gap-share pp = 100*(p1-p0)/aM (R25 matrix apple);
  inside = new median within old band; overlap = bands intersect.
"""
import glob
import os
import re
import statistics
import sys

MIB = 2 ** 20
CORPORA = ["text-256k.bin", "mixed-128k.bin", "zeros-64k.bin"]
LEVELS = ["0", "1", "5", "9"]
OPS = ["enc", "dec"]
CELLS = [(c, l, o) for c in CORPORA for l in LEVELS for o in OPS]


def rate(size_b, ns):
    return size_b * 1e9 / (ns * MIB)


def pct_lin(p, q):
    s = sorted(p)
    n = len(s)
    r = q * (n - 1)
    i = int(r)
    f = r - i
    return s[i] * (1 - f) + s[i + 1] * f if f else s[i]


def load_side(d, drop1=False):
    """dir of run*.tsv -> {(cell): [rates]}, {runfile: nrows}, warns."""
    per = {cell: [] for cell in CELLS}
    rows = {}
    warns = []
    for f in sorted(glob.glob(os.path.join(d, "run*.tsv"))):
        n = 0
        seen = set()
        for ln in open(f):
            if ln.startswith("#"):
                continue
            c, l, o, sz, out, ns = ln.rstrip("\n").split("\t")
            n += 1
            cell = (c, l, o)
            if drop1 and cell not in seen:
                seen.add(cell)
                continue  # droprep1: first data row per cell per file
            seen.add(cell)
            ns = int(ns)
            if ns == 0:
                warns.append(f"{f}: ns==0 skipped ({c} L{l} {o})")
                continue
            # enc rows: size=input bytes; dec rows: size=compressed, out=decomp.
            # throughput numerator = bytes moved = max(size, out).
            per[cell].append(rate(max(int(sz), int(out)), ns))
        rows[f] = n
    return per, rows, warns


def stats(vals):
    return {
        "n": len(vals),
        "med": statistics.median(vals),
        "lo": pct_lin(vals, 0.10),
        "hi": pct_lin(vals, 0.90),
    }


def verdict(a, b):
    """a=base/first side, b=second side. SEP iff bands strictly disjoint."""
    if a["hi"] < b["lo"]:
        return ("SEP", "second")
    if b["hi"] < a["lo"]:
        return ("SEP", "first")
    return ("OV", None)


def arm(d_a, d_b, drop1=False):
    pa, ra, wa = load_side(d_a, drop1)
    pb, rb, wb = load_side(d_b, drop1)
    out = {}
    for cell in CELLS:
        sa, sb = stats(pa[cell]), stats(pb[cell])
        v, who = verdict(sa, sb)
        out[cell] = {
            "a": sa, "b": sb,
            "uplift": 100 * (sb["med"] - sa["med"]) / sa["med"],  # cmp*.txt
            "pvsa": 100 * (sa["med"] - sb["med"]) / sb["med"],  # recompute-out
            "v": v, "who": who,
        }
    return out, ra, rb, wa + wb


def ranking(cells):
    return sorted(cells, key=lambda c: round(cells[c]["pvsa"], 1))


CELL_RE = re.compile(
    r"(\S+) L(\d) (enc|dec): \S+ ([\d.]+) \(([\d.]+)-([\d.]+)\) \S+ ([\d.]+) "
    r"\(([\d.]+)-([\d.]+)\) \S+ ([+-][\d.]+)% n=(\d+)/(\d+) (SEPARATED|OVERLAP)"
)


def parse_out(path):
    got = {}
    for ln in open(path):
        m = CELL_RE.search(ln)
        if m:
            c, l, o = m.group(1), m.group(2), m.group(3)
            got[(c, l, o)] = {
                "amed": m.group(4), "alo": m.group(5), "ahi": m.group(6),
                "bmed": m.group(7), "blo": m.group(8), "bhi": m.group(9),
                "gap": m.group(10), "na": m.group(11), "nb": m.group(12),
                "v": m.group(13),
            }
    return got


def f2(x):
    return f"{x:.2f}"


def agree(name, mine, want, gapkey):
    bad = 0
    for cell in CELLS:
        m, w = mine[cell], want[cell]
        checks = [
            ("amed", f2(m["a"]["med"]), w["amed"]),
            ("alo", f2(m["a"]["lo"]), w["alo"]),
            ("ahi", f2(m["a"]["hi"]), w["ahi"]),
            ("bmed", f2(m["b"]["med"]), w["bmed"]),
            ("blo", f2(m["b"]["lo"]), w["blo"]),
            ("bhi", f2(m["b"]["hi"]), w["bhi"]),
            ("gap", f"{m[gapkey]:+.1f}", w["gap"]),
            ("na", str(m["a"]["n"]), w["na"]),
            ("nb", str(m["b"]["n"]), w["nb"]),
            ("v", "SEPARATED" if m["v"] == "SEP" else "OVERLAP", w["v"]),
        ]
        for k, a, b in checks:
            if a != b:
                print(f"MISMATCH {name} {cell} {k}: mine={a} want={b}")
                bad += 1
    print(f"{name}: {'EXACT-24/24' if bad == 0 else f'{bad} FIELDS OFF'}")
    return bad


CMP_RE = re.compile(
    r"L(\d): \S+ ([\d.]+) \(([\d.]+)-([\d.]+)\) \S+ ([\d.]+) "
    r"\(([\d.]+)-([\d.]+)\) uplift ([+-][\d.]+)% n=(\d+)/(\d+) "
    r"(SEPARATED|OVERLAP)"
)
HDR_RE = re.compile(r"--- (\S+) (enc|dec) ---")


def parse_cmp(path):
    got, corp, op = {}, None, None
    for ln in open(path):
        h = HDR_RE.search(ln)
        if h:
            corp, op = h.group(1), h.group(2)
            continue
        m = CMP_RE.search(ln)
        if m and corp:
            got[(corp, m.group(1), op)] = {
                "amed": m.group(2), "alo": m.group(3), "ahi": m.group(4),
                "bmed": m.group(5), "blo": m.group(6), "bhi": m.group(7),
                "gap": m.group(8), "na": m.group(9), "nb": m.group(10),
                "v": m.group(11),
            }
    return got


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "."
    m25 = os.path.join(base, "tmp/matrix-r25")
    m24 = os.path.join(base, "tmp/matrix-r24")
    fails = 0

    # --- matrix arm (std) ---
    mx, rra, rrb, w = arm(f"{m25}/ev/matrix/port", f"{m25}/ev/matrix/apple")
    audit = all(v == 168 for v in list(rra.values()) + list(rrb.values()))
    print(f"row-audit matrix: {'PASS 20/20x168' if audit else 'FAIL'}")
    print(f"warns: {len(w)} (zeros L0 dec ns==0 skips)")
    fails += agree("MATRIX std vs recompute-out", mx,
                   parse_out(f"{m25}/recompute-out.txt"), "pvsa")
    fails += agree("MATRIX std vs cmp-matrix", mx,
                   parse_cmp(f"{m25}/ev/cmp-matrix.txt"), "uplift")

    # --- matrix ranking order ---
    want_rank = []
    for ln in open(f"{m25}/recompute-out.txt"):
        m = re.match(r"\s*\d+\. (\S+) L(\d) (enc|dec):", ln)
        if m:
            want_rank.append((m.group(1), m.group(2), m.group(3)))
    mine_rank = ranking(mx)
    print(f"RANKING order: {'EXACT-24/24' if mine_rank == want_rank else 'MISMATCH'}")
    if mine_rank != want_rank:
        fails += 1
        for i, (a, b) in enumerate(zip(mine_rank, want_rank)):
            if a != b:
                print(f"  rank {i + 1}: mine={a} want={b}")

    # --- matrix drop-1 ---
    mxd, _, _, _ = arm(f"{m25}/ev/matrix/port", f"{m25}/ev/matrix/apple",
                       drop1=True)
    fails += agree("MATRIX drop1 vs cmp-matrix-drop1", mxd,
                   parse_cmp(f"{m25}/cmp-matrix-drop1.txt"), "uplift")

    # --- pgo arm (std + drop-1) ---
    pg = f"{m25}/pgo/ev/gated-pgoab"
    pgo, pra, prb, pw = arm(f"{pg}/bbase", f"{pg}/bnew")
    paudit = all(v == 168 for v in list(pra.values()) + list(prb.values()))
    print(f"row-audit pgo: {'PASS 20/20x168' if paudit else 'FAIL'}")
    fails += agree("PGO std vs recompute-pgo-out", pgo,
                   parse_out(f"{m25}/recompute-pgo-out.txt"), "pvsa")
    fails += agree("PGO std vs cmp-pgo", pgo,
                   parse_cmp(f"{m25}/pgo/ev/cmp-pgo.txt"), "uplift")
    pgod, _, _, _ = arm(f"{pg}/bbase", f"{pg}/bnew", drop1=True)
    fails += agree("PGO drop1 vs cmp-pgo-drop1", pgod,
                   parse_cmp(f"{m25}/cmp-pgo-drop1.txt"), "uplift")

    # --- headline counts ---
    def counts(a):
        s = sum(1 for c in a.values() if c["v"] == "SEP")
        return s, 24 - s
    print(f"counts matrix {counts(mx)[0]}/{counts(mx)[1]} "
          f"(want 23/1), drop1 {counts(mxd)[0]}/{counts(mxd)[1]} (want 23/1)")
    print(f"counts pgo {counts(pgo)[0]}/{counts(pgo)[1]} "
          f"(want 5/19), drop1 {counts(pgod)[0]}/{counts(pgod)[1]} "
          f"(want 8/16)")
    for got, want, nm in [(counts(mx), (23, 1), "mx"), (counts(mxd), (23, 1), "mxd"),
                          (counts(pgo), (5, 19), "pgo"), (counts(pgod), (8, 16), "pgod")]:
        if got != want:
            print(f"COUNT MISMATCH {nm}: {got} != {want}")
            fails += 1

    # --- HOLD/SHIP-CONFIRM + stability vs R24 ---
    r24 = parse_out(f"{m24}/recompute-out.txt")
    r25 = parse_out(f"{m25}/recompute-out.txt")

    def num(x):
        return float(x)

    def check(nm, p1, lo1, hi1, p0, lo0, hi0, aM, erel, epp, einside, eoverlap):
        rel = 100 * (p1 - p0) / p0
        pp = 100 * (p1 - p0) / aM
        inside = lo0 <= p1 <= hi0
        overlap = not (hi1 < lo0 or hi0 < lo1)
        ok = (f"{rel:+.1f}" == erel and f"{pp:+.1f}" == epp
              and inside == einside and overlap == eoverlap)
        print(f"{nm}: rel {rel:+.1f} (want {erel}) pp {pp:+.1f} "
              f"(want {epp}) inside {inside}/{einside} "
              f"overlap {overlap}/{eoverlap} -> {'OK' if ok else 'FAIL'}")
        return 0 if ok else 1

    t5d, m9e = ("text-256k.bin", "5", "dec"), ("mixed-128k.bin", "9", "enc")
    aM_t5d = num(r25[t5d]["bmed"])
    aM_m9e = num(r25[m9e]["bmed"])
    # SHIP-CONFIRM tL5d: PGO arm bnew vs R24 gate bnew 896.06 (842.89-924.56)
    fails += check("SHIP-CONFIRM tL5d", pgo[t5d]["b"]["med"],
                   pgo[t5d]["b"]["lo"], pgo[t5d]["b"]["hi"],
                   896.06, 842.89, 924.56, aM_t5d, "-0.0", "-0.0", True, True)
    # B1P2 HOLD code leg: R25 tip vs R24 tip
    fails += check("HOLD B1P2 code", num(r25[t5d]["amed"]),
                   num(r25[t5d]["alo"]), num(r25[t5d]["ahi"]),
                   num(r24[t5d]["amed"]), num(r24[t5d]["alo"]),
                   num(r24[t5d]["ahi"]), aM_t5d, "+0.3", "+0.2", True, True)
    # mL9e HOLD: R25 tip vs R24 tip
    fails += check("HOLD mL9e", num(r25[m9e]["amed"]),
                   num(r25[m9e]["alo"]), num(r25[m9e]["ahi"]),
                   num(r24[m9e]["amed"]), num(r24[m9e]["alo"]),
                   num(r24[m9e]["ahi"]), aM_m9e, "+0.5", "+0.2", True, True)
    # banked-above-band (HOLD stands): stack 877.19 > 833.33, V0 119.05 > 113.96
    print(f"banked stack 925.93 > tip-hi {r25[t5d]['ahi']}: "
          f"{925.93 > num(r25[t5d]['ahi'])}")
    print(f"banked V0 119.39 > tip-hi {r25[m9e]['ahi']}: "
          f"{119.39 > num(r25[m9e]['ahi'])}")
    # stability sweep 24/24
    ins = ov = 0
    for c in CELLS:
        p1, lo1, hi1 = (num(r25[c]["amed"]), num(r25[c]["alo"]),
                        num(r25[c]["ahi"]))
        lo0, hi0 = num(r24[c]["alo"]), num(r24[c]["ahi"])
        ins += lo0 <= p1 <= hi0
        ov += not (hi1 < lo0 or hi0 < lo1)
    print(f"stability: inside {ins}/24 overlap {ov}/24 (want 24/24 24/24)")
    fails += (ins != 24) + (ov != 24)

    print("RESULT:", "ALL-OK" if fails == 0 else f"{fails} FAILURES")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

