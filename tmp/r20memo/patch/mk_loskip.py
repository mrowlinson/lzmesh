#!/usr/bin/env python3
"""mk_loskip.py — enc_tip.c -> enc_loskip.c (R20 lo-skip SOUNDNESS variant, Q2).

Unconditional span_lo-store skip: `if (i == span_lo) continue;` at the
top of every span loop (i5_span 7 loops + h1_catchup span loop).
Bytes DECIDE: EXACT on flagship + FULL => skip sound (proof);
any DIV => CLOSE (variant void, tag-watch names consumers).
Measure-only vehicle probe; never ships without FULL 0-NEW.
Usage: mk_loskip.py <enc_tip.c> <enc_loskip.c>
"""
import sys

SRC, DST = sys.argv[1], sys.argv[2]
s = open(SRC).read()

LOOPS = [
    # i5_span trh loop
    ("        for (i = span_lo; i < end; i++) {\n"
     "            if (qbr_run && lzmesh_i5_isrun(src, size, i))",
     "        for (i = span_lo; i < end; i++) {\n"
     "            if (i == span_lo) continue; /* R20-LOSKIP */\n"
     "            if (qbr_run && lzmesh_i5_isrun(src, size, i))"),
    # run main / tail
    ("        for (i = span_lo; i < gm; i++) {\n",
     "        for (i = span_lo; i < gm; i++) {\n"
     "            if (i == span_lo) continue; /* R20-LOSKIP */\n"),
    ("        for (i = gm; i < end; i++) {\n",
     "        for (i = gm; i < end; i++) {\n"
     "            if (i == span_lo) continue; /* R20-LOSKIP */\n"),
]

for k, (anc, add) in enumerate(LOOPS):
    n = s.count(anc)
    assert n == 1, 'loop %d count=%d' % (k, n)
    s = s.replace(anc, add, 1)

# noh1-main + e5 + e3 + h1_catchup: scope to span region (before i5_flood).
FSPLIT = "static size_t lzmesh_i5_flood(uint32_t *big, uint32_t *small,"
assert s.count(FSPLIT) == 1
fi = s.index(FSPLIT)
head, tail = s[:fi], s[fi:]

TAIL_LOOPS = [
    # h1 main (md->h1 arm; span-scoped: flood body identical)
    ("        if (md->h1) {\n            for (; i < e7; i++) {\n"
     "                uint64_t w8 = lzmesh_wl_ld64(src + i);",
     "        if (md->h1) {\n            for (; i < e7; i++) {\n"
     "                if (i == span_lo) continue; /* R20-LOSKIP */\n"
     "                uint64_t w8 = lzmesh_wl_ld64(src + i);"),
    ("            for (; i < e7; i++) {\n"
     "                uint64_t w8 = lzmesh_wl_ld64(src + i);\n"
     "                uint32_t s = lzmesh_u2_h3(",
     "            for (; i < e7; i++) {\n"
     "                if (i == span_lo) continue; /* R20-LOSKIP */\n"
     "                uint64_t w8 = lzmesh_wl_ld64(src + i);\n"
     "                uint32_t s = lzmesh_u2_h3("),
    ("        for (; i < e5; i++) {\n",
     "        for (; i < e5; i++) {\n            if (i == span_lo) continue; /* R20-LOSKIP */\n"),
    ("        for (; i < e3; i++) {\n",
     "        for (; i < e3; i++) {\n            if (i == span_lo) continue; /* R20-LOSKIP */\n"),
    # h1_catchup span loop (L1/dead arms; FULL-completeness)
    ("    for (i = span_lo; i < end; i++) {\n        if (level == 1) { /* S2 MX link */",
     "    for (i = span_lo; i < end; i++) {\n        if (i == span_lo) continue; /* R20-LOSKIP */\n        if (level == 1) { /* S2 MX link */"),
]
for k, (anc, add) in enumerate(TAIL_LOOPS):
    n = head.count(anc)
    assert n == 1, 'tail %d count=%d' % (k, n)
    head = head.replace(anc, add, 1)

s = head + tail
open(DST, 'w').write(s)
print('loskip patched OK (8 loops)')
