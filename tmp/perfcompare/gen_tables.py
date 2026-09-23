#!/usr/bin/env python3
"""Render port MB/s + ratio + byte-size tables from port_compare.json."""
import json, statistics

D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/perfcompare/"
res = json.load(open(D + "port_compare.json"))
cells = res["cells"]
LV = (0, 1, 5, 9)
M2 = (1024, 16384, 65536, 262144)
FAMS = ("text", "random", "zeros", "runs", "mixed", "edge")

def med(v):
    return statistics.median(v) if v else None

def sel(tag=None, fam=None, size=None, level=None):
    return [c for c in cells
            if (tag is None or c["tag"] == tag)
            and (fam is None or c["family"] == fam)
            and (size is None or c["size"] == size)
            and (level is None or c["level"] == level)
            and c["status"] == "OK" and c.get("port") and c["port"]["status"] == "OK"]

def t_mb(side, op):
    # side: None=apple, 'port'
    L = []
    L.append("| size | E00 | E01 | E05 | E09 |")
    L.append("|---|---|---|---|---|")
    for s in M2:
        row = [str(s)]
        for lv in LV:
            cs = sel("m2", "text", s, lv)
            if side is None:
                v = med([c[op + "_mbps"] for c in cs])
            else:
                v = med([c["port"][op + "_mbps"] for c in cs])
            row.append("-" if v is None else ("%.0f" % v))
        L.append("| " + " | ".join(row) + " |")
    return L

def t_fam262(side, op):
    L = []
    L.append("| fam | E00 | E01 | E05 | E09 |")
    L.append("|---|---|---|---|---|")
    for f in FAMS:
        row = [f]
        for lv in LV:
            cs = sel("m2", f, 262144, lv)
            if side is None:
                v = med([c[op + "_mbps"] for c in cs])
            else:
                v = med([c["port"][op + "_mbps"] for c in cs])
            row.append("-" if v is None else ("%.0f" % v))
        L.append("| " + " | ".join(row) + " |")
    return L

def t_ratio(op, byfam=False):
    # port/Apple MB/s = apple_med_ns / port_med_ns per cell, median over seeds
    L = []
    if byfam:
        L.append("| fam | E00 | E01 | E05 | E09 |")
        L.append("|---|---|---|---|---|")
        it = [(f, None) for f in FAMS]
    else:
        L.append("| size | E00 | E01 | E05 | E09 |")
        L.append("|---|---|---|---|---|")
        it = [(None, s) for s in M2]
    for f, s in it:
        row = [(f or str(s))]
        for lv in LV:
            cs = sel("m2", f or "text", s or 262144, lv) if not byfam else sel("m2", f, 262144, lv)
            if not byfam:
                cs = sel("m2", "text", s, lv)
            v = med([c[op + "_med_ns"] / c["port"][op + "_med_ns"] for c in cs
                     if c[op + "_med_ns"] > 0 and c["port"][op + "_med_ns"] > 0])
            row.append("-" if v is None else ("%.2f" % v))
        L.append("| " + " | ".join(row) + " |")
    return L

def t_bytes():
    # port_bytes / apple_bytes @262144 median over seeds
    L = []
    L.append("| fam | E00 | E01 | E05 | E09 |")
    L.append("|---|---|---|---|---|")
    for f in FAMS:
        row = [f]
        for lv in LV:
            cs = sel("m2", f, 262144, lv)
            v = med([c["port"]["enc_bytes"] / c["enc_bytes"] for c in cs if c["enc_bytes"] > 0])
            row.append("-" if v is None else ("%.3f" % v))
        L.append("| " + " | ".join(row) + " |")
    return L

def t_bytes_text():
    L = []
    L.append("| size | E00 | E01 | E05 | E09 |")
    L.append("|---|---|---|---|---|")
    for s in M2:
        row = [str(s)]
        for lv in LV:
            cs = sel("m2", "text", s, lv)
            v = med([c["port"]["enc_bytes"] / c["enc_bytes"] for c in cs if c["enc_bytes"] > 0])
            row.append("-" if v is None else ("%.3f" % v))
        L.append("| " + " | ".join(row) + " |")
    return L

o = []
o.append("## P1 port decode MB/s (fam=text, m2)")
o.append("")
o += t_mb("port", "dec")
o.append("")
o.append("## P2 port encode MB/s (fam=text, m2)")
o.append("")
o += t_mb("port", "enc")
o.append("")
o.append("## P3 port decode MB/s @262144 by family")
o.append("")
o += t_fam262("port", "dec")
o.append("")
o.append("## P4 port encode MB/s @262144 by family")
o.append("")
o += t_fam262("port", "enc")
o.append("")
o.append("## R1 port/Apple MB/s, decode (fam=text, m2; >1 = port faster)")
o.append("")
o += t_ratio("dec")
o.append("")
o.append("## R2 port/Apple MB/s, encode (fam=text, m2; >1 = port faster)")
o.append("")
o += t_ratio("enc")
o.append("")
o.append("## R3 port/Apple MB/s, decode @262144 by family")
o.append("")
o += t_ratio("dec", byfam=True)
o.append("")
o.append("## R4 port/Apple MB/s, encode @262144 by family")
o.append("")
o += t_ratio("enc", byfam=True)
o.append("")
o.append("## B1 port/Apple output bytes @262144 by family (>1 = port larger)")
o.append("")
o += t_bytes()
o.append("")
o.append("## B2 port/Apple output bytes (fam=text, m2)")
o.append("")
o += t_bytes_text()
o.append("")
open(D + "TABLES.md", "w").write("\n".join(o) + "\n")
print("\n".join(o))
