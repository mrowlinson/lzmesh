#!/usr/bin/env python3
"""floodtab: FLOOD knob pin sweep + NOGUARD byte gate + NOSPAN corroboration.

Modes:
  roster <cellids> <workers> : NOFLOOD/NOFH3/NOFH2/NOFH1/FH3ONLY/FH2ONLY/
      FH1ONLY/NOGUARD/NOSPAN byte compares + st9/rd9/hit9/fld -> floodtab.tsv
  noguard <cellids> <workers> : base vs NOGUARD byte compare + fld counts
      -> floodnoguard.tsv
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

SHAPES = [("noflood", {"LZMESH_P26_FLOODTAB": "7"}),
          ("nofh3", {"LZMESH_P26_FLOODTAB": "1"}),
          ("nofh2", {"LZMESH_P26_FLOODTAB": "2"}),
          ("nofh1", {"LZMESH_P26_FLOODTAB": "4"}),
          ("fh3only", {"LZMESH_P26_FLOODTAB": "6"}),
          ("fh2only", {"LZMESH_P26_FLOODTAB": "5"}),
          ("fh1only", {"LZMESH_P26_FLOODTAB": "3"}),
          ("noguard", {"LZMESH_P26_NOGUARD": "1"}),
          ("nospan", {"LZMESH_P26_SPANTAB": "7"})]


def wdir():
    d = getattr(_tls, "d", None)
    if d is None:
        d = tempfile.mkdtemp(prefix="floodtab-")
        _tls.d = d
    return d


def cell_input(tag):
    if tag == "text256k-e09":
        return open(os.path.join(CORPUS, "text-256k.bin"), "rb").read(), "e09"
    if tag == "mixed128k-e09":
        return open(os.path.join(CORPUS, "mixed-128k.bin"), "rb").read(), "e09"
    return drill.cell_input(tag)


def parse_count(path):
    st, rd, hit, fld = {}, {}, {}, None
    try:
        f = open(path)
    except OSError:
        return st, rd, hit, fld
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
        elif g[0] == "fld":
            fld = (int(g[1]), int(g[2]))
    f.close()
    return st, rd, hit, fld


def shape_verdict(sel, data, base, env):
    sx, ox = sweep.run([PROBE, "enc", sel], data, timeout=300, env=env)
    if sx != "ok":
        return f"shape-{sx}"
    return "IDENT" if ox == base else "DIV"


def one_roster(tag):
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
        return [tag, f"{sa}/{sb}"] + ["-"] * (9 + 5)
    ident = "IDENT" if oa == ob else "SPLIT"
    st, rd, hit, fld = parse_count(cnt)
    row = [tag, ident]
    for _, env in SHAPES:
        row.append(shape_verdict(sel, data, ob, env))
    h9 = sum(hit.get((9, l), 0) for l in (1, 2, 3))
    row += [str(len(data)), str(st.get(9, 0)), str(rd.get(9, 0)), str(h9),
            f"{fld[0]}/{fld[1]}" if fld else "-"]
    return row


def one_noguard(tag):
    data, sel = cell_input(tag)
    d = wdir()
    cnt = os.path.join(d, "c.tsv")
    cnt2 = os.path.join(d, "c2.tsv")
    for p in (cnt, cnt2):
        try:
            os.remove(p)
        except OSError:
            pass
    sa, oa = sweep.run([sweep.CLI, "enc", sel], data, timeout=300)
    sb, ob = sweep.run([PROBE, "enc", sel], data, timeout=300,
                       env={"LZMESH_COUNT": cnt})
    if sa != "ok" or sb != "ok":
        return (tag, f"{sa}/{sb}", "-", "-")
    ident = "IDENT" if oa == ob else "SPLIT"
    sx, ox = sweep.run([PROBE, "enc", sel], data, timeout=300,
                       env={"LZMESH_COUNT": cnt2, "LZMESH_P26_NOGUARD": "1"})
    if sx != "ok":
        return (tag, ident, f"shape-{sx}", "-")
    *_, fld = parse_count(cnt2)
    return (tag, ident, "IDENT" if ox == ob else "DIV",
            f"{fld[0]}/{fld[1]}" if fld else "-")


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
    if mode == "roster":
        run_all(one_roster, cells, workers, "floodtab.tsv",
                ["tag", "ident"] + [n for n, _ in SHAPES] +
                ["n", "st9", "rd9", "hit9", "fld"])
    elif mode == "noguard":
        run_all(one_noguard, cells, workers, "floodnoguard.tsv",
                ["tag", "ident", "noguard", "fld"])
    else:
        sys.exit("mode roster|noguard")


if __name__ == "__main__":
    main()
