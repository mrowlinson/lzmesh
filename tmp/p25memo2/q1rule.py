#!/usr/bin/env python3
"""q1rule: served-q distributions + R1/R2/R3 rule predictions (counts-only)."""
import collections
import csv

HERE = __import__("os").path.dirname(__import__("os").path.abspath(__file__))


def main():
    div = set(r["cell"] for r in
              csv.DictReader(open(f"{HERE}/pins-peek-div.tsv"),
                             delimiter="\t"))
    feat = {r["cell"]: r for r in
            csv.DictReader(open(f"{HERE}/q1feat.tsv"), delimiter="\t")}
    sv = [r for r in csv.DictReader(open(f"{HERE}/q1served.tsv"),
                                    delimiter="\t")]
    svD = [r for r in sv if r["tag"] in div]
    print(f"served rows DIV={len(svD)} BEN={len(sv)-len(svD)}")
    # s76 parse-served q's (dec-served==0 but parse-served=2): duel from q1duel0
    du0 = [r for r in csv.DictReader(open(f"{HERE}/q1duel0.tsv"),
                                     delimiter="\t")]
    d76 = {int(r["ins"]): r for r in du0 if r["tag"] == "s76-n58-alphabet-e09"}
    for q in (25, 33):
        r = d76.get(q)
        print(f"s76 parse-served q={q} duel={r}")
    cd = sorted(int(r["cdist"]) for r in svD)
    print(f"DIV served-q cdist min={cd[0]} p50={cd[len(cd)//2]} "
          f"max={cd[-1]} >19={sum(1 for x in cd if x > 19)}")
    print("DIV served-q kind:",
          dict(collections.Counter(r["kind"] for r in svD)))
    print("DIV served-q chal:", dict(collections.Counter(
        r["chal"] for r in svD)), "cis:",
          dict(collections.Counter(r["cis"] for r in svD)))
    print("DIV served-q r0h:", dict(collections.Counter(
        r["r0h"] for r in svD)), "hh:", dict(collections.Counter(
            r["hh"] for r in svD)))
    print("DIV served take sel:", dict(collections.Counter(
        r["sel"] for r in svD)), "leg:", dict(collections.Counter(
            r["leg"] for r in svD)))
    wd = sorted(int(r["wdist"]) for r in svD)
    wl = sorted(int(r["wlen"]) for r in svD)
    print(f"DIV served wdist min={wd[0]} p50={wd[len(wd)//2]} max={wd[-1]} "
          f">19={sum(1 for x in wd if x > 19)}")
    print(f"DIV served wlen min={wl[0]} p50={wl[len(wl)//2]} max={wl[-1]}")
    # R1: cell-level skip-iff-nbytes<T (EXACT: inherits measured verdicts)
    sw = [r for r in csv.DictReader(open(f"{HERE}/sweepA.tsv"),
                                    delimiter="\t") if r["sel"] == "e09"]
    dn = sorted((int(feat[c]["nbytes"]), c) for c in div)
    print(f"DIV nbytes smallest 8: {dn[:8]}")
    for T in (18, 30, 46, 47, 50, 63, 64, 100, 1000, 10000):
        pd = sum(1 for n, c in dn if n < T)
        und = [r for r in sw if int(r["nbytes"]) < T]
        sav = sum(int(r["st4"]) for r in und)
        tot = sum(int(r["st4"]) for r in sw)
        print(f"R1 T={T}: predDIV={pd} EXACT cells<{T}={len(und)} "
              f"saved-st4={sav}/{tot} ({sav/tot*100:.3f}%)")
    # R2: per-entry keep-iff-cdist<=K (central served-q model)
    # cell DIVs if any served-q skipped (cdist>K); unattributed 4 + s76:
    # DIV if any fired store skipped (from q1duel0)
    unatt = ("s2002-n1025-textlike-e09", "s32-n1025-alphabet-e09",
             "s09-n16384-alphabet-e09", "s26-n32768-alphabet-e09",
             "s76-n58-alphabet-e09")
    fq = {}
    for t in unatt:
        fq[t] = [int(r["cdist"]) for r in du0 if r["tag"] == t]
        print(f"unatt {t} fired={len(fq[t])} cdistmax={max(fq[t])} "
              f"cdist>19={sum(1 for x in fq[t] if x > 19)}")
    bycell = collections.defaultdict(list)
    for r in svD:
        bycell[r["tag"]].append(int(r["cdist"]))
    for K in (19, 35, 102, 588, max(cd)):
        pd = sum(1 for t, qs in bycell.items()
                 if any(q > K for q in qs))
        pu = sum(1 for t in unatt if any(q > K for q in fq[t]))
        print(f"R2 K={K}: predDIV served-cells={pd} + unatt={pu} = {pd+pu} "
              f"(central; biases: J4-rescue over, cost-flip under)")
    # R3 one-liners (central served-q model)
    bq = collections.defaultdict(list)
    for r in svD:
        bq[r["tag"]].append(r)
    fu = {t: [r for r in du0 if r["tag"] == t] for t in unatt}
    def pred(qtest, utest):
        pd = sum(1 for t, qs in bq.items() if any(qtest(q) for q in qs))
        pu = sum(1 for t in unatt if any(utest(q) for q in fu[t]))
        return pd + pu
    print("R3 keep-iff-hhave predDIV=",
          pred(lambda q: q["hh"] == "0", lambda q: q["hh"] == "0"))
    print("R3 keep-iff-r0have predDIV=",
          pred(lambda q: q["r0h"] == "0", lambda q: q["r0h"] == "0"))
    print("R3 keep-iff-curwin(BANNED-calib) predDIV=",
          pred(lambda q: q["chal"] == "1", lambda q: q["chal"] == "1"))
    # BEN STORE split + parse==dec confirm for BEN-served 3
    pk = {r["tag"]: r for r in
          csv.DictReader(open(f"{HERE}/q1peek.tsv"), delimiter="\t")}
    ben = [t for t in pk if t not in div]
    print("BEN dec==0&hit4>0:",
          sum(1 for t in ben if int(pk[t]["takes"]) == 0
              and int(pk[t]["hit4"]) > 0),
          "dec==0&hit4==0:",
          sum(1 for t in ben if int(pk[t]["takes"]) == 0
              and int(pk[t]["hit4"]) == 0),
          "dec>0&hit4>0:",
          sum(1 for t in ben if int(pk[t]["takes"]) > 0
              and int(pk[t]["hit4"]) > 0),
          "dec>0&hit4==0:",
          sum(1 for t in ben if int(pk[t]["takes"]) > 0
              and int(pk[t]["hit4"]) == 0))
    print("BEN-served parse==dec (expect True x3):",
          [(t, pk[t]["takes"]) for t in
           ("s21-n16384-alphabet-e09", "s23-n129-alphabet-e09",
            "s57-n65536-sparse-e09")])


if __name__ == "__main__":
    main()
