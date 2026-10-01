#!/usr/bin/env python3
"""slot1x: SLOT1X knob pin sweep + s27 census + s47-style drill columns.

knobs <cellids> <workers> : base(cli vs probe gate) + SLOT1X 7/1/2/4 byte
    compares + COUNT (st8/rd8/hit8/s27) -> slot1x.tsv
Gates probe==cli IDENT on every cell. LOCAL counts-only, no Air.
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

SHAPES = [("x7", {"LZMESH_P27_SLOT1X": "7"}),
          ("x3", {"LZMESH_P27_SLOT1X": "1"}),
          ("x2", {"LZMESH_P27_SLOT1X": "2"}),
          ("x1", {"LZMESH_P27_SLOT1X": "4"}),
          ("b7", {"LZMESH_P27_SLOT1X": "7", "LZMESH_P27_ALLW": "1"}),
          ("b3", {"LZMESH_P27_SLOT1X": "1", "LZMESH_P27_ALLW": "1"}),
          ("b2", {"LZMESH_P27_SLOT1X": "2", "LZMESH_P27_ALLW": "1"}),
          ("b1", {"LZMESH_P27_SLOT1X": "4", "LZMESH_P27_ALLW": "1"})]


def wdir():
    d = getattr(_tls, "d", None)
    if d is None:
        d = tempfile.mkdtemp(prefix="slot1x-")
        _tls.d = d
    return d


def cell_input(tag):
    if tag == "text256k-e09":
        return open(os.path.join(CORPUS, "text-256k.bin"), "rb").read(), "e09"
    if tag == "mixed128k-e09":
        return open(os.path.join(CORPUS, "mixed-128k.bin"), "rb").read(), "e09"
    return drill.cell_input(tag)


def parse_count(path):
    st, rd, hit, s27 = {}, {}, {}, None
    try:
        f = open(path)
    except OSError:
        return st, rd, hit, s27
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
        elif g[0] == "s27":
            s27 = tuple(int(x) for x in g[1:])
    f.close()
    return st, rd, hit, s27


def one(tag):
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
        return [tag, f"{sa}/{sb}"] + ["-"] * (8 + 9)
    ident = "IDENT" if oa == ob else "SPLIT"
    st, rd, hit, _ = parse_count(cnt)
    row = [tag, ident]
    cens = []
    for name, env in SHAPES:
        c2 = os.path.join(d, f"c-{name}.tsv")
        try:
            os.remove(c2)
        except OSError:
            pass
        e2 = dict(env)
        e2["LZMESH_COUNT"] = c2
        sx, ox = sweep.run([PROBE, "enc", sel], data, timeout=300, env=e2)
        if sx != "ok":
            row.append(f"shape-{sx}")
            cens.append(None)
        else:
            row.append("IDENT" if ox == ob else "DIV")
            _, _, _, s27 = parse_count(c2)
            cens.append(s27)
    h8 = sum(hit.get((8, l), 0) for l in (1, 2, 3))
    row += [str(len(data)), str(st.get(8, 0)), str(rd.get(8, 0)), str(h8),
            str(len(ob))]
    row += ["/".join(str(x) for x in c) if c else "-" for c in cens]
    return row


def main():
    cells = [ln.strip() for ln in open(sys.argv[1]) if ln.strip()]
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    sweep.build_aux()
    t0 = time.time()
    done = 0
    with open(os.path.join(HERE, "slot1x.tsv"), "w") as fh:
        fh.write("tag\tident\t" + "\t".join(n for n, _ in SHAPES) +
                 "\tn\tst8\trd8\thit8\tout\ts27x7\ts27x3\ts27x2\ts27x1\t"
                 "s27b7\ts27b3\ts27b2\ts27b1\n")
        with cf.ThreadPoolExecutor(max_workers=workers) as ex:
            for row in ex.map(one, cells):
                fh.write("\t".join(row) + "\n")
                done += 1
                if done % 100 == 0 or done == len(cells):
                    print(f"{done}/{len(cells)} {time.time()-t0:.0f}s",
                          flush=True)
    print(f"DONE {done} {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
