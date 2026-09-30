#!/usr/bin/env python3
"""P19-RED bed applier. Usage: apply_bed.py <variant> <enc.c>.
Variants: directfull dirnoh3 dirnoh2 dirnoh1 spanlegh3 spanlegh2 spanlegh1
spancost (counter-only, bed==base IDENT gate; dump w/ LZMESH_P19_SPANCOST=1).
Exact-match replaces with count asserts; exits nonzero on drift."""
import sys

VAR = sys.argv[1]
PATH = sys.argv[2]
src = open(PATH).read()


def once(old, new):
    global src
    n = src.count(old)
    assert n == 1, f"anchor count={n}: {old[:70]!r}"
    src = src.replace(old, new, 1)


if VAR == "directfull":
    # No-op whole lzmesh_i5_direct body (REDBRANCH S1). Keep signature.
    start = "const unsigned char *i5ts) {\n    if (pos + 3u <= size) {"
    end = "}\n\n/* YF fwd decl"
    i = src.index(start) + len("const unsigned char *i5ts) {\n")
    j = src.index(end)
    assert src.count(start) == 1 and src.count(end) == 1
    body = src[i:j]
    assert "small[s3] = (uint32_t)pos;" in body and 'lzmesh_i5_tr(s1, pos, "direct1");' in body
    noop = ("    (void)big; (void)small; (void)src; (void)size; (void)pos;\n"
            "    (void)hb; (void)le; (void)md; (void)i5m; (void)i5ts;\n"
            "    /* BED-directfull: whole-direct no-op */\n")
    src = src[:i] + noop + src[j:]
elif VAR == "dirnoh3":
    once("            small[s3] = (uint32_t)pos;\n",
         "            /* BED-dirnoh3: omit h3 small store */\n")
elif VAR == "dirnoh2":
    once("        big[s] = (uint32_t)pos;\n",
         "        /* BED-dirnoh2: omit h2 big store */\n")
elif VAR == "dirnoh1":
    once("        big[s1] = (uint32_t)pos;\n",
         "        /* BED-dirnoh1: omit h1 big store */\n")
elif VAR == "spanlegh3":
    once('lzmesh_i5_tr(s, i, "span3");\n'
         '                lzmesh_w9_prev_record(md->qlink, cur, i);\n'
         '                small[s] = (uint32_t)i;\n',
         'lzmesh_i5_tr(s, i, "span3");\n'
         '                lzmesh_w9_prev_record(md->qlink, cur, i);\n'
         '                /* BED-spanlegh3: omit h3 small store */\n')
elif VAR == "spanlegh2":
    once('lzmesh_i5_tr(s, i, "span");\n'
         '                big[s] = (uint32_t)i;\n',
         'lzmesh_i5_tr(s, i, "span");\n'
         '                /* BED-spanlegh2: omit h2 big store */\n')
elif VAR == "spanlegh1":
    once("                    big[s1] = (uint32_t)i;\n",
         "                    /* BED-spanlegh1: omit h1 big store */\n")
elif VAR == "spancost":
    # REDBRANCH S2: counter-only census of span-loop cost split.
    # Counters only (no behavior change); dump via destructor, env-gated.
    once("/* I5 span (L9): rule selected by LZMESH_I5_SPAN / LZMESH_I5_SSPAN.",
         "static unsigned long long p19c_calls = 0, p19c_h3it = 0, p19c_h3st = 0,\n"
         "    p19c_h2it = 0, p19c_h2st = 0, p19c_h1it = 0, p19c_h1st = 0,\n"
         "    p19c_end1 = 0, p19c_q1rl = 0, p19c_joint = 0, p19c_m3 = 0,\n"
         "    p19c_c2 = 0;\n"
         "__attribute__((destructor)) static void p19c_dump(void) {\n"
         '    if (getenv("LZMESH_P19_SPANCOST") == NULL)\n'
         "        return;\n"
         '    fprintf(stderr, "SPANCOST calls=%llu h3it=%llu h3st=%llu"\n'
         '        " h2it=%llu h2st=%llu h1it=%llu h1st=%llu end1=%llu"\n'
         '        " q1rl=%llu joint=%llu m3=%llu c2=%llu\\n",\n'
         "        p19c_calls, p19c_h3it, p19c_h3st, p19c_h2it, p19c_h2st,\n"
         "        p19c_h1it, p19c_h1st, p19c_end1, p19c_q1rl, p19c_joint,\n"
         "        p19c_m3, p19c_c2);\n"
         "}\n"
         "/* I5 span (L9): rule selected by LZMESH_I5_SPAN / LZMESH_I5_SSPAN.")
    once("        lzmesh_i5_span(big, small, src, size, span_lo, end, hb, i5v,\n"
         "                       i5m, tdist, m, span_lo, md);",
         "        p19c_calls++;\n"
         "        lzmesh_i5_span(big, small, src, size, span_lo, end, hb, i5v,\n"
         "                       i5m, tdist, m, span_lo, md);")
    once("        if (((md->run) & 2) && lzmesh_i5_isrun(src, size, i))\n"
         "            continue;\n"
         "        if (i + 3u <= size) {",
         "        if (((md->run) & 2) && lzmesh_i5_isrun(src, size, i))\n"
         "            continue;\n"
         "        if (i + 3u <= size) {\n"
         "            p19c_h3it++;")
    once('lzmesh_i5_tr(s, i, "span3");\n'
         '                lzmesh_w9_prev_record(md->qlink, cur, i);\n'
         '                small[s] = (uint32_t)i;\n',
         'lzmesh_i5_tr(s, i, "span3");\n'
         '                lzmesh_w9_prev_record(md->qlink, cur, i);\n'
         '                small[s] = (uint32_t)i;\n'
         '                p19c_h3st++;')
    once("            uint32_t s = lzmesh_u2_h2(lzmesh_u2_load_n(src + i, 5u), hb);",
         "            p19c_h2it++;\n"
         "            uint32_t s = lzmesh_u2_h2(lzmesh_u2_load_n(src + i, 5u), hb);")
    once('lzmesh_i5_tr(s, i, "span");\n'
         '                big[s] = (uint32_t)i;\n',
         'lzmesh_i5_tr(s, i, "span");\n'
         '                big[s] = (uint32_t)i;\n'
         '                p19c_h2st++;')
    once("                    uint32_t s1 =\n"
         "                        lzmesh_u2_h1(lzmesh_u2_load_n(src + i, 7u), hb);",
         "                    p19c_h1it++;\n"
         "                    uint32_t s1 =\n"
         "                        lzmesh_u2_h1(lzmesh_u2_load_n(src + i, 7u), hb);")
    once("                    big[s1] = (uint32_t)i;\n",
         "                    big[s1] = (uint32_t)i;\n"
         "                    p19c_h1st++;")
    once("                    /* Q1: runlen = fwd byte-run from i; skip iff >=4. */",
         "                    p19c_end1++;\n"
         "                    /* Q1: runlen = fwd byte-run from i; skip iff >=4. */")
    once("                    if (rl >= 4u)",
         "                    p19c_q1rl += rl;\n"
         "                    if (rl >= 4u)")
    once("                    uint32_t c2 = LZMESH_U2_EMPTY;",
         "                    p19c_joint++;\n"
         "                    uint32_t c2 = LZMESH_U2_EMPTY;")
    once("                if (!end1 && cur == LZMESH_U2_EMPTY\n"
         "                    && tlen67 && tlo_tm1 && td_8_19) {",
         "                if (!end1 && cur == LZMESH_U2_EMPTY\n"
         "                    && tlen67 && tlo_tm1 && td_8_19) {\n"
         "                    p19c_m3++;")
    once("                    if (md->ho_lega && i + 5u <= size)\n"
         "                        c2 = big[lzmesh_u2_h2(\n"
         "                            lzmesh_u2_load_n(src + i, 5u), hb)];",
         "                    if (md->ho_lega && i + 5u <= size)\n"
         "                        c2 = big[lzmesh_u2_h2(\n"
         "                            lzmesh_u2_load_n(src + i, 5u), hb)];\n"
         "                    p19c_c2++;")
else:
    sys.exit(f"unknown variant {VAR}")

open(PATH, "w").write(src)
print(f"BED-APPLIED {VAR}")
