#!/usr/bin/env python3
"""pgoflip1 anatomy: pooled quantiles + per-run medians + tail intrusion counts."""
import glob, statistics, sys

def load(d, corpus, level, op):
    runs = {}
    for fn in sorted(glob.glob(f"{d}/run*.tsv")):
        vals = []
        with open(fn) as f:
            for line in f:
                if line.startswith("#"):
                    continue
                p = line.rstrip("\n").split("\t")
                if len(p) != 6:
                    continue
                c, lv, o, inb, outb, ns = p[0], int(p[1]), p[2], int(p[3]), int(p[4]), int(p[5])
                if (c, lv, o) != (corpus, level, op) or ns == 0:
                    continue
                mib = (inb if o == "enc" else outb) / 1048576 / (ns / 1e9)
                vals.append(mib)
        runs[fn.rsplit("/", 1)[-1]] = vals
    return runs

def q(v, f):
    v = sorted(v)
    i = (len(v) - 1) * f
    lo, hi = int(i), min(int(i) + 1, len(v) - 1)
    return v[lo] + (v[hi] - v[lo]) * (i - lo)

def anatomy(bd, od, corpus, level, op):
    br, orr = load(bd, corpus, level, op), load(od, corpus, level, op)
    bv = [x for v in br.values() for x in v]
    ov = [x for v in orr.values() for x in v]
    mb, mo = statistics.median(bv), statistics.median(ov)
    b10, b90 = q(bv, .1), q(bv, .9)
    o10, o90 = q(ov, .1), q(ov, .9)
    print(f"== {corpus} L{level} {op} n={len(bv)}/{len(ov)} uplift={(mo-mb)/mb*100:+.2f}%")
    print(f"   base med {mb:.2f} p5 {q(bv,.05):.2f} p10 {b10:.2f} p25 {q(bv,.25):.2f} "
          f"p75 {q(bv,.75):.2f} p90 {b90:.2f} p95 {q(bv,.95):.2f} min {min(bv):.2f} max {max(bv):.2f}")
    print(f"   opt  med {mo:.2f} p5 {q(ov,.05):.2f} p10 {o10:.2f} p25 {q(ov,.25):.2f} "
          f"p75 {q(ov,.75):.2f} p90 {o90:.2f} p95 {q(ov,.95):.2f} min {min(ov):.2f} max {max(ov):.2f}")
    print(f"   gap opt_p10-base_p90 = {o10-b90:+.2f} (base width {b90-b10:.2f}, opt width {o90-o10:.2f})")
    print(f"   intrusion: base samples > opt_p10: {sum(1 for x in bv if x > o10)}/{len(bv)}; "
          f"opt samples < base_p90: {sum(1 for x in ov if x < b90)}/{len(ov)}")
    bm = sorted((statistics.median(v), k) for k, v in br.items())
    om = sorted((statistics.median(v), k) for k, v in orr.items())
    print(f"   base run-medians: " + " ".join(f"{k}={m:.2f}" for m, k in bm))
    print(f"   opt  run-medians: " + " ".join(f"{k}={m:.2f}" for m, k in om))
    print(f"   run-median ranges: base {bm[0][0]:.2f}-{bm[-1][0]:.2f} (span {bm[-1][0]-bm[0][0]:.2f}); "
          f"opt {om[0][0]:.2f}-{om[-1][0]:.2f} (span {om[-1][0]-om[0][0]:.2f})")
    print(f"   run-medians separated: {om[0][0] > bm[-1][0]} (worst-opt-runmed {om[0][0]:.2f} vs best-base-runmed {bm[-1][0]:.2f})")
    bw = [max(v)-min(v) for v in br.values()]
    ow = [max(v)-min(v) for v in orr.values()]
    print(f"   within-run max-min: base mean {statistics.mean(bw):.2f} max {max(bw):.2f}; "
          f"opt mean {statistics.mean(ow):.2f} max {max(ow):.2f}")

if __name__ == "__main__":
    bd, od = sys.argv[1], sys.argv[2]
    for c, l, o in [("mixed-128k.bin", 9, "enc"), ("text-256k.bin", 9, "enc"),
                    ("mixed-128k.bin", 5, "enc"), ("mixed-128k.bin", 1, "enc")]:
        anatomy(bd, od, c, l, o)
