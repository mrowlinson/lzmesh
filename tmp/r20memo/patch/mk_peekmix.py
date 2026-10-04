#!/usr/bin/env python3
"""mk_peekmix.py — enc_tip.c -> enc_peekmix.c (R20 peek-flip census, p1-analog + EMPTY probe).

Read-only probes in the L9 lazy-peek arm. Bytes-neutral by construction
(counters + loads only); recon gates EXACT.
Usage: mk_peekmix.py <enc_tip.c> <enc_peekmix.c>
"""
import sys

SRC, DST = sys.argv[1], sys.argv[2]
s = open(SRC).read()

GLOBALS = r'''
/* R20-PEEK (memo peek-mix census; read-only, bytes-neutral). */
static unsigned long long r20_peeks, r20_wins, r20_wr0, r20_wh, r20_wn2;
static unsigned long long r20_r0have, r20_hhave, r20_n2q, r20_n2have;
static unsigned long long r20_clen_n[16], r20_clen_w[16];
static unsigned long long r20_lr_n[3], r20_lr_w[3];
static unsigned long long r20_cd_n[4], r20_cd_w[4];
static unsigned long long r20_t4_n[2], r20_t4_w[2];
static unsigned long long r20_h1_n[3], r20_h1_w[3], r20_h1_r0[3], r20_h1_h[3];
static unsigned long long r20_e3_n, r20_e3_w;
static __attribute__((destructor)) void r20_report(void) {
    int i;
    fprintf(stderr, "R20PEEK peeks=%llu wins=%llu wr0=%llu wh=%llu wn2=%llu\n",
        r20_peeks, r20_wins, r20_wr0, r20_wh, r20_wn2);
    fprintf(stderr, "R20PEEK have r0=%llu h=%llu n2q=%llu n2have=%llu\n",
        r20_r0have, r20_hhave, r20_n2q, r20_n2have);
    for (i = 0; i < 16; i++)
        fprintf(stderr, "R20PEEK clen[%d] n=%llu w=%llu\n", i,
            r20_clen_n[i], r20_clen_w[i]);
    for (i = 0; i < 3; i++)
        fprintf(stderr, "R20PEEK litrun[%d] n=%llu w=%llu\n", i,
            r20_lr_n[i], r20_lr_w[i]);
    for (i = 0; i < 4; i++)
        fprintf(stderr, "R20PEEK cdist[%d] n=%llu w=%llu\n", i,
            r20_cd_n[i], r20_cd_w[i]);
    for (i = 0; i < 2; i++)
        fprintf(stderr, "R20PEEK t4n[%d] n=%llu w=%llu\n", i,
            r20_t4_n[i], r20_t4_w[i]);
    for (i = 0; i < 3; i++)
        fprintf(stderr, "R20PEEK h1slot[%d] n=%llu w=%llu r0=%llu h=%llu\n", i,
            r20_h1_n[i], r20_h1_w[i], r20_h1_r0[i], r20_h1_h[i]);
    fprintf(stderr, "R20PEEK all3empty n=%llu w=%llu\n", r20_e3_n, r20_e3_w);
}
'''

ENTRY_ANCHOR = "            int64_t sc = lzmesh_u3_score(clen, cdist, litrun);\n"
ENTRY_ADD = ENTRY_ANCHOR + (
    "            unsigned r20_c_clen = clen, r20_c_cdist = cdist;\n"
    "            unsigned r20_c_lit = litrun, r20_c_t4n = t4q.n;\n"
    "            int r20_win = 0, r20_gotn2 = 0, r20_n2hv = 0;\n"
    "            unsigned r20_q1e = 0, r20_q1d = 0, r20_q2e = 0;\n"
    "            unsigned r20_q2d = 0, r20_q3e = 0, r20_q3d = 0;\n"
    "            (void)sc;\n"
)

PROBE_ANCHOR = "            pre_stored = 1;\n"
PROBE_ADD = PROBE_ANCHOR + (
    "            { size_t r20_pp = pos + 1u;\n"
    "              if (r20_pp + 8u <= size) {\n"
    "                  uint64_t r20_w8 = lzmesh_wl_ld64(src + r20_pp);\n"
    "                  uint32_t r20_q1 = big[lzmesh_u2_h1(r20_w8 & 0xFFFFFFFFFFFFFFull, hb)];\n"
    "                  uint32_t r20_q2 = big[lzmesh_u2_h2(r20_w8 & 0xFFFFFFFFFFull, hb)];\n"
    "                  uint32_t r20_q3 = small[lzmesh_u2_h3((uint32_t)(r20_w8 & 0xFFFFFFu))];\n"
    "                  r20_q1e = (r20_q1 == LZMESH_U2_EMPTY);\n"
    "                  r20_q1d = (!r20_q1e && (size_t)r20_q1 >= r20_pp);\n"
    "                  r20_q2e = (r20_q2 == LZMESH_U2_EMPTY);\n"
    "                  r20_q2d = (!r20_q2e && (size_t)r20_q2 >= r20_pp);\n"
    "                  r20_q3e = (r20_q3 == LZMESH_U2_EMPTY);\n"
    "                  r20_q3d = (!r20_q3e && (size_t)r20_q3 >= r20_pp);\n"
    "              } }\n"
)

R0_ANCHOR = ("                cis_rep = 1;\n"
             "                chal_win = 1;\n"
             "            } else if (hhave\n")
R0_ADD = ("                cis_rep = 1;\n"
          "                chal_win = 1;\n"
          "                r20_win = 1;\n"
          "            } else if (hhave\n")

H_ANCHOR = ("                cis_rep = 0;\n"
            "                chal_win = 1;\n"
            "            }\n"
            "            /* M4 +2 leg")
H_ADD = ("                cis_rep = 0;\n"
         "                chal_win = 1;\n"
         "                r20_win = 2;\n"
         "            }\n"
         "            /* M4 +2 leg")

N2_ANCHOR = ("                    cis_rep = 1;\n"
             "                    chal_win = 1;\n"
             "                }\n"
             "            }\n"
             "            /* T4: L9 peek direct-stores")
N2_ADD = ("                    cis_rep = 1;\n"
          "                    chal_win = 1;\n"
          "                    r20_win = 3;\n"
          "                }\n"
          "            }\n"
          "            /* T4: L9 peek direct-stores")

N2Q_ANCHOR = "                if (r6_n2\n"
N2Q_ADD = ("                r20_gotn2 = 1; r20_n2hv = r6_n2;\n"
           "                if (r6_n2\n")

OUT_ANCHOR = "            if (level == 9 && r6_t4peek && pos != f3_pp + 1u\n"
OUT_ADD = (
    "            if (level == 9) {\n"
    "                unsigned r20_ci = r20_c_clen <= 14u ? r20_c_clen : 15u;\n"
    "                unsigned r20_li = r20_c_lit == 0u ? 0u : (r20_c_lit <= 7u ? 1u : 2u);\n"
    "                unsigned r20_di = r20_c_cdist <= 4u ? 0u : (r20_c_cdist <= 64u ? 1u : (r20_c_cdist <= 1024u ? 2u : 3u));\n"
    "                unsigned r20_ti = r20_c_t4n == 0u ? 0u : 1u;\n"
    "                unsigned r20_hi = r20_q1e ? 0u : (r20_q1d ? 1u : 2u);\n"
    "                r20_peeks++;\n"
    "                r20_clen_n[r20_ci]++; r20_lr_n[r20_li]++;\n"
    "                r20_cd_n[r20_di]++; r20_t4_n[r20_ti]++;\n"
    "                r20_h1_n[r20_hi]++;\n"
    "                if (r0have) { r20_r0have++; r20_h1_r0[r20_hi]++; }\n"
    "                if (hhave) { r20_hhave++; r20_h1_h[r20_hi]++; }\n"
    "                if (r20_gotn2) { r20_n2q++; if (r20_n2hv) r20_n2have++; }\n"
    "                if (r20_q1e && r20_q2e && r20_q3e) r20_e3_n++;\n"
    "                if (chal_win) {\n"
    "                    r20_wins++;\n"
    "                    r20_clen_w[r20_ci]++; r20_lr_w[r20_li]++;\n"
    "                    r20_cd_w[r20_di]++; r20_t4_w[r20_ti]++;\n"
    "                    r20_h1_w[r20_hi]++;\n"
    "                    if (r20_q1e && r20_q2e && r20_q3e) r20_e3_w++;\n"
    "                    if (r20_win == 1) r20_wr0++;\n"
    "                    else if (r20_win == 2) r20_wh++;\n"
    "                    else if (r20_win == 3) r20_wn2++;\n"
    "                }\n"
    "            }\n"
) + OUT_ANCHOR

patches = [
    ("globals", "#define LZMESH_U2_EMPTY 0xFFFFFFFFu\n",
     "#define LZMESH_U2_EMPTY 0xFFFFFFFFu\n" + GLOBALS),
    ("entry", ENTRY_ANCHOR, ENTRY_ADD),
    ("probe", PROBE_ANCHOR, PROBE_ADD),
    ("r0win", R0_ANCHOR, R0_ADD),
    ("hwin", H_ANCHOR, H_ADD),
    ("n2win", N2_ANCHOR, N2_ADD),
    ("n2q", N2Q_ANCHOR, N2Q_ADD),
    ("outcome", OUT_ANCHOR, OUT_ADD),
]
for name, anc, add in patches:
    n = s.count(anc)
    assert n == 1, "anchor %s count=%d" % (name, n)
    s = s.replace(anc, add)
open(DST, "w").write(s)
print("peekmix patched OK")
