#!/usr/bin/env python3
"""Analyze sweepA.tsv -> pin-cell verdict tables + lists."""
import collections
import csv
import sys

HERE = __import__("os").path.dirname(__import__("os").path.abspath(__file__))


def tier(cell):
    s = int(cell.split("-")[0][1:])
    return "FULL" if s < 77 else ("HOLD" if s < 2000 else "FRESH")


def main():
    p = f"{HERE}/sweepA.tsv"
    rows = list(csv.DictReader(open(p), delimiter="\t"))
    print(f"rows={len(rows)}")
    for t in ("FULL", "HOLD", "FRESH"):
        for sel in ("e00", "e01", "e05", "e09"):
            r = [x for x in rows if tier(x["cell"]) == t and x["sel"] == sel]
            if r:
                ni = sum(1 for x in r if x["ident"] == "IDENT")
                print(f"{t} {sel}: n={len(r)} ident={ni}")
    print("== ident gate ==")
    c = collections.Counter(x["ident"] for x in rows)
    print(dict(c))
    bad = [x["cell"] for x in rows if x["ident"] not in ("IDENT", "BOTH-REFUSED")]
    print(f"non-ident-nonbothrefused={len(bad)}", bad[:10])
    print("== PEEK coverage (st4/rd4/hit4) per sel ==")
    for sel in ("e00", "e01", "e05", "e09"):
        r = [x for x in rows if x["sel"] == sel]
        st = sum(1 for x in r if int(x["st4"]) > 0)
        rd = sum(1 for x in r if int(x["rd4"]) > 0)
        hit = sum(1 for x in r if int(x["hit4"]) > 0)
        print(f"{sel}: n={len(r)} st4>0={st} rd4>0={rd} hit4>0={hit}")
    print("== NOPEEK verdicts per sel ==")
    for sel in ("e00", "e01", "e05", "e09"):
        r = [x for x in rows if x["sel"] == sel]
        print(sel, dict(collections.Counter(x["nopeek"] for x in r)))
    r9 = [x for x in rows if x["sel"] == "e09"]
    print("e09 cw:", dict(collections.Counter(x["nopeek_cw"] for x in r9)))
    print("e09 nc:", dict(collections.Counter(x["nopeek_nc"] for x in r9)))
    # cross-tabs: DIV vs rd4
    for col in ("nopeek", "nopeek_cw", "nopeek_nc"):
        dd = [x for x in r9 if x[col] == "DIV"]
        rdpos = sum(1 for x in dd if int(x["rd4"]) > 0)
        print(f"{col}: DIV={len(dd)} with-rd4>0={rdpos} "
              f"with-rd4==0={len(dd) - rdpos}")
    rd = [x for x in r9 if int(x["rd4"]) > 0]
    print(f"e09 rd4>0={len(rd)} nopeek-DIV-among={sum(1 for x in rd if x['nopeek'] == 'DIV')}")
    # DIV agreement between knobs
    div = set(x["cell"] for x in r9 if x["nopeek"] == "DIV")
    dnc = set(x["cell"] for x in r9 if x["nopeek_nc"] == "DIV")
    dcw = set(x["cell"] for x in r9 if x["nopeek_cw"] == "DIV")
    print(f"DIV sets: full={len(div)} nc={len(dnc)} cw={len(dcw)} "
          f"full-nc={len(div ^ dnc)} full-cw-extra={len(dcw - div)} "
          f"nc-only={len(dnc - div)} cw-only={len(dcw - div)}")
    print("== SPAN/LAZYPRE/FLOOD live (rd>0) per sel ==")
    for cls, nm in ((8, "SPAN"), (2, "LAZYPRE"), (9, "FLOOD")):
        for sel in ("e00", "e01", "e05", "e09"):
            r = [x for x in rows if x["sel"] == sel]
            n = sum(1 for x in r if int(x[f"rd{cls}"]) > 0)
            print(f"{nm} {sel}: rd>0={n}/{len(r)}")
    # write pin lists
    def w(name, lst):
        with open(f"{HERE}/{name}", "w") as fh:
            fh.write("cell\tnbytes\ttier\ttakes\tout\tnopeek\tcw\tnc\trd4\tst4\thit4\n")
            for x in sorted(lst, key=lambda z: z["cell"]):
                fh.write(f"{x['cell']}\t{x['nbytes']}\t{tier(x['cell'])}\t"
                         f"{x['takes']}\t{x['out']}\t{x['nopeek']}\t"
                         f"{x['nopeek_cw']}\t{x['nopeek_nc']}\t{x['rd4']}\t"
                         f"{x['st4']}\t{x['hit4']}\n")
    w("pins-peek-div.tsv", [x for x in r9 if x["nopeek"] == "DIV"])
    w("pins-peek-rd.tsv", rd)
    for cls, nm in ((8, "span"), (2, "lazypre"), (9, "flood")):
        lst = [x for x in rows if int(x[f"rd{cls}"]) > 0]
        with open(f"{HERE}/live-{nm}.tsv", "w") as fh:
            fh.write("cell\tsel\tnbytes\ttier\ttakes\tstores\treads\thits\n")
            for x in sorted(lst, key=lambda z: z["cell"]):
                fh.write(f"{x['cell']}\t{x['sel']}\t{x['nbytes']}\t"
                         f"{tier(x['cell'])}\t{x['takes']}\t{x[f'st{cls}']}\t"
                         f"{x[f'rd{cls}']}\t{x[f'hit{cls}']}\n")
        print(f"live-{nm}: {len(lst)}")
    # DIV cells with rd4==0 (guard-channel suspects)
    g = [x for x in r9 if x["nopeek"] == "DIV" and int(x["rd4"]) == 0]
    print(f"guard-suspects DIV&rd4==0: {len(g)}")
    for x in g[:20]:
        print("  G", x["cell"], "n=", x["nbytes"], "takes=", x["takes"],
              "st4=", x["st4"], "cw=", x["nopeek_cw"], "nc=", x["nopeek_nc"])


if __name__ == "__main__":
    sys.exit(main())
