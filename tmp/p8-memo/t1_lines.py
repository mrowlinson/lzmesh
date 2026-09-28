#!/usr/bin/env python3
"""t1_lines.py — full (func,line) self% dump for lz_u6h_substream lines only.
P8-memo companion to ../p7-reprofile/line_hotspots.py (imported, not forked).
Usage: python3 t1_lines.py <sampledir> [tags...]
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "p7-reprofile"))
from line_hotspots import analyze  # noqa: E402

sdir = sys.argv[1]
tags = sys.argv[2:] or sorted(
    t[:-7] for t in os.listdir(sdir) if t.endswith(".sample"))
for tag in tags:
    agg, tot = analyze(os.path.join(sdir, tag + ".sample"))
    print(f"===== {tag} (total={tot}) =====")
    rows = [(c, src) for (func, _b, src), c in agg.items()
            if func == "lz_u6h_substream" and (":13" in src or ":14" in src)]
    for c, src in sorted(rows, reverse=True):
        print(f"{100*c/tot:6.1f} {c:7d}  {src or '(noline)'}")
    print()
