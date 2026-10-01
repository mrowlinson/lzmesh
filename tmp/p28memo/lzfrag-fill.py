#!/usr/bin/env python3
"""lzfrag: LWW-fragile-read sim for SPAN coverage rules (PROV replay).

Per cell, replays S/R log under 5 rules + base; counts reads seeing a
changed slot value (fragile) + prize (skipped cls-8 stores):
  covG   global 1x/value (knob SPANCOV definition)
  covT   per-table 1x/value
  covS   small-table-only 1x/value (big always stored)
  slot1x per-slot 1x/value (skip if slot ever held value)
  nosmall skip all small-table cls-8 stores (knob SPANTAB=1 definition)
Also: small-table cls-8 stores + distinct values (covS prize exact).
Usage: python3 lzfrag.py <cellids> <workers> [cls] -> lzfrag-fill.tsv
"""
import concurrent.futures as cf
import os
import sys
import tempfile
import threading
import time

import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "p26memo"))
import sweep
import drill

HERE = os.path.dirname(os.path.abspath(__file__))
WT = sweep.WT
CORPUS = os.path.join(WT, "port", "bench", "corpus")
PROBE = os.path.join(HERE, "..", "p26memo", "p26probe")
_tls = threading.local()
RULES = ("covG", "covT", "covS", "slot1x", "nosmall", "micro")
CLS = int(sys.argv[3]) if len(sys.argv) > 3 else 8


def wdir():
    d = getattr(_tls, "d", None)
    if d is None:
        d = tempfile.mkdtemp(prefix="lzfrag-")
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
    base_c = {}
    rule_v = {r: {} for r in RULES}
    seenG = set()
    seenT = ({}, {})  # index by int(table)
    seenS = set()
    seenSlot = {}
    small_stores = 0
    small_vals = set()
    reads8 = 0
    frag = {r: 0 for r in RULES}
    prize = {r: 0 for r in RULES}
    tot8 = 0
    with open(path) as f:
        for ln in f:
            c = ln[0]
            if c == "S":
                _, t, s, cls, ins = ln.split()
                key = (t, s)
                cls = int(cls)
                ins = int(ins)
                old = base_v.get(key)
                base_v[key] = ins
                base_c[key] = cls
                if cls == CLS:
                    tot8 += 1
                    if t == "0":
                        small_stores += 1
                        small_vals.add(ins)
                    skip = {}
                    skip["covG"] = ins in seenG
                    st = seenT[int(t)]
                    skip["covT"] = ins in st
                    skip["covS"] = (t == "0" and ins in seenS)
                    ss = seenSlot.get(key)
                    skip["slot1x"] = (ss is not None and ins in ss)
                    skip["nosmall"] = (t == "0")
                    skip["micro"] = (old == ins)
                    for r in RULES:
                        if skip[r]:
                            prize[r] += 1
                        else:
                            rule_v[r][key] = ins
                    seenG.add(ins)
                    st[ins] = 1
                    if t == "0":
                        seenS.add(ins)
                    if ss is None:
                        seenSlot[key] = {ins}
                    else:
                        ss.add(ins)
                else:
                    for r in RULES:
                        rule_v[r][key] = ins
            elif c == "R":
                _, t, s = ln.split()
                key = (t, s)
                if base_c.get(key) != CLS:
                    continue
                reads8 += 1
                bv = base_v.get(key)
                for r in RULES:
                    if rule_v[r].get(key) != bv:
                        frag[r] += 1
            elif c == "C":
                base_v = {}
                base_c = {}
                rule_v = {r: {} for r in RULES}
    return tot8, reads8, small_stores, len(small_vals), frag, prize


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
        return [tag, f"{sa}/{sb}"] + ["-"] * 13
    ident = "IDENT" if oa == ob else "SPLIT"
    tot8, reads8, sst, sdv, frag, prize = sim(prv)
    return ([tag, ident, str(tot8), str(reads8), str(sst), str(sdv)] +
            [str(frag[r]) for r in RULES] + [str(prize[r]) for r in RULES])


def main():
    cells = [ln.strip() for ln in open(sys.argv[1]) if ln.strip()]
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    sweep.build_aux()
    t0 = time.time()
    done = 0
    with open(os.path.join(HERE, "lzfrag-fill.tsv"), "w") as fh:
        fh.write("tag\tident\ttot8\treads8\tsmall8\tssdistinct\t" +
                 "\t".join(f"frag-{r}" for r in RULES) + "\t" +
                 "\t".join(f"prize-{r}" for r in RULES) + "\n")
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
