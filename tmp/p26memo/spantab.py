#!/usr/bin/env python3
"""spantab: SPAN knob pin sweep + COUNT features + guard census.

Modes:
  knobs <cellids> <workers> : base + SPANCOV + SPANTAB 6/5/3/4/2/1 byte
      compares + COUNT (st/rd/hit/duel/tc/cov/g26) -> spantab.tsv
  guard <cellids> <workers> : base-only guard census (g26) -> spanguard.tsv
Gates probe==cli IDENT on every cell.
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
WT = sweep.WT
CORPUS = os.path.join(WT, "port", "bench", "corpus")
PROBE = os.path.join(HERE, "p26probe")
_tls = threading.local()

SHAPES = [("cov", {"LZMESH_P26_SPANCOV": "1"}),
          ("h3only", {"LZMESH_P26_SPANTAB": "6"}),
          ("h2only", {"LZMESH_P26_SPANTAB": "5"}),
          ("h1only", {"LZMESH_P26_SPANTAB": "3"}),
          ("noh1", {"LZMESH_P26_SPANTAB": "4"}),
          ("noh2", {"LZMESH_P26_SPANTAB": "2"}),
          ("noh3", {"LZMESH_P26_SPANTAB": "1"})]


def wdir():
    d = getattr(_tls, "d", None)
    if d is None:
        d = tempfile.mkdtemp(prefix="spantab-")
        _tls.d = d
    return d


def cell_input(tag):
    if tag == "text256k-e09":
        return open(os.path.join(CORPUS, "text-256k.bin"), "rb").read(), "e09"
    return drill.cell_input(tag)


def parse_count(path):
    st, rd, hit, duel, tc, cov, g26 = {}, {}, {}, None, None, None, None
    try:
        f = open(path)
    except OSError:
        return st, rd, hit, duel, tc, cov, g26
    for ln in f:
        g = ln.split()
        if not g:
            continue
        if g[0] == "st":
            st[int(g[1])] = int(g[2])
        elif g[0] == "rd":
            rd[int(g[1])] = int(g[2])
        elif g[0] == "hit":
            hit[(int(g[1]), int(g[2]))] = int(g[3])
        elif g[0] == "duel":
            duel = tuple(int(x) for x in g[1:])
        elif g[0] == "tc":
            tc = tuple(int(x) for x in g[1:])
        elif g[0] == "cov":
            cov = (int(g[1]), int(g[2]))
        elif g[0] == "g26":
            g26 = tuple(int(x) for x in g[1:])
    f.close()
    return st, rd, hit, duel, tc, cov, g26


def one_knob(tag):
    data, sel = cell_input(tag)
    d = wdir()
    cnt = os.path.join(d, "c.tsv")
    try:
        os.remove(cnt)
    except OSError:
        pass
    sa, oa = sweep.run([sweep.CLI, "enc", sel], data, timeout=300)
    sb, ob = sweep.run([PROBE, "enc", sel], data, timeout=300,
                       env={"LZMESH_COUNT": cnt})
    if sa != "ok" or sb != "ok":
        return [tag, f"{sa}/{sb}"] + ["-"] * (7 + 9)
    ident = "IDENT" if oa == ob else "SPLIT"
    st, rd, hit, duel, tc, cov, g26 = parse_count(cnt)
    row = [tag, ident]
    for name, env in SHAPES:
        e2 = dict(env)
        sx, ox = sweep.run([PROBE, "enc", sel], data, timeout=300, env=e2)
        if sx != "ok":
            row.append(f"shape-{sx}")
        else:
            row.append("IDENT" if ox == ob else "DIV")
    h8 = sum(hit.get((8, l), 0) for l in (1, 2, 3))
    row += [str(len(data)), str(st.get(8, 0)), str(rd.get(8, 0)), str(h8),
            "/".join(str(x) for x in duel) if duel else "-",
            "/".join(str(x) for x in tc) if tc else "-",
            f"{cov[0]}/{cov[1]}" if cov else "-",
            "/".join(str(x) for x in g26) if g26 else "-",
            str(len(ob))]
    return row


def one_guard(tag):
    data, sel = cell_input(tag)
    d = wdir()
    cnt = os.path.join(d, "c.tsv")
    try:
        os.remove(cnt)
    except OSError:
        pass
    sa, oa = sweep.run([sweep.CLI, "enc", sel], data, timeout=300)
    sb, ob = sweep.run([PROBE, "enc", sel], data, timeout=300,
                       env={"LZMESH_COUNT": cnt})
    if sa != "ok" or sb != "ok":
        return (tag, f"{sa}/{sb}", "-")
    ident = "IDENT" if oa == ob else "SPLIT"
    *_, g26 = parse_count(cnt)
    return (tag, ident, "/".join(str(x) for x in g26) if g26 else "-")


def run_all(fn, cells, workers, out, header):
    t0 = time.time()
    done = 0
    with open(os.path.join(HERE, out), "w") as fh:
        fh.write("\t".join(header) + "\n")
        with cf.ThreadPoolExecutor(max_workers=workers) as ex:
            for row in ex.map(fn, cells):
                fh.write("\t".join(row) + "\n")
                done += 1
                if done % 500 == 0 or done == len(cells):
                    print(f"{done}/{len(cells)} {time.time()-t0:.0f}s",
                          flush=True)
    print(f"DONE {done} {time.time()-t0:.0f}s", flush=True)


def main():
    mode = sys.argv[1]
    cells = [ln.strip() for ln in open(sys.argv[2]) if ln.strip()]
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    sweep.build_aux()
    if mode == "knobs":
        run_all(one_knob, cells, workers, "spantab.tsv",
                ["tag", "ident"] + [n for n, _ in SHAPES] +
                ["n", "st8", "rd8", "hit8", "duel", "tc", "cov", "g26", "out"])
    elif mode == "guard":
        run_all(one_guard, cells, workers, "spanguard.tsv",
                ["tag", "ident", "g26"])
    else:
        sys.exit("mode knobs|guard")


if __name__ == "__main__":
    main()
