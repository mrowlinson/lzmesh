#!/usr/bin/env python3
"""ffgrid.py — full (L,d) grid at L5+L9. Writes raw log + matrix. Local only."""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ffcell import analyze, fmt_cell

LS = [3, 4, 5, 6, 7, 8]
DS = list(range(1, 65))
SELS = ["0xE05", "0xE09"]


def main():
    t0 = time.time()
    raw = open(os.path.join(HERE, "grid_raw.log"), "w")
    raw.write(f"# freshfrac grid {LS} x {DS} x {SELS}\n")
    # results[(sel,L,d)] = dict
    res = {}
    n = 0
    for sel in SELS:
        for L in LS:
            for d in DS:
                o = analyze(sel, L, d)
                res[(sel, L, d)] = o
                raw.write(fmt_cell(o) + "\n---\n")
                raw.flush()
                n += 1
                if n % 48 == 0:
                    print(f"  {n}/768 done {time.time()-t0:.0f}s", flush=True)
    raw.close()
    # matrix files per level: rows L, cols d, cells M/L + delta
    for sel in SELS:
        tag = "L5" if sel == "0xE05" else "L9"
        with open(os.path.join(HERE, f"matrix_{tag}.tsv"), "w") as f:
            f.write("L\\d\t" + "\t".join(map(str, DS)) + "\n")
            for L in LS:
                row = [str(L)]
                for d in DS:
                    o = res[(sel, L, d)]
                    v = o["verdict"]
                    c = "M" if v.startswith("MATCH") else (
                        "L" if v == "LITERALS" else "?")
                    row.append(f"{c}{o['delta']:+d}")
                f.write("\t".join(row) + "\n")
        # token-byte matrix
        with open(os.path.join(HERE, f"tokens_{tag}.tsv"), "w") as f:
            f.write("L\\d\t" + "\t".join(map(str, DS)) + "\n")
            for L in LS:
                row = [str(L)]
                for d in DS:
                    o = res[(sel, L, d)]
                    a = o["a"]
                    if a.get("rows"):
                        hit = [r for r in a["rows"]
                               if r["match_start"] == o["test_p"]]
                        if hit:
                            r0 = hit[0]
                            row.append(f"t{r0['i']}={r0['tok']:02x}"
                                       f"{'N' if r0['new'] else 'R'}"
                                       f"lr{r0['lit_run']}ml{r0['match_len']}")
                        else:
                            toks = a.get("tok", "?")
                            row.append(f"LIT[{toks}]")
                    else:
                        row.append("?")
                f.write("\t".join(row) + "\n")
    # contrast L5 vs L9
    diffs = []
    for L in LS:
        for d in DS:
            a = res[("0xE05", L, d)]
            b = res[("0xE09", L, d)]
            if (a["verdict"] != b["verdict"] or a["enca"] != b["enca"]
                    or a["delta"] != b["delta"]):
                diffs.append((L, d, a["verdict"], b["verdict"], a["enca"],
                              b["enca"], a["delta"], b["delta"]))
    with open(os.path.join(HERE, "contrast_L5_L9.txt"), "w") as f:
        f.write(f"# cells differing L5 vs L9: {len(diffs)}/{len(LS)*len(DS)}\n")
        for x in diffs:
            f.write(f"L={x[0]} d={x[1]} v5={x[2]} v9={x[3]} "
                    f"e5={x[4]} e9={x[5]} d5={x[6]:+d} d9={x[7]:+d}\n")
    print(f"done {n} cells {time.time()-t0:.0f}s diffs={len(diffs)}")
    # summary: fresh-3 negatives
    print("--- fresh-3 delta by d (L5) ---")
    for d in DS:
        o = res[("0xE05", 3, d)]
        print(f"d={d:2d} v={o['verdict']:8s} delta={o['delta']:+d} "
              f"enca={o['enca']} {o['detail']}")


if __name__ == "__main__":
    main()
