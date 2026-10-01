#!/usr/bin/env python3
"""p24-memo short-circuit bed: LZMESH_P24_SHORTCUT=1 vs 0.

Knob: at L9, skip the +1 hash probe when r0 force-wins
(r0have && r0len>=3 && r0len>=clen -- first ternary arm, hhave unused).
Provably byte-neutral by construction (slot_best read-only; h-arm
unreachable when r0-arm fires; other hhave uses L5-only/trace-only).
Bed verifies: bytes IDENT + duel decisions IDENT + counts skipped.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
CORPUS = os.path.join(WT, "port", "bench", "corpus")
PROBE = os.path.join(HERE, "p24probe")


def run(cmd, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    return subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=e)


def duel_of(path):
    for ln in open(path):
        f = ln.split()
        if f[0] == "duel":
            return tuple(int(x) for x in f[1:])
    raise AssertionError("no duel row")


def one(data, sel, tag):
    c0 = os.path.join(HERE, f"sc-{tag}-0.tsv")
    c1 = os.path.join(HERE, f"sc-{tag}-1.tsv")
    for p in (c0, c1):
        if os.path.exists(p):
            os.remove(p)
    a = run([PROBE, "enc", sel], data, env={"LZMESH_COUNT": c0})
    b = run([PROBE, "enc", sel], data,
            env={"LZMESH_COUNT": c1, "LZMESH_P24_SHORTCUT": "1"})
    assert a.returncode == 0 and b.returncode == 0, tag
    d0, d1 = duel_of(c0), duel_of(c1)
    # duel = lazy/r0h/hh/r0w/hw/n2w/w9/skip
    # hh differs by construction (skipped probes read hhave=0);
    # decisions lazy/r0w/hw/n2w must be IDENT.
    dec0 = (d0[0], d0[3], d0[4], d0[5])
    dec1 = (d1[0], d1[3], d1[4], d1[5])
    return {"tag": tag, "out": len(a.stdout),
            "ident": a.stdout == b.stdout,
            "dec_ident": dec0 == dec1, "d0": d0, "d1": d1}


def main():
    text = open(os.path.join(CORPUS, "text-256k.bin"), "rb").read()
    mixed = open(os.path.join(CORPUS, "mixed-128k.bin"), "rb").read()
    zeros = open(os.path.join(CORPUS, "zeros-64k.bin"), "rb").read()
    arms = [("text256k", text, "e09"), ("mixed128k", mixed, "e09"),
            ("zeros64k", zeros, "e09"), ("text256k", text, "e05"),
            ("mixed128k", mixed, "e05"),
            ("zeros-n0", b"", "e09"), ("zeros-n1", b"\x00", "e09"),
            ("zeros-n22", b"\x00" * 22, "e09"),
            ("textpre-1000", text[:1000], "e09"),
            ("textpre-1000", text[:1000], "e05")]
    L = []
    n_ident = n_dec = 0
    tot_skip = tot_lazy = 0
    for name, data, sel in arms:
        r = one(data, sel, f"{name}-{sel}")
        n_ident += r["ident"]
        n_dec += r["dec_ident"]
        tot_skip += r["d1"][7]
        tot_lazy += r["d1"][0]
        L.append(f"{r['tag']}: out={r['out']} "
                 f"bytes={'IDENT' if r['ident'] else 'SPLIT'} "
                 f"dec={'IDENT' if r['dec_ident'] else 'SPLIT'} "
                 f"lazy={r['d1'][0]} r0w={r['d1'][3]} hw={r['d1'][4]} "
                 f"n2w={r['d1'][5]} skipped={r['d1'][7]}")
    L.append(f"SUMMARY: bytes {n_ident}/{len(arms)} IDENT, "
             f"decisions {n_dec}/{len(arms)} IDENT, "
             f"skipped={tot_skip} of lazy={tot_lazy} "
             f"({100.0 * tot_skip / max(1, tot_lazy):.3f}%)")
    open(os.path.join(HERE, "short.sum"), "w").write("\n".join(L) + "\n")
    print("\n".join(L), flush=True)


if __name__ == "__main__":
    sys.exit(main())
