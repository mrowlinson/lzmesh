#!/usr/bin/env python3
"""p25-memo FULL-corpus pin-cell sweep, Tier A+C (counts-only + NOPEEK equiv).

Per battery cell (FULL seeds 0..76 + HOLDOUT 1000..1003 + FRESH 2000..2003,
selectors e00/e01/e05/e09, tier full):
  A: cli enc vs p25probe enc (COUNT-only, no logs) -> IDENT gate + st/rd/
     hit/scan/duel/tc counters; probe dec (DUMP) -> takes.
  C: p25probe enc with LZMESH_P25_NOPEEK=1 -> NOPEEK IDENT/DIV vs base.
Outputs sweepA.tsv (one row/cell). No timing, no oracle, no Air.
"""
import concurrent.futures as cf
import os
import subprocess
import sys
import tempfile
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(WT, "port", "tests", "battery"))
import battery  # noqa: E402

PROBE = os.path.join(HERE, "p25probe")
CLI = os.path.join(HERE, "p25_cli")
CLS = {0: "NONE", 1: "D_POS0", 2: "D_LAZYPRE", 3: "D_N2LIT", 4: "D_PEEK",
       5: "D_SKIP", 6: "D_TAKEM", 7: "D_DRAINPM", 8: "SPAN", 9: "FLOOD",
       10: "SKIPBACK", 11: "WIN2", 12: "G6DIR", 13: "G6SPAN", 14: "G6WIN",
       15: "G6PM"}
SELS = (0xE00, 0xE01, 0xE05, 0xE09)

_tls = threading.local()


def run(cmd, data, env=None, timeout=120):
    e = dict(os.environ)
    if env:
        e.update(env)
    try:
        p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, timeout=timeout, env=e)
    except subprocess.TimeoutExpired:
        return ("timeout", b"")
    if p.returncode == 0:
        return ("ok", p.stdout)
    if p.returncode == 10:
        return ("refused", b"")
    return ("crash", p.stderr[:200])


def wdir():
    d = getattr(_tls, "d", None)
    if d is None:
        d = tempfile.mkdtemp(prefix="p25sweep-")
        _tls.d = d
    return d


def parse_count(path):
    st, hit, sfail, scan, duel, rd, tc = {}, {}, {}, {}, None, {}, None
    try:
        f = open(path)
    except OSError:
        return st, hit, sfail, scan, duel, rd, tc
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
        elif g[0] == "sfail":
            sfail[int(g[1])] = int(g[2])
        elif g[0] == "scan":
            scan[int(g[1])] = (int(g[2]), int(g[3]))
        elif g[0] == "duel":
            duel = tuple(int(x) for x in g[1:])
        elif g[0] == "tc":
            tc = tuple(int(x) for x in g[1:])
    f.close()
    return st, hit, sfail, scan, duel, rd, tc


def parse_takes(path):
    out = []
    try:
        f = open(path)
    except OSError:
        return out
    for ln in f:
        g = ln.split()
        if g and g[0] == "M":
            out.append((int(g[1]) + int(g[2]), int(g[4]), int(g[3]),
                        int(g[5])))
    f.close()
    return out


def one_cell(job):
    cell, data, sel = job
    selhex = format(sel, "x")
    d = wdir()
    cnt = os.path.join(d, "c.tsv")
    cnt2 = os.path.join(d, "c2.tsv")
    dmp = os.path.join(d, "d.tsv")
    for p in (cnt, cnt2, dmp):
        try:
            os.remove(p)
        except OSError:
            pass
    sa, oa = run([CLI, "enc", selhex], data)
    sb, ob = run([PROBE, "enc", selhex], data, env={"LZMESH_COUNT": cnt})
    ident = "NA"
    if sa == "ok" and sb == "ok":
        ident = "IDENT" if oa == ob else "SPLIT"
    elif sa == sb:
        ident = "BOTH-" + sa.upper()
    else:
        ident = f"cli-{sa}/probe-{sb}"
    st, hit, sfail, scan, duel, rd, tc = parse_count(cnt)
    takes, dtakes = [], -1
    if sb == "ok":
        sd, od = run([PROBE, "dec", selhex], ob, env={"LZMESH_DUMP": dmp})
        if sd == "ok":
            takes = parse_takes(dmp)
            dtakes = len(takes)
    sn, on = run([PROBE, "enc", selhex], data,
                 env={"LZMESH_COUNT": cnt2, "LZMESH_P25_NOPEEK": "1"})
    nst, _, _, _, _, _, _ = parse_count(cnt2)
    npeek = "NA"
    if sb == "ok" and sn == "ok":
        npeek = "IDENT" if ob == on else "DIV"
    elif sb == sn:
        npeek = "BOTH-" + sb.upper()
    else:
        npeek = f"base-{sb}/nopeek-{sn}"
    ncw, nnc = "SKIP", "SKIP"
    if sel == 0xE09 and sb == "ok":
        sc, oc = run([PROBE, "enc", selhex], data,
                     env={"LZMESH_P25_NOPEEK_CW": "1"})
        ncw = "IDENT" if (sc == "ok" and oc == ob) else (
            "DIV" if sc == "ok" else f"nopeekcw-{sc}")
        su, ou = run([PROBE, "enc", selhex], data,
                     env={"LZMESH_P25_NOPEEK_NC": "1"})
        nnc = "IDENT" if (su == "ok" and ou == ob) else (
            "DIV" if su == "ok" else f"nopeeknc-{su}")
    hitsum = {c: sum(hit.get((c, l), 0) for l in (1, 2, 3)) for c in range(16)}
    row = [cell, str(len(data)), selhex,
           str(len(ob)) if sb == "ok" else str(sb),
           ident, str(dtakes), npeek, str(nst.get(4, 0)), ncw, nnc]
    row += [str(st.get(c, 0)) for c in range(16)]
    row += [str(rd.get(c, 0)) for c in range(16)]
    row += [str(hitsum[c]) for c in range(16)]
    row += [str(scan.get(c, (0, 0))[0]) for c in range(16)]
    row += [str(scan.get(c, (0, 0))[1]) for c in range(16)]
    row += [str(sum(sfail.get(c, 0) for c in (1, 2, 3)))]
    row += ["/".join(str(x) for x in duel)] if duel else ["-"]
    row += ["/".join(str(x) for x in tc)] if tc else ["-"]
    return row


HEADER = (["cell", "nbytes", "sel", "out", "ident", "takes", "nopeek",
           "nopeek_stPEEK", "nopeek_cw", "nopeek_nc"]
          + [f"st{c}" for c in range(16)] + [f"rd{c}" for c in range(16)]
          + [f"hit{c}" for c in range(16)] + [f"slot{c}" for c in range(16)]
          + [f"slotrd{c}" for c in range(16)] + ["sfail", "duel", "tc"])


def build_aux():
    inc = os.path.join(WT, "port", "include")
    cmd = ["cc", "-O2", "-std=c11", "-Wall", "-I", inc, "-o", CLI,
           os.path.join(WT, "port", "src", "lzmesh_enc.c"),
           os.path.join(WT, "port", "src", "lzmesh_dec.c"),
           os.path.join(WT, "port", "src", "port_cli.c")]
    print("CC p25_cli", flush=True)
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode != 0:
        sys.exit("CLI BUILD FAIL:\n" + p.stderr.decode()[-3000:])
    print("BUILT p25_cli", flush=True)


def main():
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    only = sys.argv[2] if len(sys.argv) > 2 else None
    build_aux()
    jobs = []
    for seed in list(range(77)) + [1000, 1001, 1002, 1003,
                                   2000, 2001, 2002, 2003]:
        for iid, data in battery.corpus_for_seed(seed, "full"):
            for sel in SELS:
                cell = f"{iid}-{format(sel, 'x')}"
                if only and only not in cell:
                    continue
                jobs.append((cell, data, sel))
    print(f"cells={len(jobs)} workers={workers}", flush=True)
    out = os.path.join(HERE, "sweepA.tsv")
    t0 = time.time()
    done = 0
    with open(out, "w") as fh:
        fh.write("\t".join(HEADER) + "\n")
        with cf.ThreadPoolExecutor(max_workers=workers) as ex:
            for row in ex.map(one_cell, jobs):
                fh.write("\t".join(row) + "\n")
                done += 1
                if done % 4000 == 0:
                    el = time.time() - t0
                    print(f"{done}/{len(jobs)} {el:.0f}s", flush=True)
    el = time.time() - t0
    print(f"DONE {done} cells {el:.0f}s -> {out}", flush=True)


if __name__ == "__main__":
    sys.exit(main())
