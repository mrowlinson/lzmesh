#!/usr/bin/env python3
"""summarize.py — headline %s + throughput variance across profile runs.

Usage: python3 summarize.py <rundir1> [<rundir2> ...]  (each holds tag.sample + tag.log)
Prints median (p10-p90) per (tag, metric); writes variance.tsv next to run1's
parent. Metric defs match HOTSPOTS.md sec4/sec6 (getenv = getenv tot%).
n=5: p10-p90 band = min-max (nearest-rank).
"""
import os
import re
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from parse_sample import parse2  # noqa: E402

TAGS = [
    "enc-e09-s21-alphabet", "enc-e09-g4-textlike", "enc-e09-g1-sparse",
    "enc-e05-s21-alphabet", "enc-e01-s22-alphabet", "enc-e00-s24-alphabet",
    "dec-e09-s21-alphabet", "dec-e09-g4-textlike", "dec-e09-g1-sparse",
    "dec-e01-s22-alphabet", "dec-e00-s24-alphabet", "dec-e05-s21-alphabet",
]

# (metric, func, which) — which: self|tot
ENC_METRICS = [
    ("getenv", "getenv", "tot"),
    ("u37_parse", "lzmesh_u37_parse", "self"),
    ("h3_huf_block", "lzmesh_h3_huf_block", "self"),
    ("pack1_solve", "lzmesh_pack1_solve", "self"),
    ("u37_owned", "lzmesh_u37_owned", "self"),
    ("v2sm_deal", "lzmesh_v2sm_deal", "self"),
    ("u35_emit_inner", "lzmesh_u35_emit_inner", "self"),
    ("u35_lengths", "lzmesh_u35_lengths", "self"),
    ("u35_lengths_tot", "lzmesh_u35_lengths", "tot"),
    ("s2_mx_best", "lzmesh_s2_mx_best", "self"),
    ("s2_mx_best_tot", "lzmesh_s2_mx_best", "tot"),
    ("g1_build", "lzmesh_g1_build", "self"),
]
DEC_METRICS = [
    ("decode_sym", "lz_u6h_decode_sym", "self"),
    ("replay", "lz_u3_replay", "self"),
    ("dist_resolve", "lz_u3_dist_resolve", "self"),
    ("substream", "lz_u6h_substream", "self"),
]

LOG_RE = re.compile(r"ms_per_op=(\S+) MB_s=(\S+)")


def band(xs):
    s = sorted(xs)
    med = statistics.median(s)
    p10 = s[max(0, (len(s) * 10 + 99) // 100 - 1)]
    p90 = s[min(len(s) - 1, (len(s) * 90 + 99) // 100 - 1)]
    return med, p10, p90


def func_pct(agg, total, func, which):
    selfc = tot = 0
    for (f, _b), (s, t, _p, _k) in agg.items():
        if f == func or f.split(" ")[0] == func:
            selfc += s
            tot += t
    v = selfc if which == "self" else tot
    return 100.0 * v / total if total else 0.0


def main(argv):
    rundirs = argv[1:]
    if not rundirs:
        print("usage: summarize.py <rundir> [<rundir> ...]")
        return 2
    # per (tag, metric) -> [values]; per tag -> [(ms, mbs)]
    vals = {}
    tput = {}
    for rd in rundirs:
        for tag in TAGS:
            sp = os.path.join(rd, tag + ".sample")
            lp = os.path.join(rd, tag + ".log")
            if not os.path.isfile(sp):
                continue
            agg, total = parse2(sp)
            metrics = ENC_METRICS if tag.startswith("enc-") else DEC_METRICS
            for metric, func, which in metrics:
                vals.setdefault((tag, metric), []).append(
                    func_pct(agg, total, func, which))
            if os.path.isfile(lp):
                m = LOG_RE.search(open(lp).read())
                if m:
                    tput.setdefault(tag, []).append(
                        (float(m.group(1)), float(m.group(2))))
    out = ["tag\tmetric\tmed\tp10\tp90\tn"]
    for tag in TAGS:
        metrics = ENC_METRICS if tag.startswith("enc-") else DEC_METRICS
        for metric, _f, _w in metrics:
            xs = vals.get((tag, metric), [])
            if not xs:
                continue
            med, p10, p90 = band(xs)
            out.append(f"{tag}\t{metric}\t{med:.1f}\t{p10:.1f}\t{p90:.1f}\t{len(xs)}")
        if tag in tput:
            for i, mname in enumerate(("ms_per_op", "MB_s")):
                xs = [r[i] for r in tput[tag]]
                med, p10, p90 = band(xs)
                out.append(f"{tag}\t{mname}\t{med:.3f}\t{p10:.3f}\t{p90:.3f}\t{len(xs)}")
    tsv = os.path.join(os.path.dirname(os.path.abspath(rundirs[0])),
                       "variance.tsv")
    with open(tsv, "w") as f:
        f.write("\n".join(out) + "\n")
    print(f"n={len(rundirs)} runs -> {tsv}")
    # headline block: one line per tag, key metrics only
    for tag in TAGS:
        if tag.startswith("enc-"):
            keys = ("getenv", "u37_parse", "h3_huf_block", "pack1_solve",
                    "u37_owned", "v2sm_deal", "u35_emit_inner")
        else:
            keys = ("decode_sym", "replay", "dist_resolve", "substream")
        parts = []
        for k in keys:
            xs = vals.get((tag, k), [])
            if not xs:
                continue
            med, p10, p90 = band(xs)
            parts.append(f"{k} {med:.1f} ({p10:.1f}-{p90:.1f})")
        if tag in tput:
            xs = [r[1] for r in tput[tag]]
            med, p10, p90 = band(xs)
            parts.append(f"MB_s {med:.1f} ({p10:.1f}-{p90:.1f})")
        print(f"{tag}: " + " | ".join(parts))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
