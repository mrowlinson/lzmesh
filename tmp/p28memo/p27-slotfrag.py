#!/usr/bin/env python3
"""slotfrag: LWW-fragile sim for slot1x-ever under SPAN-only vs all-writer.

Rules (cls-8 reads only):
  slot1x    skip iff (t,s) ever held value via a prior CLS-8 store
            (xcheck: must match spanfrag.tsv frag/prize-slot1x EXACT)
  slot1xall skip iff (t,s) ever held value via ANY prior S-log writer
Per-table prize split (small/big) + first fragile read per rule:
  read# + slot + base(value/writer-cls) + rule(value/writer-cls).
Usage: python3 slotfrag.py <cellids> <workers> -> slotfrag.tsv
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
RULES = ("slot1x", "slot1xall")


def wdir():
    d = getattr(_tls, "d", None)
    if d is None:
        d = tempfile.mkdtemp(prefix="slotfrag-")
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
    rule_v = {r: {} for r in RULES}
    rule_w = {r: {} for r in RULES}
    seen8 = {}
    seenAll = {}
    reads8 = 0
    frag = {r: 0 for r in RULES}
    prize = {r: 0 for r in RULES}
    prize_small = {r: 0 for r in RULES}
    first = {r: None for r in RULES}
    tot8 = 0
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
                sa = seenAll.get(key)
                skip_all = (sa is not None and ins in sa)
                if sa is None:
                    seenAll[key] = {ins}
                else:
                    sa.add(ins)
                if cls == 8:
                    tot8 += 1
                    s8 = seen8.get(key)
                    skip = {}
                    skip["slot1x"] = (s8 is not None and ins in s8)
                    skip["slot1xall"] = skip_all
                    for r in RULES:
                        if skip[r]:
                            prize[r] += 1
                            if t == "0":
                                prize_small[r] += 1
                        else:
                            rule_v[r][key] = ins
                            rule_w[r][key] = cls
                    if s8 is None:
                        seen8[key] = {ins}
                    else:
                        s8.add(ins)
                else:
                    for r in RULES:
                        rule_v[r][key] = ins
                        rule_w[r][key] = cls
            elif c == "R":
                _, t, s = ln.split()
                key = (t, s)
                if base_w.get(key) != 8:
                    continue
                reads8 += 1
                bv = base_v.get(key)
                bw = base_w.get(key)
                for r in RULES:
                    rv = rule_v[r].get(key)
                    if rv != bv:
                        frag[r] += 1
                        if first[r] is None:
                            first[r] = (reads8, t, s, bv, bw, rv,
                                        rule_w[r].get(key))
            elif c == "C":
                base_v = {}
                base_w = {}
                rule_v = {r: {} for r in RULES}
                rule_w = {r: {} for r in RULES}
    return tot8, reads8, frag, prize, prize_small, first


def fmt_first(f):
    if f is None:
        return "-"
    n, t, s, bv, bw, rv, rw = f
    return f"r{n}@({t},{s}):base={bv}/c{bw}:rule={rv}/c{rw}"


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
        return [tag, f"{sa}/{sb}"] + ["-"] * 10
    ident = "IDENT" if oa == ob else "SPLIT"
    tot8, reads8, frag, prize, psmall, first = sim(prv)
    return ([tag, ident, str(tot8), str(reads8)] +
            [str(frag[r]) for r in RULES] +
            [str(prize[r]) for r in RULES] +
            [str(psmall[r]) for r in RULES] +
            [fmt_first(first[r]) for r in RULES])


def main():
    cells = [ln.strip() for ln in open(sys.argv[1]) if ln.strip()]
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    sweep.build_aux()
    t0 = time.time()
    done = 0
    with open(os.path.join(HERE, "slotfrag.tsv"), "w") as fh:
        fh.write("tag\tident\ttot8\treads8\t" +
                 "\t".join(f"frag-{r}" for r in RULES) + "\t" +
                 "\t".join(f"prize-{r}" for r in RULES) + "\t" +
                 "\t".join(f"psmall-{r}" for r in RULES) + "\t" +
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
