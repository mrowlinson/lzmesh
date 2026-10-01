#!/usr/bin/env python3
"""q1drill: parallel compact Tier-B drill for Q1 shadow scope (counts-only).

Per cell: probe==cli IDENT gate, takes, wins, peek_live/peek_served,
live/served-by-duel, duel/tc census. Memory-safe peek-only liveness join.
Usage: python3 q1drill.py <cellids.txt> <workers> ; appends q1peek.tsv etc.
"""
import concurrent.futures as cf
import os
import sys
import tempfile
import threading
import time

import sweep
import drill

HERE = os.path.dirname(os.path.abspath(__file__))
_tls = threading.local()


def wdir():
    d = getattr(_tls, "d", None)
    if d is None:
        d = tempfile.mkdtemp(prefix="q1drill-")
        _tls.d = d
    return d


def peek_liveness(path):
    """Live PEEK stores only: [(table, slot, ins, nreads)]."""
    pend = {}
    live = []
    with open(path) as f:
        for ln in f:
            c = ln[0]
            if c == "S":
                _, t, s, cls, ins = ln.split()
                key = (t, s)
                if key in pend:
                    _, i2, n2 = pend.pop(key)
                    if n2:
                        live.append((key[0], key[1], i2, n2))
                if int(cls) == 4:
                    pend[key] = (4, int(ins), 0)
            elif c == "R":
                _, t, s = ln.split()
                key = (t, s)
                if key in pend:
                    pend[key] = (4, pend[key][1], pend[key][2] + 1)
            elif c == "C":
                for key, (_, i2, n2) in pend.items():
                    if n2:
                        live.append((key[0], key[1], i2, n2))
                pend = {}
    for key, (_, i2, n2) in pend.items():
        if n2:
            live.append((key[0], key[1], i2, n2))
    return live


def kind_of(dd, ins):
    r = dd.get(ins)
    if r and r[3] and r[4]:
        return "r0win"
    if r and r[3] and not r[4]:
        return "hwin"
    if r and not r[3]:
        return "curwin"
    return "UNK"


def drill_compact(tag):
    data, sel = drill.cell_input(tag)
    d = wdir()
    cnt = os.path.join(d, "c.tsv")
    prv = os.path.join(d, "p.tsv")
    dmp = os.path.join(d, "d.tsv")
    for p in (cnt, prv, dmp):
        try:
            os.remove(p)
        except OSError:
            pass
    sa, oa = sweep.run([sweep.CLI, "enc", sel], data, timeout=300)
    sb, ob = sweep.run([sweep.PROBE, "enc", sel], data, timeout=300,
                       env={"LZMESH_COUNT": cnt, "LZMESH_PROV": prv})
    rec = {"tag": tag, "sa": sa, "sb": sb}
    if not (sa == "ok" and sb == "ok"):
        return rec, [], []
    rec["ident"] = (oa == ob)
    rec["out"] = len(ob)
    sd, od = sweep.run([sweep.PROBE, "dec", sel], ob, timeout=300,
                       env={"LZMESH_DUMP": dmp})
    rec["sd"] = sd
    if not (sd == "ok" and od == data):
        return rec, [], []
    st, hit, _, _, duel, rd, tc = sweep.parse_count(cnt)
    wins, nwin = drill.parse_wins(prv)
    takes = sweep.parse_takes(dmp)
    live = peek_liveness(prv)
    dd, nD, fired = drill.parse_duel(prv)
    served = []
    for (m, take, dist, sel_) in takes:
        wl = wins.get(m, [])
        cur = [w for w in wl if w[5] == 0]
        w0 = cur[0] if cur else (wl[0] if wl else None)
        if w0 is not None and w0[1] == 4:
            served.append((m, take, dist, sel_) + w0)
    lk = {}
    for (t, s, ins, nrd) in live:
        k = kind_of(dd, ins)
        lk[k] = lk.get(k, 0) + 1
    sk = {}
    srows = []
    for (m, take, dist, sel_, leg, c, q, ln, wd, rx) in served:
        k = kind_of(dd, q)
        sk[k] = sk.get(k, 0) + 1
        r = dd.get(q)
        if r:
            pos, r0h, hh, chal, cis, cdist, tcs = r
        else:
            pos, r0h, hh, chal, cis, cdist, tcs = (-1,) * 7
        srows.append((m, take, dist, sel_, leg, q, ln, wd,
                      k, pos, r0h, hh, chal, cis, cdist, tcs,
                      int(q in fired)))
    rec.update({
        "n": len(data), "takes": len(takes), "wins": nwin,
        "st4": st.get(4, 0), "rd4": rd.get(4, 0),
        "hit4": sum(hit.get((4, l), 0) for l in (1, 2, 3)),
        "live": len(live), "served": len(served),
        "lcur": lk.get("curwin", 0), "lhw": lk.get("hwin", 0),
        "lr0": lk.get("r0win", 0), "lunk": lk.get("UNK", 0),
        "scur": sk.get("curwin", 0), "shw": sk.get("hwin", 0),
        "sr0": sk.get("r0win", 0), "sunk": sk.get("UNK", 0),
        "duel": "/".join(str(x) for x in duel) if duel else "-",
        "tc": "/".join(str(x) for x in tc) if tc else "-",
        "nD": nD, "fired": len(fired),
    })
    drows = []
    if len(served) == 0:
        for ins, r in dd.items():
            pos, r0h, hh, chal, cis, cdist, tcs = r
            drows.append((ins, pos, r0h, hh, chal, cis, cdist, tcs,
                          int(ins in fired)))
    return rec, srows, drows


PEEK_HDR = ("tag\tsa\tsb\tident\tout\tsd\tn\ttakes\twins\tst4\trd4\t"
            "hit4\tlive\tserved\tlcur\tlhw\tlr0\tlunk\tscur\tshw\t"
            "sr0\tsunk\tduel\ttc\tnD\tfired\n")
SERV_HDR = ("tag\tm\ttake\tdist\tsel\tleg\tq\twlen\twdist\tkind\t"
            "pos\tr0h\thh\tchal\tcis\tcdist\ttcs\tfired\n")
DUEL_HDR = "tag\tins\tpos\tr0h\thh\tchal\tcis\tcdist\ttcs\tfired\n"


def main():
    cells = [ln.strip() for ln in open(sys.argv[1]) if ln.strip()]
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    sweep.build_aux()
    for p, h in (("q1peek.tsv", PEEK_HDR), ("q1served.tsv", SERV_HDR),
                 ("q1duel0.tsv", DUEL_HDR)):
        if not os.path.exists(os.path.join(HERE, p)):
            open(os.path.join(HERE, p), "w").write(h)
    t0 = time.time()
    done = 0
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(drill_compact, c): c for c in cells}
        for fu in cf.as_completed(futs):
            rec, srows, drows = fu.result()
            with open(os.path.join(HERE, "q1peek.tsv"), "a") as fh:
                fh.write("\t".join(str(rec.get(k, "-")) for k in
                         PEEK_HDR.strip().split("\t")) + "\n")
            if srows:
                with open(os.path.join(HERE, "q1served.tsv"), "a") as fh:
                    for r in srows:
                        fh.write(rec["tag"] + "\t" +
                                 "\t".join(str(x) for x in r) + "\n")
            if drows:
                with open(os.path.join(HERE, "q1duel0.tsv"), "a") as fh:
                    for r in drows:
                        fh.write(rec["tag"] + "\t" +
                                 "\t".join(str(x) for x in r) + "\n")
            done += 1
            if done % 25 == 0 or done == len(cells):
                el = time.time() - t0
                print(f"{done}/{len(cells)} {el:.0f}s", flush=True)
    print(f"DONE {done} {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
