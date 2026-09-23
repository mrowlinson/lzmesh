#!/usr/bin/env python3
"""ENC-BATT-R2: STRUCT direction (oRAW/pCOMP vs oCOMP/pRAW) by size class."""
import json, glob, os, re, sys, subprocess, collections

PR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
sys.path.insert(0, os.path.join(PR, "tests/battery"))
from battery import corpus_for_seed  # noqa: E402
R2 = os.path.join(PR, "results/encbatt-r2")

def enc(cli, sel, data):
    p = subprocess.run([os.path.join(PR, cli), "enc", format(sel, "x")],
                       input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=180)
    return p.stdout

def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    diffs = []
    for f in sorted(glob.glob(os.path.join(R2, "shard*", "findings.jsonl"))):
        for line in open(f):
            d = json.loads(line)
            if d.get("bucket") == "ENC_DIFF":
                diffs.append(d)
    step = max(1, len(diffs) // n)
    samp = diffs[::step][:n]
    print(f"TOTAL={len(diffs)} SAMPLE={len(samp)} step={step}")
    cache = {}
    tab = collections.Counter()
    for d in samp:
        m = re.match(r"s(\d+)-n(\d+)-(\w+)", d["input"])
        seed, size = int(m.group(1)), int(m.group(2))
        sel = int(d["selector"], 16)
        if seed not in cache:
            cache[seed] = {i: b for i, b in corpus_for_seed(seed, "full")}
        data = cache[seed][d["input"]]
        o = enc("oracle_probe", sel, data); p = enc("port_cli", sel, data)
        if o == p:
            tab[("NONREPRO", "")] += 1
            continue
        sc = "n<65" if size < 65 else ("n<5K" if size < 5000 else ("n<66K" if size < 66000 else "n>=66K"))
        if o[:1] != p[:1]:
            tab[(sc, "o%s/p%s" % ("RAW" if o[0] == 0 else "COMP", "RAW" if p[0] == 0 else "COMP"))] += 1
        else:
            tab[(sc, "same-tag")] += 1
    for k in sorted(tab):
        print(f"{k[0]:8s} {k[1]:16s} {tab[k]}")

if __name__ == "__main__":
    main()
