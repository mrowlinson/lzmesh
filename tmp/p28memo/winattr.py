#!/usr/bin/env python3
"""winattr: window attribution for noh3 UNK + noslot cells (PROV replay).

Per cell (base PROV vs SPANTAB=1 PROV, p27probe): DIV xcheck; paired
R/W-lockstep replay (S lines update per-arm tables freely): first R
read whose value differs (live-first-fragile: R#, slot, base val/c,
knob val/c, enclosing window per arm) + first W line that differs
(divergent window: pos, base W, knob W) + W-at-m per arm (m =
first-flipped take pos from noh3drill row).
Usage: python3 winattr.py <cellids> <workers> -> winattr.tsv
"""
import concurrent.futures as cf
import csv
import os
import sys
import tempfile
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "p26memo"))
import sweep  # noqa: E402
import drill  # noqa: E402

WT = sweep.WT
CORPUS = os.path.join(WT, "port", "bench", "corpus")
PROBE = os.path.join(HERE, "..", "p27memo", "p27probe")
KNOB = {"LZMESH_P26_SPANTAB": "1"}
_tls = threading.local()


def wdir():
    d = getattr(_tls, "d", None)
    if d is None:
        d = tempfile.mkdtemp(prefix="winattr-")
        _tls.d = d
    return d


def cell_input(tag):
    if tag == "text256k-e09":
        return open(os.path.join(CORPUS, "text-256k.bin"), "rb").read(), "e09"
    if tag == "mixed128k-e09":
        return open(os.path.join(CORPUS, "mixed-128k.bin"), "rb").read(), "e09"
    return drill.cell_input(tag)


def paired(path_b, path_k):
    vb, wb, vk, wk = {}, {}, {}, {}
    lb = [ln.split() for ln in open(path_b)]
    lk = [ln.split() for ln in open(path_k)]
    ib = ik = 0
    nb = len(lb)
    nk = len(lk)
    win_b = win_k = None
    first_r = None
    first_w = None
    ridx = 0

    def consume_S(g, v, w):
        v[(g[1], g[2])] = int(g[4])
        w[(g[1], g[2])] = int(g[3])

    while ib < nb and ik < nk and (first_r is None or first_w is None):
        gb, gk = lb[ib], lk[ik]
        if gb[0] == "S":
            consume_S(gb, vb, wb)
            ib += 1
            continue
        if gk[0] == "S":
            consume_S(gk, vk, wk)
            ik += 1
            continue
        if gb[0] == "C" or gk[0] == "C":
            # clear: mirror in both (streams share prefix; advance both
            # past C, clearing both tables)
            if gb[0] == "C":
                vb, wb = {}, {}
                ib += 1
            if gk[0] == "C":
                vk, wk = {}, {}
                ik += 1
            continue
        # R/W/F/D pairing: advance in lockstep while types match
        if gb[0] != gk[0]:
            if first_w is None:
                first_w = ("TYPEDIV", ridx, win_b, win_k,
                           " ".join(gb), " ".join(gk))
            break
        if gb[0] == "R":
            ridx += 1
            key = (gb[1], gb[2])
            if (gb[1], gb[2]) != (gk[1], gk[2]):
                if first_w is None:
                    first_w = ("RDIV", ridx, win_b, win_k,
                               " ".join(gb), " ".join(gk))
                break
            if first_r is None and vb.get(key) != vk.get(key):
                first_r = (ridx, key, vb.get(key), wb.get(key),
                           vk.get(key), wk.get(key), win_b, win_k)
            ib += 1
            ik += 1
        elif gb[0] == "W":
            wbpos = (int(gb[1]), int(gb[2]), int(gb[3]))
            wkpos = (int(gk[1]), int(gk[2]), int(gk[3]))
            if first_w is None and (gb != gk):
                first_w = ("WDIV", ridx, wbpos, wkpos,
                           " ".join(gb[1:]), " ".join(gk[1:]))
            win_b, win_k = wbpos, wkpos
            ib += 1
            ik += 1
        else:
            # D/F lines: advance paired, ignore content
            ib += 1
            ik += 1
    return first_r, first_w


def fmt_r(r):
    if r is None:
        return "-"
    n, key, bv, bw, kv, kw, wb, wk = r
    sb = "-" if wb is None else f"{wb[0]}/{wb[1]}/{wb[2]}"
    sk = "-" if wk is None else f"{wk[0]}/{wk[1]}/{wk[2]}"
    return (f"R{n}@({key[0]},{key[1]}):base={bv}/c{bw}:win{sb}:"
            f"knob={kv}/c{kw}:win{sk}")


def fmt_w(wd):
    if wd is None:
        return "-"
    kind, ridx, wb, wk, sb, sk = wd
    return f"{kind}@R{ridx}:base[{sb}]:knob[{sk}]"


def fmt_watm(wlist):
    if not wlist:
        return "noslot"
    return "+".join(f"{a}/{b}/{c}/{d}/{e}" for a, b, c, d, e in wlist)


def w_at(path, m):
    out = []
    with open(path) as f:
        for ln in f:
            if ln.startswith("W "):
                g = ln.split()
                if int(g[1]) == m:
                    out.append((int(g[2]), int(g[3]), int(g[4]),
                                int(g[5]), int(g[6])))
    return out


def one(tag, brow):
    data, sel = cell_input(tag)
    d = wdir()
    pb = os.path.join(d, "pb.tsv")
    pk = os.path.join(d, "pk.tsv")
    for p in (pb, pk):
        try:
            os.remove(p)
        except OSError:
            pass
    sb, ob = sweep.run([PROBE, "enc", sel], data, timeout=600,
                       env={"LZMESH_PROV": pb})
    sk, ok = sweep.run([PROBE, "enc", sel], data, timeout=600,
                       env={"LZMESH_PROV": pk, **KNOB})
    if sb != "ok" or sk != "ok":
        return [tag, f"{sb}/{sk}"] + ["-"] * 7
    div = "DIV" if ob != ok else "IDENT"
    bt = brow["btake"]
    kt = brow["ktake"]
    m = int(bt.split("/")[0]) if bt != "short" else -1
    km = int(kt.split("/")[0]) if kt != "short" else -1
    mm = m if m >= 0 else km
    first_r, first_w = paired(pb, pk)
    return [tag, div, brow["fidx"], brow["btake"], brow["ktake"],
            brow["firstfrag"], fmt_r(first_r), fmt_w(first_w),
            fmt_watm(w_at(pb, mm)), fmt_watm(w_at(pk, mm))]


def main():
    cells = [ln.strip() for ln in open(sys.argv[1]) if ln.strip()]
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    drill_rows = {}
    with open(os.path.join(HERE, "..", "p27memo", "noh3drill.tsv")) as f:
        for row in csv.DictReader(f, delimiter="\t"):
            drill_rows[row["tag"]] = row
    sweep.build_aux()
    t0 = time.time()
    done = 0
    with open(os.path.join(HERE, "winattr.tsv"), "w") as fh:
        fh.write("tag\tdiv\tfidx\tbtake\tktake\tsimfirst\t"
                 "liveR\tliveW\tbaseWatm\tknobWatm\n")
        with cf.ThreadPoolExecutor(max_workers=workers) as ex:
            futs = {ex.submit(one, t, drill_rows[t]): t for t in cells}
            for fu in cf.as_completed(futs):
                fh.write("\t".join(fu.result()) + "\n")
                done += 1
                print(f"{done}/{len(cells)} {time.time()-t0:.0f}s",
                      flush=True)
    print(f"DONE {done} {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
