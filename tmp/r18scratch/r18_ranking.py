#!/usr/bin/env python3
"""R18 ranking generator: parsed, not transcribed.

Inputs: fresh recompute-out (matrix + PGO shim), prior-round RANKING.md +
recompute-out (refs), R17 D20 ship A/B cmp (CONFIRM ref). R17 shipped D20
(tL9e): CONFIRM section for tL9e vs D20 ab1 bnew band; R17 mL9 HOLD rides
in HOLD-check vs R17 tip band; rest UNMOVED.
Outputs: RANKING.md to stdout. Rank order = recompute native.
Self-test: run with new=R17 data + ref=R16 data, diff table-1 + PGO
block vs committed R17 RANKING.md (HOLD/UNMOVED/CONFIRM sections excluded:
different section set).
"""
import argparse
import re
import sys

CORP_SHORT = {"text-256k.bin": "text", "mixed-128k.bin": "mixed",
              "zeros-64k.bin": "zeros"}
CORP_LONG = {v: k for k, v in CORP_SHORT.items()}
MB = 1.048576

RO_RE = re.compile(
    r"(\S+) L(\d) (\w+): port (\S+) \((\S+)-(\S+)\) "
    r"apple (\S+) \((\S+)-(\S+)\) port-vs-apple (\S+)% n=(\d+)/(\d+) "
    r"(SEPARATED\([^)]*\)|OVERLAP)")
RANK_RE = re.compile(r"^\s*\d+\.\s+(\S+) L(\d) (\w+):")
CELL_RE = re.compile(
    r"L(\d): base (\S+) \((\S+)-(\S+)\) opt (\S+) \((\S+)-(\S+)\) "
    r"uplift (\S+)% n=(\d+)/(\d+)")
HDR_RE = re.compile(r"--- (\S+) (\w+) ---")


def parse_ro(path):
    cells, order = {}, []
    with open(path) as f:
        in_rank = False
        for line in f:
            if "gap ranking" in line:
                in_rank = True
                continue
            m = RO_RE.search(line)
            if m and not in_rank:
                g = m.groups()
                cells[(g[0], int(g[1]), g[2])] = {
                    "mp": g[3], "plo": g[4], "phi": g[5],
                    "ma": g[6], "alo": g[7], "ahi": g[8],
                    "u": g[9], "np": g[10], "na": g[11], "v": g[12]}
                continue
            if in_rank:
                r = RANK_RE.search(line)
                if r:
                    order.append((r.group(1), int(r.group(2)), r.group(3)))
    assert len(cells) == 24, f"{path}: {len(cells)} cells"
    assert len(order) == 24, f"{path}: rank order {len(order)}"
    return cells, order


def short_cell(key):
    c, lv, op = key
    return f"{CORP_SHORT[c]} L{lv} {op}"


def parse_rank_table(path, title_re):
    """table-1 rows: cell -> (gap_float, rank)."""
    refs = {}
    with open(path) as f:
        lines = f.readlines()
    start = next(i for i, l in enumerate(lines) if title_re.search(l))
    for line in lines[start:]:
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 12 or not parts[0].isdigit():
            if refs:
                break
            continue
        rank, cell, gap = int(parts[0]), parts[1], parts[6]
        refs[cell] = (float(gap.rstrip("%")), rank)
    assert len(refs) == 24, f"{path}: {len(refs)} rank refs"
    return refs


def parse_pgo_table(path):
    """PGO rows: cell -> (uplift_str, verdict_short). Plus footer counts."""
    refs, footer = {}, ""
    with open(path) as f:
        lines = f.readlines()
    start = next(i for i, l in enumerate(lines)
                 if l.startswith("## PGO adjudication"))
    for line in lines[start:]:
        if line.startswith("PGO verdicts:"):
            footer = line.strip()
            break
        parts = [p.strip() for p in line.strip().strip("|").split("|")]
        if len(parts) < 8 or not parts[0].startswith(("text", "mixed", "zeros")):
            continue
        refs[parts[0]] = (parts[3].rstrip("%"),
                          "SEP" if parts[5].startswith("SEPARATED") else "OV")
    assert len(refs) == 24, f"{path}: {len(refs)} pgo refs"
    nsep = sum(1 for _, v in refs.values() if v == "SEP")
    counts = (str(nsep), str(24 - nsep))
    return refs, counts


def parse_cmp_bands(path):
    """A/B cmp file -> key: (base_med, base_lo, base_hi, opt_med, opt_lo, opt_hi)."""
    out, corp, op = {}, None, None
    with open(path) as f:
        for line in f:
            h = HDR_RE.search(line)
            if h:
                corp, op = h.group(1), h.group(2)
                continue
            m = CELL_RE.search(line)
            if m and corp:
                g = m.groups()
                out[(corp, int(g[0]), op)] = g[1:7]
    return out


def v_short(v):
    if v == "OVERLAP":
        return "OVERLAP"
    if "Apple" in v:
        return "SEP Apple"
    return "SEP port"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--matrix-ro", required=True)
    ap.add_argument("--pgo-ro", required=True)
    ap.add_argument("--pgo-cmp", required=True)
    ap.add_argument("--ref-ranking", required=True)
    ap.add_argument("--ref-ro", required=True)
    ap.add_argument("--ship-cmp", required=True)
    ap.add_argument("--round", required=True)
    ap.add_argument("--ref-round", required=True)
    ap.add_argument("--tree", required=True)
    ap.add_argument("--box", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--pgo-note", default="")
    a = ap.parse_args()

    mcells, morder = parse_ro(a.matrix_ro)
    pcells, _ = parse_ro(a.pgo_ro)
    rank_refs = parse_rank_table(a.ref_ranking, re.compile(r"^## R\d+ gap ranking"))
    pgo_refs, pgo_counts = parse_pgo_table(a.ref_ranking)
    refcells, _ = parse_ro(a.ref_ro)
    shipcmp = parse_cmp_bands(a.ship_cmp)
    # PGO uplift strings from filed cmp (opt-base)/base convention; the
    # shim recompute "port-vs-apple" field is the inverse convention.
    # (Checker proves medians/bands/n/verdicts EXACT between the two.)
    pgo_uplift = {}
    _corp = _op = None
    with open(a.pgo_cmp) as f:
        for line in f:
            h = HDR_RE.search(line)
            if h:
                _corp, _op = h.group(1), h.group(2)
                continue
            m = CELL_RE.search(line)
            if m and _corp:
                pgo_uplift[(_corp, int(m.group(1)), _op)] = m.group(8)

    R, P = a.round, a.ref_round
    o = []
    o.append(f"# R{R} RANKING ({a.title})")
    o.append("")
    o.append(f"Tree: {a.tree}.")
    o.append(f"Box: {a.box}.")
    o.append("Matrix: RUNS=10 REPS=7 interleaved port-vs-in-process-Apple, both n=70.")
    o.append("Gap = (port-apple)/apple x100 (R5 convention). Medians MiB/s primary, MB/s alongside.")
    o.append("EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (full-precision TSV re-derive).")
    o.append("")
    o.append(f"## R{R} gap ranking (worst port deficit first)")
    o.append("")
    o.append(f"rank | cell | port MiB/s (band) | apple MiB/s (band) | port MB/s | apple MB/s | gap | n | verdict || R{P} gap (R{P}#) | delta-pp")
    for i, k in enumerate(morder, 1):
        c = mcells[k]
        cell = short_cell(k)
        rgap, rrank = rank_refs[cell]
        dpp = float(c["u"]) - rgap
        mp, ma = float(c["mp"]), float(c["ma"])
        o.append(f"{i} | {cell} | {c['mp']} ({c['plo']}-{c['phi']}) | "
                 f"{c['ma']} ({c['alo']}-{c['ahi']}) | {mp*MB:.2f} | {ma*MB:.2f} | "
                 f"{c['u']}% | {c['np']}/{c['na']} | {v_short(c['v'])} || "
                 f"{rgap:+.1f}% (#{rrank}) | {dpp:+.1f}")
    o.append("")
    o.append(f"## R17-ship stability (R{R} fresh n=70 vs R17 D20 A/B-new + R17 tip; both conventions)")
    o.append("")
    o.append(f"rel% = (R{R}port-R17ref)/R17ref x100 (cross-run level shift); gap-pp = R{R}gap-R{P}gap (Apple-gap delta).")
    o.append(f"CONFIRM = R{R} tip-port median inside R17 D20 ab1 bnew band (tip == shipped bytes c9f8cefd, expect ~0% rel).")
    o.append(f"gap-share pp = (R{R}port-R17tipport)/R{R}apple x100 (ship gain as share of Apple level; 2nd convention).")
    o.append(f"UNCHANGED = R{R} tip-port band overlaps R{P} tip-port band (UNMOVED rule: HOLD cells are")
    o.append(f"untouched paths; median-inside reported alongside for scale).")
    o.append(f"UNMOVED = R{R} tip-port band overlaps R{P} tip-port band (all other cells).")
    o.append("")
    o.append(f"SHIP-CONFIRM (R{R} tip port vs R17 D20 ab1 bnew; D20 tL9e shipped, expect median inside):")
    o.append("")
    confirm = [("text-256k.bin", 9, "enc")]
    for k in confirm:
        c, r = mcells[k], refcells[k]
        tip = float(c["mp"])
        bmed, blo, bhi = (float(shipcmp[k][3]), float(shipcmp[k][4]),
                          float(shipcmp[k][5]))
        rel = (tip - bmed) / bmed * 100
        gs = (tip - float(r["mp"])) / float(c["ma"]) * 100
        inside = blo <= tip <= bhi
        o.append(f"- {short_cell(k)}: R{R} {c['mp']} ({c['plo']}-{c['phi']}) vs D20 bnew "
                 f"{shipcmp[k][3]} ({shipcmp[k][4]}-{shipcmp[k][5]}): rel {rel:+.1f}%, "
                 f"gap-share {gs:+.1f}pp, median "
                 f"{'inside' if inside else 'OUTSIDE'}. "
                 f"{'CONFIRM' if inside else 'REJECT'}.")
    o.append("")
    o.append(f"HOLD-check (R{R} tip port vs R{P} tip port; R17 mL9 HOLD unmerged, expect overlap):")
    o.append("")
    hold = [("mixed-128k.bin", 9, "enc")]
    for k in hold:
        c, r = mcells[k], refcells[k]
        tip = float(c["mp"])
        rel = (tip - float(r["mp"])) / float(r["mp"]) * 100
        inside = float(r["plo"]) <= tip <= float(r["phi"])
        overlap = not (float(c["plo"]) > float(r["phi"]) or float(r["plo"]) > float(c["phi"]))
        o.append(f"- {short_cell(k)}: R{R} {c['mp']} ({c['plo']}-{c['phi']}) vs "
                 f"R{P} tip {r['mp']} ({r['plo']}-{r['phi']}): rel {rel:+.1f}%, bands "
                 f"{'overlap' if overlap else 'DISJOINT'}, median "
                 f"{'inside' if inside else 'OUTSIDE'}. "
                 f"{'UNCHANGED' if overlap else 'MOVED'}.")
    o.append("")
    o.append(f"UNMOVED-check (R{R} tip port vs R{P} tip port; ship+HOLD cells above excluded):")
    o.append("")
    shipkeys = set(confirm) | set(hold)
    for k in sorted((set(mcells) | set(refcells)) - shipkeys,
                    key=lambda k: (CORP_SHORT[k[0]], k[1], k[2])):
                c, r = mcells[k], refcells[k]
                rel = (float(c["mp"]) - float(r["mp"])) / float(r["mp"]) * 100
                overlap = not (float(c["plo"]) > float(r["phi"]) or float(r["plo"]) > float(c["phi"]))
                o.append(f"- {short_cell(k)}: R{R} {c['mp']} ({c['plo']}-{c['phi']}) vs "
                         f"R{P} {r['mp']} ({r['plo']}-{r['phi']}): rel {rel:+.1f}%. "
                         f"{'UNMOVED' if overlap else 'MOVED'}.")
    o.append("")
    o.append("## PGO adjudication (bench vs build-pgo/bench, --ab n=70, EXACT 24/24)")
    o.append("")
    o.append("cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || "
             f"R{P} uplift | R{P} v")
    nsep = nov = 0
    for corp in ("text-256k.bin", "mixed-128k.bin", "zeros-64k.bin"):
        for lv in (0, 1, 5, 9):
            for op in ("enc", "dec"):
                k = (corp, lv, op)
                c = pcells[k]
                if c["v"] == "OVERLAP":
                    vraw, nov = "OVERLAP", nov + 1
                elif "Apple" in c["v"]:
                    vraw, nsep = "SEPARATED(opt faster)", nsep + 1
                else:
                    vraw, nsep = "SEPARATED(opt slower)", nsep + 1
                ru, rv = pgo_refs[short_cell(k)]
                o.append(f"{short_cell(k)} | {c['mp']} ({c['plo']}-{c['phi']}) | "
                         f"{c['ma']} ({c['alo']}-{c['ahi']}) | {pgo_uplift[k]}% | "
                         f"{c['np']}/{c['na']} | {vraw} || {ru} | {rv}")
    o.append("")
    o.append(f"PGO verdicts: {nsep} SEPARATED, {nov} OVERLAP (R{P}: {pgo_counts[0]}/{pgo_counts[1]})." + (f" {a.pgo_note}" if a.pgo_note else ""))
    sys.stdout.write("\n".join(o) + "\n")


if __name__ == "__main__":
    main()
