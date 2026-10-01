#!/usr/bin/env python3
"""p25-memo Tier-B drill: full-PROV (S/R/W) + exact liveness + peek drill.

Usage:
  python3 drill.py bench                      # 5 bench arms + byte gate
  python3 drill.py cells <cellids.txt>        # battery cells, one id/line
Inputs regenerate deterministically (bench corpus files / battery seeds).
Outputs drill-<tag>.sum + drill-<tag>.peek.tsv + PEEKDRILL.tsv (append).
"""
import bisect
import os
import sys

import sweep

HERE = os.path.dirname(os.path.abspath(__file__))
WT = sweep.WT
CORPUS = os.path.join(WT, "port", "bench", "corpus")
PROBE = sweep.PROBE
CLI = sweep.CLI
CLS = sweep.CLS


def parse_wins(path):
    d, n = {}, 0
    with open(path) as f:
        for ln in f:
            if not ln.startswith("W "):
                continue
            g = ln.split()
            pos = int(g[1])
            d.setdefault(pos, []).append(
                (int(g[2]), int(g[3]), int(g[4]), int(g[5]),
                 int(g[6]), int(g[7])))
            n += 1
    return d, n


def parse_duel(path):
    # D f3pp pos r0have hhave chal_win cis_rep cdist tcskip -> dict f3pp
    # F f3pp -> fired set
    d, nD, fired = {}, 0, set()
    with open(path) as f:
        for ln in f:
            if ln.startswith("D "):
                g = ln.split()
                d[int(g[1])] = (int(g[2]), int(g[3]), int(g[4]),
                                int(g[5]), int(g[6]), int(g[7]),
                                int(g[8]))
                nD += 1
            elif ln.startswith("F "):
                fired.add(int(ln.split()[1]))
    return d, nD, fired


def join_liveness2(path, takes):
    """Exact per-store liveness + live records for cls 4 (PEEK).

    Returns (live, dead, nS, nR, peek_live, peek_dead_reads).
    peek_live: list of (table, slot, ins, nreads).
    """
    starts = sorted(m for (m, t, d, s) in takes)
    by_m = {m: t for (m, t, d, s) in takes}
    live, dead = {}, {}
    peek_live = []
    nS = nR = 0
    pend = {}

    def settle(rec):
        cls, ins, nrd = rec
        if nrd:
            live[cls] = live.get(cls, 0) + 1
        else:
            dead[cls] = dead.get(cls, 0) + 1
        return (cls, ins, nrd)

    with open(path) as f:
        for ln in f:
            c = ln[0]
            if c == "S":
                _, t, s, cls, ins = ln.split()
                key = (t, s)
                nS += 1
                if key in pend:
                    rec = pend[key]
                    r = settle(rec)
                    if r[0] == 4 and r[2]:
                        peek_live.append((key[0], key[1], r[1], r[2]))
                pend[key] = (int(cls), int(ins), 0)
            elif c == "R":
                _, t, s = ln.split()
                nR += 1
                key = (t, s)
                if key in pend:
                    cls, ins, nrd = pend[key]
                    pend[key] = (cls, ins, nrd + 1)
            elif c == "C":
                for key, rec in pend.items():
                    r = settle(rec)
                    if r[0] == 4 and r[2]:
                        peek_live.append((key[0], key[1], r[1], r[2]))
                pend = {}
    for key, rec in pend.items():
        r = settle(rec)
        if r[0] == 4 and r[2]:
            peek_live.append((key[0], key[1], r[1], r[2]))
    return live, dead, nS, nR, peek_live


def drill_one(tag, data, sel):
    cnt = os.path.join(HERE, f"drill-{tag}.cnt")
    prv = os.path.join(HERE, f"drill-{tag}.prv")
    dmp = os.path.join(HERE, f"drill-{tag}.dmp")
    for p in (cnt, prv, dmp):
        try:
            os.remove(p)
        except OSError:
            pass
    sa, oa = sweep.run([CLI, "enc", sel], data)
    sb, ob = sweep.run([PROBE, "enc", sel], data,
                       env={"LZMESH_COUNT": cnt, "LZMESH_PROV": prv})
    assert sa == "ok" and sb == "ok", (tag, sa, sb)
    ident = (oa == ob)
    sd, od = sweep.run([PROBE, "dec", sel], ob,
                       env={"LZMESH_DUMP": dmp})
    assert sd == "ok", (tag, sd)
    assert od == data, (tag, "roundtrip")
    st, hit, sfail, scan, duel, rd, tc = sweep.parse_count(cnt)
    wins, nwin = parse_wins(prv)
    takes = sweep.parse_takes(dmp)
    live, dead, nS, nR, peek_live = join_liveness2(prv, takes)
    prov, rep_noslot, peek_served = {}, 0, []
    for (m, take, dist, sel_) in takes:
        wl = wins.get(m, [])
        cur = [w for w in wl if w[5] == 0]
        if cur:
            c = cur[0][1]
            prov[c] = prov.get(c, 0) + 1
            if c == 4:
                peek_served.append((m, take, dist, sel_,) + cur[0])
        elif wl:
            c = wl[0][1]
            prov[c] = prov.get(c, 0) + 1
            if c == 4:
                peek_served.append((m, take, dist, sel_,) + wl[0])
        else:
            rep_noslot += 1
    L = [f"tag={tag} n={len(data)} out={len(ob)} ident={ident} "
         f"takes={len(takes)} wins={nwin} duel={duel} tc={tc}"]
    L.append("stores=" + " ".join(f"{CLS[c]}={st.get(c, 0)}"
                                  for c in range(16) if st.get(c, 0)))
    L.append("reads=" + " ".join(f"{CLS[c]}={rd.get(c, 0)}"
                                 for c in range(16) if rd.get(c, 0)))
    L.append("LIVE/DEAD=" + " | ".join(
        f"{CLS[c]}={live.get(c, 0)}/{dead.get(c, 0)}"
        for c in range(16) if live.get(c, 0) + dead.get(c, 0)))
    L.append(f"takes-by-class=" +
             " ".join(f"{CLS[c]}={n}" for c, n in sorted(prov.items()))
             + f" noslot={rep_noslot}")
    L.append(f"peek_live_stores={len(peek_live)} peek_served_takes={len(peek_served)}")
    dd, nD, fired = parse_duel(prv)
    L.append(f"duel-log entries={nD} fired={len(fired)} "
             f"(xcheck tceval={tc[0] if tc else -1} tcfire={tc[2] if tc else -1})")
    # attribute live peek stores (ins == f3pp) to duel outcomes
    kinds = {}
    for (t, s, ins, nrd) in peek_live:
        r = dd.get(ins)
        k = ("r0win" if (r and r[3] and r[4]) else
             "hwin" if (r and r[3] and not r[4]) else
             "curwin" if (r and not r[3]) else "UNK")
        kinds[k] = kinds.get(k, 0) + 1
    L.append("live-peek-by-duel=" + " ".join(f"{k}={v}"
                                             for k, v in sorted(kinds.items())))
    skinds = {}
    for (m, take, dist, sel_, leg, c, q, ln, wd, rx) in peek_served:
        r = dd.get(q)
        k = ("r0win" if (r and r[3] and r[4]) else
             "hwin" if (r and r[3] and not r[4]) else
             "curwin" if (r and not r[3]) else "UNK")
        skinds[k] = skinds.get(k, 0) + 1
    L.append("served-peek-by-duel=" + " ".join(f"{k}={v}"
                                               for k, v in sorted(skinds.items())))
    open(os.path.join(HERE, f"drill-{tag}.sum"), "w").write("\n".join(L) + "\n")
    with open(os.path.join(HERE, f"drill-{tag}.peek.tsv"), "w") as fh:
        fh.write("kind\ttable\tslot\tins\tnreads\tm\ttake\tdist\tsel\tleg\tq\twlen\twdist\n")
        for (t, s, ins, nrd) in peek_live:
            fh.write(f"live\t{t}\t{s}\t{ins}\t{nrd}\t-\t-\t-\t-\t-\t-\t-\t-\n")
        for (m, take, dist, sel_, leg, c, q, ln, wd, rx) in peek_served:
            fh.write(f"served\t-\t-\t-\t-\t{m}\t{take}\t{dist}\t{sel_}\t{leg}\t{q}\t{ln}\t{wd}\n")
    with open(os.path.join(HERE, "PEEKDRILL.tsv"), "a") as fh:
        for (t, s, ins, nrd) in peek_live:
            fh.write(f"{tag}\tlive\t{t}\t{s}\t{ins}\t{nrd}\t-\t-\t-\t-\n")
        for row in peek_served:
            fh.write(f"{tag}\tserved\t-\t-\t-\t-\t" + "\t".join(
                str(x) for x in row[:4]) + "\t" + str(row[4]) + "\t" +
                "\t".join(str(x) for x in row[6:9]) + "\n")
    print("\n".join(L), flush=True)
    return {"tag": tag, "ident": ident, "st": st, "rd": rd, "live": live,
            "dead": dead, "prov": prov, "peek_live": peek_live,
            "peek_served": peek_served, "takes": takes, "duel": duel,
            "tc": tc}


def bench_inputs():
    text = open(os.path.join(CORPUS, "text-256k.bin"), "rb").read()
    mixed = open(os.path.join(CORPUS, "mixed-128k.bin"), "rb").read()
    zeros = open(os.path.join(CORPUS, "zeros-64k.bin"), "rb").read()
    return [("text256k-e09", text, "e09"), ("mixed128k-e09", mixed, "e09"),
            ("zeros64k-e09", zeros, "e09"), ("text256k-e05", text, "e05"),
            ("mixed128k-e05", mixed, "e05")]


def cell_input(cell):
    # cell: <iid>-<selhex>; iid starts s<seed>-
    iid, sel = cell.rsplit("-", 1)
    seed = int(iid.split("-")[0][1:])
    import battery
    for i2, data in battery.corpus_for_seed(seed, "full"):
        if i2 == iid:
            return data, sel
    raise KeyError(cell)


def main():
    sweep.build_aux()
    mode = sys.argv[1]
    if mode == "bench" or not os.path.exists(os.path.join(HERE, "PEEKDRILL.tsv")):
        open(os.path.join(HERE, "PEEKDRILL.tsv"), "w").write(
            "tag\tkind\ttable\tslot\tins\tnreads\tm\ttake\tdist\tsel\tleg\twlen\twdist\n")
    if mode == "bench":
        ok = True
        for tag, data, sel in bench_inputs():
            r = drill_one(tag, data, sel)
            ok = ok and r["ident"]
        print("BENCH-GATE:", "5/5 IDENT" if ok else "SPLIT!", flush=True)
    elif mode == "cells":
        cells = [ln.strip() for ln in open(sys.argv[2]) if ln.strip()]
        for cell in cells:
            data, sel = cell_input(cell)
            drill_one(cell, data, sel)
        print(f"CELLS-DONE {len(cells)}", flush=True)
    else:
        sys.exit("usage: drill.py bench|cells <ids>")


if __name__ == "__main__":
    sys.exit(main())
