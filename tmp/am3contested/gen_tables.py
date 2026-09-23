#!/usr/bin/env python3
"""gen_tables.py — fill @@TABLE_*@@ in AM3CONTESTED.md from results2_*.json."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

def wdesc(c):
    w = c.get("winner_at_P", {})
    at = w.get("at", "?")
    if c.get("solved") == "RAW-FALLBACK":
        return "R"
    if at == "MATCH-START":
        return f"S(d{w['d']},{w['via']},{w['byte']},L{w['len']},t{w['tok_i']})"
    if at.startswith("INSIDE-MATCH"):
        return f"C@{w.get('cover_start')}(L{w.get('cover_len')},d{w.get('cover_d')},{w.get('cover_via')},{w.get('cover_byte')})"
    if at.startswith("INSIDE-"):
        return f"{at}"
    return at

def row(c):
    return (f"| {c['cell']} | A | {c.get('enc_len')} | {c.get('ties_at_9')} | "
            f"{c.get('n_inc')} | {wdesc(c)} |")

def table(files,elt_filter=None):
    lines = ["| cell | A/R | enc | ties9 | ninc | winner |",
             "|---|---|---|---|---|---|"]
    for f in files:
        for c in json.load(open(os.path.join(HERE, f))):
            if elt_filter and not elt_filter(c):
                continue
            lines.append(row(c))
    return "\n".join(lines)

A = table(["results2_a.json"])
B = table(["results2_b.json", "results2_supp_trade.json", "results2_supp2_cross.json"])
C = table(["results2_c.json", "results2_d.json", "results2_x.json",
           "results2_supp_clean.json", "results2_supp_start.json", "results2_supp_size.json",
           "results2_supp2_fm.json", "results2_supp2_pos.json", "results2_supp2_short.json",
           "results2_supp3_seed.json", "results2_supp3_fpos.json", "results2_supp3_far.json",
           "results2_supp3_short.json", "results2_supp3_c5k.json", "results2_supp3_tri.json"])
p = os.path.join(HERE, "AM3CONTESTED.md")
md = open(p).read()
md = md.replace("@@TABLE_A@@", f"{A}\n\nn=120.")
md = md.replace("@@TABLE_B@@", f"{B}\n\nn=21+12+11=44.")
md = md.replace("@@TABLE_C@@", f"{C}\n\nn=7+8+12+13+2+2+14+8+72+16+4+6+8+2+3=177.")
open(p, "w").write(md)
print("tables filled:", len(A.splitlines()), len(B.splitlines()), len(C.splitlines()))
