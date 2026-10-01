#!/usr/bin/env python3
"""noh3drill: first-flipped-take drill over noh3-366 DIV cells.

Per cell: base enc (PROV) vs SPANTAB=1 enc -> DIV xcheck; dec both with
DUMP -> takes; first flipped take idx + base/knob (m,take,dist,sel);
base W at m (leg/c/q/len/wdist, relax==0 preferred); nosmall first
fragile read (slot, base-writer, stale-writer); duel cdist via W.q;
SERVE (W.leg==3 and W.c==8) vs CLOBBER(stale class) split.
Xcheck: nosmall frag vs spanfrag.tsv EXACT on roster.
Usage: python3 noh3drill.py <cellids> <workers> -> noh3drill.tsv
"""
import concurrent.futures as cf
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
PROBE = os.path.join(HERE, "p27probe")
_tls = threading.local()


def wdir():
    d = getattr(_tls, "d", None)
    if d is None:
        d = tempfile.mkdtemp(prefix="noh3drill-")
        _tls.d = d
    return d


def cell_input(tag):
    if tag == "text256k-e09":
        return open(os.path.join(CORPUS, "text-256k.bin"), "rb").read(), "e09"
    if tag == "mixed128k-e09":
        return open(os.path.join(CORPUS, "mixed-128k.bin"), "rb").read(), "e09"
    return drill.cell_input(tag)


def nosmall_first(path):
    base_v = {}
    base_w = {}
    rule_v = {}
    rule_w = {}
    nrd = 0
    frag = 0
    first = None
    with open(path) as f:
        for ln in f:
            c = ln[0]
            if c == "S":
                _, t, s, cls, ins = ln.split()
                key = (t, s)
                cls = int(cls)
                ins = int(ins)
                base_v[key] = ins
                base_w[key] = cls
                if cls == 8 and t == "0":
                    pass
                else:
                    rule_v[key] = ins
                    rule_w[key] = cls
            elif c == "R":
                _, t, s = ln.split()
                key = (t, s)
                if base_w.get(key) != 8:
                    continue
                nrd += 1
                bv = base_v.get(key)
                if rule_v.get(key) != bv:
                    frag += 1
                    if first is None:
                        first = (nrd, t, s, bv, base_w.get(key),
                                 rule_v.get(key), rule_w.get(key))
            elif c == "C":
                base_v = {}
                base_w = {}
                rule_v = {}
                rule_w = {}
    return frag, first


def one(tag):
    data, sel = cell_input(tag)
    d = wdir()
    prv = os.path.join(d, "p.tsv")
    db = os.path.join(d, "db.txt")
    dk = os.path.join(d, "dk.txt")
    for p in (prv, db, dk):
        try:
            os.remove(p)
        except OSError:
            pass
    sb, ob = sweep.run([PROBE, "enc", sel], data, timeout=600,
                       env={"LZMESH_PROV": prv})
    sk, ok = sweep.run([PROBE, "enc", sel], data, timeout=600,
                       env={"LZMESH_P26_SPANTAB": "1"})
    if sb != "ok" or sk != "ok":
        return [tag, f"{sb}/{sk}"] + ["-"] * 13
    div = "DIV" if ob != ok else "IDENT"
    tb = tk = None
    rb, _ = sweep.run([PROBE, "dec", sel], ob, timeout=600,
                      env={"LZMESH_DUMP": db})
    rk, _ = sweep.run([PROBE, "dec", sel], ok, timeout=600,
                      env={"LZMESH_DUMP": dk})
    if rb == "ok":
        tb = sweep.parse_takes(db)
    if rk == "ok":
        tk = sweep.parse_takes(dk)
    if tb is None or tk is None:
        return [tag, div, f"dec{rb}/{rk}"] + ["-"] * 12
    n = min(len(tb), len(tk))
    fd = next((i for i in range(n) if tb[i] != tk[i]), None)
    if fd is None and len(tb) != len(tk):
        fd = n
    wins, _ = drill.parse_wins(prv)
    dd, _, _ = drill.parse_duel(prv)
    frag, first = nosmall_first(prv)
    if fd is None:
        return ([tag, div, str(len(tb)), str(len(tk)), "none"] +
                ["-"] * 7 + [str(frag),
                             "-"] + ["-"])
    if fd < len(tb):
        m, t, dist, s_ = tb[fd]
        btake = f"{m}/{t}/{dist}/{s_}"
    else:
        btake = "short"
        m = -1
    if fd < len(tk):
        kt = tk[fd]
        ktake = f"{kt[0]}/{kt[1]}/{kt[2]}/{kt[3]}"
    else:
        ktake = "short"
    wl = wins.get(m, []) if m >= 0 else []
    cur = [w for w in wl if w[5] == 0]
    w = cur[0] if cur else (wl[0] if wl else None)
    if w is not None:
        leg, c, q, ln, wd, rx = w
        wstr = f"{leg}/{c}/{q}/{ln}/{wd}"
        r = dd.get(q)
        cdist = str(r[5]) if r else "-"
    else:
        wstr = "noslot"
        cdist = "-"
        leg, c = -1, -1
    if first is not None:
        nrd, t, s, bv, bw, rv, rw = first
        fstr = f"r{nrd}@({t},{s}):{bv}/c{bw}->stale:{rv}/c{rw}"
    else:
        fstr = "-"
        rw = None
    cls = ("SERVE" if (w is not None and leg == 3 and c == 8)
           else ("CLOBBERc%s" % rw if rw is not None else "UNK"))
    return ([tag, div, str(len(tb)), str(len(tk)), str(fd), btake, ktake,
             wstr, cdist, fstr, str(frag), cls])


def main():
    cells = [ln.strip() for ln in open(sys.argv[1]) if ln.strip()]
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    sweep.build_aux()
    t0 = time.time()
    done = 0
    with open(os.path.join(HERE, "noh3drill.tsv"), "w") as fh:
        fh.write("tag\tdiv\tntb\tntk\tfidx\tbtake\tktake\t"
                 "wlegcqlenwd\tcdist\tfirstfrag\tfrag\tsplit\n")
        with cf.ThreadPoolExecutor(max_workers=workers) as ex:
            for row in ex.map(one, cells):
                fh.write("\t".join(row) + "\n")
                done += 1
                if done % 50 == 0 or done == len(cells):
                    print(f"{done}/{len(cells)} {time.time()-t0:.0f}s",
                          flush=True)
    print(f"DONE {done} {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
