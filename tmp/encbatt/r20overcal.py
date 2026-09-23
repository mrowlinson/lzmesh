#!/usr/bin/env python3
"""R20 OVERCAL: u21 over-fire gate calibration (ARCH-OVER leg). OVER 125
(o RAW) vs contrast both-COMP1 same-p-shape (o COMP): input-byte +
struct features, 1D/2D separation. Out: r20work/overcal.log"""
import glob
import json
import subprocess
from collections import Counter

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = ROOT + "/tmp/portrepo"
WORK = ROOT + "/tmp/encbatt/r20work"
EB = ROOT + "/tmp/encbatt"
R19 = PORT + "/results/encbatt-r19"
SJ = EB + "/r16work/struct.jsonl"


def feats(vec):
    s = open(vec, "rb").read()
    n = len(s)
    nz = [(i, b) for i, b in enumerate(s) if b != 0]
    runs = []
    cur = 0
    for b in s:
        if b == 0:
            cur += 1
        else:
            runs.append(cur)
            cur = 0
    runs.append(cur)
    return {"n": n, "k": len(nz), "pos": [i for i, _ in nz],
            "vals": [b for _, b in nz],
            "maxzero": max(runs) if runs else 0,
            "headzero": runs[0] if runs else 0,
            "tailzero": runs[-1] if runs else 0,
            "maxpos": max([i for i, _ in nz]) if nz else -1,
            "minpos": min([i for i, _ in nz]) if nz else -1}


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/overcal.log", "w")

    def w(s):
        log.write(s + "\n")
        print(s, flush=True)

    rows = [json.loads(l) for l in open(SJ)]

    def single(b):
        return b[0] if len(b) == 1 else None

    over = [r for r in rows if single(r["o"]) and single(r["o"]).get("tag") == "RAW"
            and single(r["p"]) and single(r["p"]).get("tag") == "COMP"]
    cont = [r for r in rows if single(r["o"]) and single(r["o"]).get("tag") == "COMP"
            and single(r["p"]) and single(r["p"]).get("tag") == "COMP"
            and (single(r["p"])["tok"], single(r["p"])["len"],
                 single(r["p"])["lit"], single(r["p"])["dist"]) in
            ((2, 1, 3, 0), (2, 2, 3, 0))]
    w("OVER=%d CONTRAST=%d" % (len(over), len(cont)))
    FO = []
    for r in over:
        v = glob.glob("%s/shard*/vectors/%s-%s.bin" % (R19, r["input"], r["selector"]))
        if not v:
            continue
        f = feats(v[0])
        f["lv"] = r["selector"]
        f["cls"] = "OVER"
        FO.append(f)
    FC = []
    for r in cont:
        v = glob.glob("%s/shard*/vectors/%s-%s.bin" % (R19, r["input"], r["selector"]))
        if not v:
            continue
        f = feats(v[0])
        f["lv"] = r["selector"]
        f["cls"] = "CONT"
        FC.append(f)
    w("vec OVER=%d CONT=%d" % (len(FO), len(FC)))
    w("OVER k: %s" % Counter(f["k"] for f in FO))
    w("CONT k: %s" % Counter(f["k"] for f in FC))
    w("OVER n: %s" % Counter(f["n"] for f in FO))
    w("CONT n: %s" % Counter(f["n"] for f in FC))
    w("OVER maxpos: %s" % Counter(f["maxpos"] for f in FO))
    w("CONT maxpos: %s" % Counter(f["maxpos"] for f in FC).most_common(12))
    w("OVER tailzero: %s" % Counter(f["tailzero"] for f in FO))
    w("CONT tailzero: %s" % Counter(f["tailzero"] for f in FC).most_common(12))
    w("OVER headzero: %s" % Counter(f["headzero"] for f in FO))
    w("CONT headzero: %s" % Counter(f["headzero"] for f in FC).most_common(12))
    w("OVER maxzero: %s" % Counter(f["maxzero"] for f in FO))
    w("CONT maxzero: %s" % Counter(f["maxzero"] for f in FC).most_common(12))
    # 1D sweep on numeric features: best threshold err
    ALL = FO + FC
    for key in ("n", "k", "maxpos", "minpos", "tailzero", "headzero", "maxzero"):
        vals = sorted(set(f[key] for f in ALL))
        best = (len(ALL), None, None)
        for t in vals:
            for direction in ("le", "ge"):
                err = 0
                for f in ALL:
                    predOVER = (f[key] <= t) if direction == "le" else (f[key] >= t)
                    isOVER = f["cls"] == "OVER"
                    if predOVER != isOVER:
                        err += 1
                if err < best[0]:
                    best = (err, t, direction)
        w("1D %s: best err=%d/%d t=%s %s" % (key, best[0], len(ALL), best[1], best[2]))
    # joint: OVER examples vs CONT examples (same n)
    w("OVER sample: %s" % [(f["n"], f["k"], f["pos"], f["lv"]) for f in FO[:8]])
    w("CONT sample: %s" % [(f["n"], f["k"], f["pos"], f["lv"]) for f in FC[:8]])
    log.close()


if __name__ == "__main__":
    main()
