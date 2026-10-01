#!/usr/bin/env python3
"""p23-memo proactive: encoder scope-class grid (take/no-take boundary).

Single implanted match of len L at dist Dc in text context (mid-text scan
p = P0+k*37). Read per side via decode-dump: TAKE (M@p d=Dc t=L) vs LIT
(no M@p, p uncovered) in C-routed blocks. Port-screen, oracle-confirm.
Distinguishes scope classes: min-len floor, dist-dependent take boundary.
"""
import csv
import os
import random
import sys

import trap

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "scope.tsv")
K = 24


def build_scope(k, L, Dc):
    base = trap.gettext()
    p = trap.P0 + k * 37
    rng = random.Random(5000 + k)
    S = bytearray(rng.randrange(256) for _ in range(L + 1))
    buf = bytearray(base)
    buf[p - Dc:p - Dc + L + 1] = S
    buf[p:p + L] = S[0:L]
    buf[p + L] = (S[L] + 1) & 0xFF
    assert bytes(buf[p:p + L]) == bytes(buf[p - Dc:p - Dc + L])
    return bytes(buf), p


def classify1(ms, p, L, Dc):
    mat = [m for m in ms if m[0] == p]
    cover = [m for m in ms if m[0] < p < m[0] + m[2]]
    if cover:
        m = cover[0]
        return f"INVALID-covered@{m[0]}+{m[2]}", ""
    if mat:
        m = mat[0]
        if m[1] == Dc and m[2] == L:
            return "TAKE", f"d={m[1]} take={m[2]} sel={m[3]}"
        return f"OTHER-M@{p}d{m[1]}t{m[2]}s{m[3]}", ""
    return "LIT", ""


def run_cell(L, Dc):
    for k in range(K):
        data, p = build_scope(k, L, Dc)
        po = trap.enc_side(trap.PORT_CLI, data)
        pdec, pms = trap.dump_takes(po, "s")
        assert pdec == data, "port roundtrip"
        pv, pdet = classify1(pms, p, L, Dc)
        if pv.startswith("INVALID") or pv.startswith("OTHER"):
            continue
        if trap.block_at(trap.walk(po), p) != "C":
            continue
        oo = trap.enc_side(trap.ORACLE, data)
        odec, oms = trap.dump_takes(oo, "s2")
        assert odec == data, "oracle roundtrip"
        ov, odet = classify1(oms, p, L, Dc)
        return {"tries": k + 1, "seed": k, "pos": p, "port": pv,
                "pdet": pdet, "orac": ov, "odet": odet,
                "plen": len(po), "olen": len(oo)}
    return {"tries": K, "seed": -1, "pos": -1, "port": "NO-CONTROL",
            "pdet": "", "orac": "?", "odet": "", "plen": 0, "olen": 0}


def main():
    fh = open(OUT, "w")
    fh.write("L\tDc\ttries\tseed\tpos\tport\tpdet\torac\todet\tplen\tolen\n")
    print("L Dc tries seed pos port orac pdet odet", flush=True)
    for L in [2, 3, 4, 5, 6, 8, 12]:
        for Dc in [16, 128, 1024, 2048, 8192, 32768]:
            r = run_cell(L, Dc)
            fh.write(f"{L}\t{Dc}\t{r['tries']}\t{r['seed']}\t{r['pos']}\t{r['port']}\t{r['pdet']}\t{r['orac']}\t{r['odet']}\t{r['plen']}\t{r['olen']}\n")
            fh.flush()
            print(f"{L} {Dc} {r['tries']} {r['seed']} {r['pos']} {r['port']} {r['orac']} {r['pdet']} {r['odet']}", flush=True)
    fh.close()
    print("WROTE " + OUT, flush=True)


if __name__ == "__main__":
    sys.exit(main())
