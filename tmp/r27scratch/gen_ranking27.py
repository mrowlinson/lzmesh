#!/usr/bin/env python3
"""R26 RANKING tables, mechanical (R26 recompute-out vs R26 recompute-out).
Parses the verbatim recompute.py 'gap ranking' lines:
  rank. corpus Llv op: gap% port P [lo-hi] apple A [lo-hi] n=a/b VERDICT
Emits: ranking w/ R25 gap + delta-pp; stability (rel%, gap-share pp, inside/overlap).
"""
import re, sys
TMP = "/Volumes/NVME/lzmesh-cleanroom/waves/wt-r27-r27-matrix/tmp/r27scratch/rankstage"
RGX = re.compile(r"\s*\d+\.\s+(\S+) L(\d) (enc|dec):\s+([+-][\d.]+)% port\s+([\d.]+) \[\s*([\d.]+)-\s*([\d.]+)\] apple\s+([\d.]+) \[\s*([\d.]+)-\s*([\d.]+)\] n=(\d+)/(\d+) (\S+)")
def load(fn):
    d, order = {}, []
    for ln in open(fn):
        m = RGX.match(ln)
        if not m: continue
        c, l, o = m.group(1), m.group(2), m.group(3)
        d[(c, l, o)] = {"gap": float(m.group(4)), "p": float(m.group(5)),
                        "plo": float(m.group(6)), "phi": float(m.group(7)),
                        "a": float(m.group(8)), "alo": float(m.group(9)),
                        "ahi": float(m.group(10)), "na": int(m.group(11)),
                        "nb": int(m.group(12)), "v": m.group(13)}
        order.append((c, l, o))
    return d, order
new, norder = load(f"{TMP}/recompute-out.txt")
old, oorder = load(f"{TMP}/r25-recompute-out.txt")
oldrank = {c: i + 1 for i, c in enumerate(oorder)}
MIB = 1048576
def MB(x): return x * MIB / 1e6
print("## R27 gap ranking (mechanical)")
for i, c in enumerate(norder):
    n, o = new[c], old[c]
    dpp = n["gap"] - o["gap"]
    corp = {"text-256k.bin": "text", "mixed-128k.bin": "mixed", "zeros-64k.bin": "zeros"}[c[0]]
    print(f"{i+1} | {corp} L{c[1]} {c[2]} | {n['p']:.2f} ({n['plo']:.2f}-{n['phi']:.2f}) | {n['a']:.2f} ({n['alo']:.2f}-{n['ahi']:.2f}) | {MB(n['p']):.2f} | {MB(n['a']):.2f} | {n['gap']:+.1f}% | {n['na']}/{n['nb']} | {n['v']} || {o['gap']:+.1f}% (#{oldrank[c]}) | {dpp:+.1f}")
print("\n## R26-tip stability (mechanical)")
for c in norder:
    n, o = new[c], old[c]
    rel = 100 * (n["p"] - o["p"]) / o["p"]
    pp = 100 * (n["p"] - o["p"]) / n["a"]
    inside = o["plo"] <= n["p"] <= o["phi"]
    overlap = not (n["phi"] < o["plo"] or o["phi"] < n["plo"])
    corp = {"text-256k.bin": "text", "mixed-128k.bin": "mixed", "zeros-64k.bin": "zeros"}[c[0]]
    print(f"{corp} L{c[1]} {c[2]}: R27 {n['p']:.2f} ({n['plo']:.2f}-{n['phi']:.2f}) vs R26 {o['p']:.2f} ({o['plo']:.2f}-{o['phi']:.2f}): rel {rel:+.1f}%, gap-share {pp:+.1f}pp, inside {inside}, overlap {overlap} -> {'UNMOVED' if (inside and overlap) else 'CHECK'}")
