#!/usr/bin/env python3
"""q1feat: DIV-vs-benign feature table from consumed sweepA.tsv (no runs)."""
import collections
import csv
import os
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))


def pat(cell):
    return cell.split("-")[2]


def nb(cell):
    return int(cell.split("-")[1][1:])


def main():
    rows = {(r["cell"]): r for r in
            csv.DictReader(open(f"{HERE}/sweepA.tsv"), delimiter="\t")}
    div = [ln.strip().split("\t")[0] for ln in
           open(f"{HERE}/pins-peek-div.tsv")][1:]
    rd = [ln.strip().split("\t")[0] for ln in
          open(f"{HERE}/pins-peek-rd.tsv")][1:]
    ben = [c for c in rd if c not in set(div)]
    assert len(div) == 399 and len(rd) == 624 and len(ben) == 225, \
        (len(div), len(rd), len(ben))

    def duel(r):
        return tuple(int(x) for x in rows[r]["duel"].split("/")) \
            if rows[r]["duel"] != "-" else (0,) * 8

    def tc(r):
        return tuple(int(x) for x in rows[r]["tc"].split("/")) \
            if rows[r]["tc"] != "-" else (0,) * 3

    def summ(name, cells):
        nbs = sorted(nb(c) for c in cells)
        d = [duel(c) for c in cells]
        t = [tc(c) for c in cells]
        lazy = sum(x[0] for x in d)
        r0h = sum(x[1] for x in d)
        hh = sum(x[2] for x in d)
        r0w = sum(x[3] for x in d)
        hw = sum(x[4] for x in d)
        n2w = sum(x[5] for x in d)
        eval_ = sum(x[0] for x in t)
        skip = sum(x[1] for x in t)
        fire = sum(x[2] for x in t)
        hit = sum(1 for c in cells if int(rows[c]["hit4"]) > 0)
        rd4 = [int(rows[c]["rd4"]) for c in cells]
        st4 = [int(rows[c]["st4"]) for c in cells]
        takes = sum(int(rows[c]["takes"]) for c in cells)
        print(f"== {name} n={len(cells)} ==")
        print(f"  pat={dict(collections.Counter(pat(c) for c in cells))}")
        print(f"  nbytes min={nbs[0]} p50={nbs[len(nbs)//2]} max={nbs[-1]}")
        print(f"  hit4>0={hit} hit4==0={len(cells)-hit}")
        print(f"  rd4 sum={sum(rd4)} st4 sum={sum(st4)} takes={takes}")
        print(f"  duel lazy={lazy} r0h={r0h} hh={hh} r0w={r0w} hw={hw} "
              f"n2w={n2w} curfire={fire-r0w-hw}")
        print(f"  tc eval={eval_} skip={skip} fire={fire} "
              f"skiprate={skip/eval_ if eval_ else -1:.4f}")
        return {"cells": cells, "duel": d, "tc": t}

    A = summ("DIV399", div)
    B = summ("BENIGN225", ben)
    # per-pattern split
    for p in ("alphabet", "textlike", "sparse"):
        summ(f"DIV/{p}", [c for c in div if pat(c) == p])
        summ(f"BEN/{p}", [c for c in ben if pat(c) == p])
    # knob-shape split of DIV
    cur = [c for c in div if rows[c]["nopeek_nc"] == "DIV"
           and rows[c]["nopeek_cw"] == "IDENT"]
    both = [c for c in div if rows[c]["nopeek_nc"] == "DIV"
            and rows[c]["nopeek_cw"] == "DIV"]
    cho = [c for c in div if rows[c]["nopeek_nc"] == "IDENT"
           and rows[c]["nopeek_cw"] == "DIV"]
    print(f"shapes cur-only={len(cur)} both={len(both)} chal-only={len(cho)}")
    # hit4==0 DIV list (miss-read shape)
    h0 = [c for c in div if int(rows[c]["hit4"]) == 0]
    print(f"DIV&hit4==0 n={len(h0)}: {sorted(h0)}")
    # benign with hit4>0 (leg-wins that don't bind)
    bh = [c for c in ben if int(rows[c]["hit4"]) > 0]
    print(f"BEN&hit4>0 n={len(bh)}")
    # per-cell feature TSV
    with open(f"{HERE}/q1feat.tsv", "w") as fh:
        fh.write("cell\tgroup\tpat\tnbytes\ttakes\trd4\tst4\thit4\t"
                 "lazy\tr0h\thh\tr0w\thw\tn2w\ttceval\ttcskip\ttcfire\t"
                 "cw\tnc\n")
        for g, cells in (("DIV", div), ("BEN", ben)):
            for c in sorted(cells):
                r = rows[c]
                d = duel(c)
                t = tc(c)
                fh.write(f"{c}\t{g}\t{pat(c)}\t{nb(c)}\t{r['takes']}\t"
                         f"{r['rd4']}\t{r['st4']}\t{r['hit4']}\t"
                         f"{d[0]}\t{d[1]}\t{d[2]}\t{d[3]}\t{d[4]}\t{d[5]}\t"
                         f"{t[0]}\t{t[1]}\t{t[2]}\t{r['nopeek_cw']}\t"
                         f"{r['nopeek_nc']}\n")
    print("WROTE q1feat.tsv")


if __name__ == "__main__":
    main()
