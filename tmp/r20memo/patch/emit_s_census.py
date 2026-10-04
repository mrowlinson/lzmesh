#!/usr/bin/env python3
"""emit_s_census.py — per-leaf -S census (R20 Q1).
Usage: emit_s_census.py <enc_tip.s>
Counts asm/ld/st/br/bl per named function region (label to next label).
"""
import re
import sys

TEXT = open(sys.argv[1]).read().split("\n")
# function label lines: _name:   ; @name
LABELS = []
for i, ln in enumerate(TEXT):
    m = re.match(r"^(_[A-Za-z0-9_]+):\s*(; @.*)?$", ln)
    if m:
        LABELS.append((m.group(1), i))
LABELS.append(("__END__", len(TEXT)))

WANT = ["_lzmesh_h3_probe", "_p16_huf_emit", "_p16_huf_measure",
        "_lzmesh_g1_build", "_lzmesh_s3_huff_ord", "_lzmesh_u35_radix_idx",
        "_lzmesh_u35_rank_msort", "_lzmesh_h3_split", "_lzmesh_h3_multi",
        "_lzmesh_u37_emit", "_lzmesh_u35_rank_assign", "_lzmesh_h3_probe"]

LD = re.compile(r"^\s*ld[rbufhxpt]")
ST = re.compile(r"^\s*st[rbufhxpt]")
BR = re.compile(r"^\s*(b\b|b\.[a-z]+\b|cbz\b|cbnz\b|tbz\b|tbnz\b|br\b|blr\b|ret\b)")
BL = re.compile(r"^\s*bl\b")

idx = {name: i for i, (name, _) in enumerate(LABELS[:-1])}
for w in WANT:
    if w not in idx:
        print("%s NOT-FOUND(inlined?)" % w)
        continue
    s = LABELS[idx[w]][1]
    e = LABELS[idx[w] + 1][1]
    asm = ld = st = br = bl = 0
    for ln in TEXT[s:e]:
        t = ln.strip()
        if not t or t.startswith(";") or t.startswith(".") or t.startswith("_") or t.startswith("L"):
            if t.startswith("LBB") or t.startswith("Lfunc"):
                continue
            if not re.match(r"^\s*[a-z]", ln):
                continue
        if re.match(r"^\s*[a-z]+", ln):
            asm += 1
            if LD.match(ln):
                ld += 1
            if ST.match(ln):
                st += 1
            if BR.match(ln):
                br += 1
            if BL.match(ln):
                bl += 1
    print("%s asm=%d ld=%d st=%d br=%d bl=%d" % (w, asm, ld, st, br, bl))
