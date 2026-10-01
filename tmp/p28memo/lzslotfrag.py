#!/usr/bin/env python3
"""lzslotfrag: LWW-fragile sim for LAZYPRE slot1x-ever, per direct sub-site.

Rules (cls-2 reads only; seen-set fed by ALL cls-2 stores, like the knob):
  slot1x  skip iff (t,s) ever held value via a prior CLS-2 store
          (xcheck: must match lz-gate.tsv frag/prize EXACT on gate)
  s-h3    slot1x but only h3-small stores skipped (knob x3 analog)
  s-h2    slot1x but only h2-big stores skipped (knob x2 analog)
  s-h1    slot1x but only h1-big stores skipped (knob x1 analog)
Site attribution: cls-2 S lines come only from the lazypre-direct call
(one call = one pos, strictly increasing pos across calls); group the
cls-2 S-subsequence into same-ins runs; within a run small->h3, 1st
big->h2, 2nd big->h1. Runs violating [small? big? big?] counted as bad.
First fragile read per rule: read# + slot + base(value/wcls/site) +
rule(value/wcls). Usage: python3 lzslotfrag.py <cellids> <workers>.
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
PROBE = os.path.join(HERE, "..", "p26memo", "p26probe")
_tls = threading.local()
RULES = ("slot1x", "s-h3", "s-h2", "s-h1")
SITE_OF = {"slot1x": None, "s-h3": "h3", "s-h2": "h2", "s-h1": "h1"}


def wdir():
    d = getattr(_tls, "d", None)
    if d is None:
        d = tempfile.mkdtemp(prefix="lzslotfrag-")
        _tls.d = d
    return d


def cell_input(tag):
    if tag == "text256k-e09":
        return open(os.path.join(CORPUS, "text-256k.bin"), "rb").read(), "e09"
    if tag == "mixed128k-e09":
        return open(os.path.join(CORPUS, "mixed-128k.bin"), "rb").read(), "e09"
    return drill.cell_input(tag)


def sim(path):
    base_v = {}
    base_w = {}
    base_site = {}
    rule_v = {r: {} for r in RULES}
    rule_w = {r: {} for r in RULES}
    seen = {}
    reads2 = 0
    frag = {r: 0 for r in RULES}
    prize = {r: 0 for r in RULES}
    first = {r: None for r in RULES}
    tot2 = 0
    bad = 0
    with open(path) as f:
        lines = f.readlines()
    # pass 1: attribute cls-2 S lines to sub-sites via small-anchored
    # groups (every direct call emits h3-small first: pos+3 guard is
    # weakest, so h3 present whenever any store fires; same-pos repeat
    # calls observed, so same-ins runs are NOT call boundaries).
    sidx = [i for i, ln in enumerate(lines) if ln[0] == "S"]
    cls2 = []
    for i in sidx:
        _, t, s, cls, ins = lines[i].split()
        if int(cls) == 2:
            cls2.append((i, t, s, int(ins)))
    site = {}
    groups = []
    cur = None
    for x in cls2:
        if x[1] == "0":
            if cur is not None:
                groups.append(cur)
            cur = [x]
        else:
            if cur is None:
                groups.append([x])  # orphan big: violation, own group
                cur = None
            else:
                cur.append(x)
    if cur is not None:
        groups.append(cur)
    for g in groups:
        smalls = [x for x in g if x[1] == "0"]
        bigs = [x for x in g if x[1] == "1"]
        okshape = (len(smalls) == 1 and len(bigs) <= 2 and
                   len(g) == 1 + len(bigs))
        if not okshape:
            bad += 1
            for x in g:
                site[x[0]] = "h?" + x[1]
        else:
            site[smalls[0][0]] = "h3"
            if len(bigs) >= 1:
                site[bigs[0][0]] = "h2"
            if len(bigs) >= 2:
                site[bigs[1][0]] = "h1"
    # pass 2: replay
    for i, ln in enumerate(lines):
        c = ln[0]
        if c == "S":
            _, t, s, cls, ins = ln.split()
            key = (t, s)
            cls = int(cls)
            ins = int(ins)
            base_v[key] = ins
            base_w[key] = cls
            if cls == 2:
                tot2 += 1
                st = site.get(i, "h??")
                base_site[key] = st
                ss = seen.get(key)
                held = (ss is not None and ins in ss)
                for r in RULES:
                    want = SITE_OF[r]
                    if held and (want is None or want == st):
                        prize[r] += 1
                    else:
                        rule_v[r][key] = ins
                        rule_w[r][key] = cls
                if ss is None:
                    seen[key] = {ins}
                else:
                    ss.add(ins)
            else:
                base_site[key] = None
                for r in RULES:
                    rule_v[r][key] = ins
                    rule_w[r][key] = cls
        elif c == "R":
            _, t, s = ln.split()
            key = (t, s)
            if base_w.get(key) != 2:
                continue
            reads2 += 1
            bv = base_v.get(key)
            bw = base_w.get(key)
            bs = base_site.get(key)
            for r in RULES:
                rv = rule_v[r].get(key)
                if rv != bv:
                    frag[r] += 1
                    if first[r] is None:
                        first[r] = (reads2, t, s, bv, bw, bs, rv,
                                    rule_w[r].get(key))
        elif c == "C":
            base_v = {}
            base_w = {}
            base_site = {}
            rule_v = {r: {} for r in RULES}
            rule_w = {r: {} for r in RULES}
    return tot2, reads2, frag, prize, first, bad


def fmt_first(f):
    if f is None:
        return "-"
    n, t, s, bv, bw, bs, rv, rw = f
    return f"r{n}@({t},{s}):base={bv}/c{bw}/{bs}:rule={rv}/c{rw}"


def one(tag):
    data, sel = cell_input(tag)
    d = wdir()
    prv = os.path.join(d, "p.tsv")
    try:
        os.remove(prv)
    except OSError:
        pass
    sa, oa = sweep.run([sweep.CLI, "enc", sel], data, timeout=600)
    sb, ob = sweep.run([PROBE, "enc", sel], data, timeout=600,
                       env={"LZMESH_PROV": prv})
    if not (sa == "ok" and sb == "ok"):
        return [tag, f"{sa}/{sb}"] + ["-"] * 14
    ident = "IDENT" if oa == ob else "SPLIT"
    tot2, reads2, frag, prize, first, bad = sim(prv)
    return ([tag, ident, str(tot2), str(reads2)] +
            [str(frag[r]) for r in RULES] +
            [str(prize[r]) for r in RULES] +
            [str(bad)] +
            [fmt_first(first[r]) for r in RULES])


def main():
    cells = [ln.strip() for ln in open(sys.argv[1]) if ln.strip()]
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    sweep.build_aux()
    t0 = time.time()
    done = 0
    with open(os.path.join(HERE, "lzslotfrag.tsv"), "w") as fh:
        fh.write("tag\tident\ttot2\treads2\t" +
                 "\t".join(f"frag-{r}" for r in RULES) + "\t" +
                 "\t".join(f"prize-{r}" for r in RULES) + "\t" +
                 "badruns\t" +
                 "\t".join(f"first-{r}" for r in RULES) + "\n")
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
