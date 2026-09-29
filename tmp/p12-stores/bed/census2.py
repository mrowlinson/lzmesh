#!/usr/bin/env python3
"""P12-STORES D5 bed: instrument a COPY of lzmesh_enc.c with store-side
counters (D5a identical re-store, D5b vis gaps, D5c verdict stats, D5d
qlink traffic + W9 walks, P1a cuts, P1b tier), build bed port_cli, run
bench corpus x e01/e05/e09, verify takes-IDENT (bed stdout == base
stdout), print census tables.

Bed-only: port/src/ untouched; artifacts under <root>/bed/.
Usage: census2.py [root]  (root holds port/; default: this worktree)
"""
import os
import subprocess
import sys

_ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
ROOT = _ARGS[0] if _ARGS else \
    "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-p12-stores"
BED = ROOT + "/tmp/p12-stores/bed"
SRC = ROOT + "/port/src/lzmesh_enc.c"

HEADER = r'''
/* === P12-STORES D5 BED (scratch copy only, never shipped) === */
static unsigned long D_Q, D_SPAN, D_FLOOD, D_SKIP;
static unsigned long W_D3,I_D3,W_D2,I_D2,W_D1,I_D1;
static unsigned long W_S3,I_S3,W_S2,I_S2,W_S1,I_S1;
static unsigned long W_F3,I_F3,W_F2,I_F2,W_F1,I_F1;
static unsigned long W_K2,I_K2,W_K1,I_K1,W_W2,I_W2;
static unsigned long W_G3,I_G3,W_G2,I_G2,W_G1,I_G1;
static unsigned long W_GB2,I_GB2,W_GB1,I_GB1;
static unsigned long W_S2L,I_S2H,D_F3SIDE;
static unsigned long D_QLINK_WR, D_W9_WALKS, D_HEQ;
static unsigned long D_C_SP3, D_C_END1, D_C_END1SK, D_C_JOINT;
static unsigned long D_C_LEGA, D_C_LEGB, D_C_SSK;
static unsigned long D_C_SKD, D_C_SF3, D_C_SNS, D_C_STC;
static unsigned long D_C_DKD, D_C_DF3, D_C_DNS, D_C_DTC;
static unsigned long D_C_FKD, D_C_FF3, D_C_FNS, D_C_FTC, D_C_FPOS0;
static unsigned long D_RL_HIST[10];
static int D_VSEL;
static unsigned long D_V_CALLS[3], D_V_GAPB[3], D_V_MARKS[3], D_V_SCAN[3];
static unsigned long D_V_HIST[3][10];
static unsigned long D_P1A_E1, D_P1A_IT1, D_P1A_H1[10];
static unsigned long D_P1A_E2, D_P1A_IT2, D_P1A_H2[10];
static unsigned long D_T_CALLS, D_T_SAMEPOS, D_T7, D_T5, D_T3, D_T0;
static size_t D_T_PREVPOS = (size_t)-1;
static int D_hbuck(unsigned long s) {
    if (s == 0) return 0; if (s == 1) return 1; if (s == 2) return 2;
    if (s <= 4) return 3; if (s <= 8) return 4; if (s <= 16) return 5;
    if (s <= 32) return 6; if (s <= 64) return 7; if (s <= 256) return 8;
    return 9;
}
__attribute__((destructor)) static void D_dump(void) {
    int i, v;
    fprintf(stderr, "CENSUS q %lu span %lu flood %lu skip %lu\n",
        D_Q, D_SPAN, D_FLOOD, D_SKIP);
    fprintf(stderr, "CENSUS dwa d3 %lu/%lu d2 %lu/%lu d1 %lu/%lu s3 %lu/%lu s2 %lu/%lu s1 %lu/%lu\n",
        W_D3,I_D3,W_D2,I_D2,W_D1,I_D1,W_S3,I_S3,W_S2,I_S2,W_S1,I_S1);
    fprintf(stderr, "CENSUS dwb f3 %lu/%lu f2 %lu/%lu f1 %lu/%lu k2 %lu/%lu k1 %lu/%lu w2 %lu/%lu\n",
        W_F3,I_F3,W_F2,I_F2,W_F1,I_F1,W_K2,I_K2,W_K1,I_K1,W_W2,I_W2);
    fprintf(stderr, "CENSUS dwc g3 %lu/%lu g2 %lu/%lu g1 %lu/%lu gb2 %lu/%lu gb1 %lu/%lu s2l %lu/%lu f3side %lu\n",
        W_G3,I_G3,W_G2,I_G2,W_G1,I_G1,W_GB2,I_GB2,W_GB1,I_GB1,W_S2L,I_S2H,D_F3SIDE);
    fprintf(stderr, "CENSUS qlink_wr %lu w9walks %lu heq %lu\n",
        D_QLINK_WR, D_W9_WALKS, D_HEQ);
    fprintf(stderr, "CENSUS sp3 %lu end1 %lu end1sk %lu joint %lu legA %lu legB %lu ssk %lu kd %lu f3 %lu ns %lu tc %lu\n",
        D_C_SP3, D_C_END1, D_C_END1SK, D_C_JOINT, D_C_LEGA, D_C_LEGB,
        D_C_SSK, D_C_SKD, D_C_SF3, D_C_SNS, D_C_STC);
    fprintf(stderr, "CENSUS d3g kd %lu f3 %lu ns %lu tc %lu f3g pos0 %lu kd %lu f3 %lu ns %lu tc %lu\n",
        D_C_DKD, D_C_DF3, D_C_DNS, D_C_DTC,
        D_C_FPOS0, D_C_FKD, D_C_FF3, D_C_FNS, D_C_FTC);
    fprintf(stderr, "CENSUS rlhist");
    for (i = 0; i < 10; i++) fprintf(stderr, " %lu", D_RL_HIST[i]);
    fprintf(stderr, "\n");
    for (v = 0; v < 3; v++) {
        fprintf(stderr, "CENSUS vis%d calls %lu gapB %lu marks %lu scan %lu hist",
            v, D_V_CALLS[v], D_V_GAPB[v], D_V_MARKS[v], D_V_SCAN[v]);
        for (i = 0; i < 10; i++) fprintf(stderr, " %lu", D_V_HIST[v][i]);
        fprintf(stderr, "\n");
    }
    fprintf(stderr, "CENSUS p1a e1 %lu it1 %lu h1", D_P1A_E1, D_P1A_IT1);
    for (i = 0; i < 10; i++) fprintf(stderr, " %lu", D_P1A_H1[i]);
    fprintf(stderr, "\nCENSUS p1a e2 %lu it2 %lu h2", D_P1A_E2, D_P1A_IT2);
    for (i = 0; i < 10; i++) fprintf(stderr, " %lu", D_P1A_H2[i]);
    fprintf(stderr, "\n");
    fprintf(stderr, "CENSUS tier calls %lu samepos %lu t7 %lu t5 %lu t3 %lu t0 %lu\n",
        D_T_CALLS, D_T_SAMEPOS, D_T7, D_T5, D_T3, D_T0);
}
'''

# (anchor, replacement, expected_count) — applied in order.
PATCHES = [
    ("#include <arm_neon.h> /* P3-N1: u37_extend vector path only */\n#endif\n",
     "#include <arm_neon.h> /* P3-N1: u37_extend vector path only */\n#endif\n" + HEADER, 1),
    # --- query/call counts ---
    ("if (pos + 3u <= size) {\n        uint32_t s3 = lzmesh_u2_h3(",
     "D_Q++;\n    if (pos + 3u <= size) {\n        uint32_t s3 = lzmesh_u2_h3(", 1),
    ("const lzmesh_i5_mode *md) {\n    if (((md->run) & 2) && lzmesh_i5_isrun(src, size, i))",
     "const lzmesh_i5_mode *md) {\n    D_SPAN++;\n    if (((md->run) & 2) && lzmesh_i5_isrun(src, size, i))", 1),
    ("    for (i = fup; i < ins; i++) {",
     "    for (i = fup; i < ins; i++) {\n        D_FLOOD++;", 1),
    ("    for (i = lo; i < hi; i++) {",
     "    for (i = lo; i < hi; i++) {\n        D_SKIP++;", 1),
    # --- D5a direct ---
    ("small[s3] = (uint32_t)pos;",
     "{ W_D3++; if (small[s3]==(uint32_t)pos) I_D3++; small[s3] = (uint32_t)pos; }", 1),
    ("md->f3skip[s3] = (uint32_t)pos;",
     "{ D_F3SIDE++; md->f3skip[s3] = (uint32_t)pos; }", 1),
    ('lzmesh_i5_tr(s, pos, "direct");\n        big[s] = (uint32_t)pos;',
     'lzmesh_i5_tr(s, pos, "direct");\n        { W_D2++; if (big[s]==(uint32_t)pos) I_D2++; big[s] = (uint32_t)pos; }', 1),
    ('lzmesh_i5_tr(s1, pos, "direct1");\n        big[s1] = (uint32_t)pos;',
     'lzmesh_i5_tr(s1, pos, "direct1");\n        { W_D1++; if (big[s1]==(uint32_t)pos) I_D1++; big[s1] = (uint32_t)pos; }', 1),
    # --- D5a span ---
    ("lzmesh_w9_prev_record(md->qlink, cur, i);\n            small[s] = (uint32_t)i;",
     "lzmesh_w9_prev_record(md->qlink, cur, i);\n            { W_S3++; if (small[s]==(uint32_t)i) I_S3++; small[s] = (uint32_t)i; }", 1),
    ("md->f3skip[s] = (uint32_t)i;",
     "{ D_F3SIDE++; md->f3skip[s] = (uint32_t)i; }", 1),
    ('lzmesh_i5_tr(s, i, "span");\n            big[s] = (uint32_t)i;',
     'lzmesh_i5_tr(s, i, "span");\n            { W_S2++; if (big[s]==(uint32_t)i) I_S2++; big[s] = (uint32_t)i; }', 1),
    ('lzmesh_i5_tr(s1, i, "span1");\n                big[s1] = (uint32_t)i;',
     'lzmesh_i5_tr(s1, i, "span1");\n                { W_S1++; if (big[s1]==(uint32_t)i) I_S1++; big[s1] = (uint32_t)i; }', 1),
    # --- D5a flood ---
    ("lzmesh_w9_prev_record(md->qlink, cur, i);\n                small[s] = (uint32_t)i;",
     "lzmesh_w9_prev_record(md->qlink, cur, i);\n                { W_F3++; if (small[s]==(uint32_t)i) I_F3++; small[s] = (uint32_t)i; }", 1),
    ('lzmesh_i5_tr(s, i, "flood2");\n                big[s] = (uint32_t)i;',
     'lzmesh_i5_tr(s, i, "flood2");\n                { W_F2++; if (big[s]==(uint32_t)i) I_F2++; big[s] = (uint32_t)i; }', 1),
    ('lzmesh_i5_tr(s, i, "flood1");\n                big[s] = (uint32_t)i;',
     'lzmesh_i5_tr(s, i, "flood1");\n                { W_F1++; if (big[s]==(uint32_t)i) I_F1++; big[s] = (uint32_t)i; }', 1),
    # --- D5a skipback + win2 ---
    ('lzmesh_i5_tr(s, i, "skip2");\n            big[s] = (uint32_t)i;',
     'lzmesh_i5_tr(s, i, "skip2");\n            { W_K2++; if (big[s]==(uint32_t)i) I_K2++; big[s] = (uint32_t)i; }', 1),
    ('lzmesh_i5_tr(s, i, "skip1");\n            big[s] = (uint32_t)i;',
     'lzmesh_i5_tr(s, i, "skip1");\n            { W_K1++; if (big[s]==(uint32_t)i) I_K1++; big[s] = (uint32_t)i; }', 1),
    ('lzmesh_i5_tr(s, i, "win2");\n                big[s] = (uint32_t)i;',
     'lzmesh_i5_tr(s, i, "win2");\n                { W_W2++; if (big[s]==(uint32_t)i) I_W2++; big[s] = (uint32_t)i; }', 1),
    # --- D5a g6 fast block (3 lines, one patch) ---
    ("        small[lzmesh_u2_h3((uint32_t)(w8 & 0xFFFFFFu))] = (uint32_t)ins;\n        big[lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb)] = (uint32_t)ins;\n        big[lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb)] = (uint32_t)ins;\n        return;",
     "        { uint32_t _s=lzmesh_u2_h3((uint32_t)(w8 & 0xFFFFFFu)); W_G3++; if (small[_s]==(uint32_t)ins) I_G3++; small[_s]=(uint32_t)ins; }\n        { uint32_t _s=lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb); W_G2++; if (big[_s]==(uint32_t)ins) I_G2++; big[_s]=(uint32_t)ins; }\n        { uint32_t _s=lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb); W_G1++; if (big[_s]==(uint32_t)ins) I_G1++; big[_s]=(uint32_t)ins; }\n        return;", 1),
    # --- D5a g6b fast block (w8+h2+h1) ---
    ("        uint64_t w8 = lzmesh_wl_ld64(src + ins);\n        big[lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb)] = (uint32_t)ins;\n        big[lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb)] = (uint32_t)ins;\n        return;",
     "        uint64_t w8 = lzmesh_wl_ld64(src + ins);\n        { uint32_t _s=lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb); W_GB2++; if (big[_s]==(uint32_t)ins) I_GB2++; big[_s]=(uint32_t)ins; }\n        { uint32_t _s=lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb); W_GB1++; if (big[_s]==(uint32_t)ins) I_GB1++; big[_s]=(uint32_t)ins; }\n        return;", 1),
    # --- D5a g6 tail block (3u+5u+7u) ---
    ("    if (ins + 3u <= size)\n        small[lzmesh_u2_h3(\n            (uint32_t)lzmesh_u2_load_n(src + ins, 3u))] = (uint32_t)ins;\n    if (ins + 5u <= size)\n        big[lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u),\n                         hb)] = (uint32_t)ins;\n    if (ins + 7u <= size)\n        big[lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u),\n                         hb)] = (uint32_t)ins;",
     "    if (ins + 3u <= size) { uint32_t _s=lzmesh_u2_h3((uint32_t)lzmesh_u2_load_n(src + ins, 3u)); W_G3++; if (small[_s]==(uint32_t)ins) I_G3++; small[_s]=(uint32_t)ins; }\n    if (ins + 5u <= size) { uint32_t _s=lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u),hb); W_G2++; if (big[_s]==(uint32_t)ins) I_G2++; big[_s]=(uint32_t)ins; }\n    if (ins + 7u <= size) { uint32_t _s=lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u),hb); W_G1++; if (big[_s]==(uint32_t)ins) I_G1++; big[_s]=(uint32_t)ins; }", 1),
    # --- D5a g6b tail block (now unique) ---
    ("    if (ins + 5u <= size)\n        big[lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u),\n                         hb)] = (uint32_t)ins;\n    if (ins + 7u <= size)\n        big[lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u),\n                         hb)] = (uint32_t)ins;",
     "    if (ins + 5u <= size) { uint32_t _s=lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u),hb); W_GB2++; if (big[_s]==(uint32_t)ins) I_GB2++; big[_s]=(uint32_t)ins; }\n    if (ins + 7u <= size) { uint32_t _s=lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u),hb); W_GB1++; if (big[_s]==(uint32_t)ins) I_GB1++; big[_s]=(uint32_t)ins; }", 1),
    # --- D5a s2link ---
    ("        prev[ins] = head[s];\n        head[s] = (int32_t)ins;",
     "        { W_S2L++; if (head[s]==(int32_t)ins) I_S2H++; prev[ins] = head[s]; head[s] = (int32_t)ins; }", 1),
    # --- D5b vis entries (selector + gap) ---
    ("static void lzmesh_h1_catchup(int32_t *head, int32_t *prev,\n                              uint32_t *big, uint32_t *small,\n                              unsigned char *vis,\n                              const uint8_t *src, size_t size,\n                              size_t ins, size_t m, size_t end,\n                              unsigned hb, int level, size_t span_lo,\n                              unsigned char *stored) {",
     "static void lzmesh_h1_catchup(int32_t *head, int32_t *prev,\n                              uint32_t *big, uint32_t *small,\n                              unsigned char *vis,\n                              const uint8_t *src, size_t size,\n                              size_t ins, size_t m, size_t end,\n                              unsigned hb, int level, size_t span_lo,\n                              unsigned char *stored) {\n    D_VSEL=0; D_V_CALLS[0]++; D_V_GAPB[0]+=(m-ins); D_V_HIST[0][D_hbuck(m-ins)]++;", 1),
    ("static void lzmesh_i4_windows(int32_t *head, int32_t *prev,\n                              uint32_t *big,\n                              unsigned char *vis,\n                              const uint8_t *src, size_t size,\n                              size_t ins, size_t m, unsigned hb) {",
     "static void lzmesh_i4_windows(int32_t *head, int32_t *prev,\n                              uint32_t *big,\n                              unsigned char *vis,\n                              const uint8_t *src, size_t size,\n                              size_t ins, size_t m, unsigned hb) {\n    D_VSEL=1; D_V_CALLS[1]++; D_V_GAPB[1]+=(m-ins); D_V_HIST[1][D_hbuck(m-ins)]++;", 1),
    ("static void lzmesh_i5_catchup(int32_t *head, int32_t *prev,\n                              uint32_t *big, uint32_t *small,\n                              unsigned char *vis,\n                              const uint8_t *src, size_t size,\n                              size_t ins, size_t m, size_t end,\n                              unsigned hb, int level, size_t span_lo,\n                              const unsigned char *i5v,\n                              const unsigned char *i5m, uint32_t tdist,\n                              const lzmesh_i5_mode *md) {",
     "static void lzmesh_i5_catchup(int32_t *head, int32_t *prev,\n                              uint32_t *big, uint32_t *small,\n                              unsigned char *vis,\n                              const uint8_t *src, size_t size,\n                              size_t ins, size_t m, size_t end,\n                              unsigned hb, int level, size_t span_lo,\n                              const unsigned char *i5v,\n                              const unsigned char *i5m, uint32_t tdist,\n                              const lzmesh_i5_mode *md) {\n    D_VSEL=2; D_V_CALLS[2]++; D_V_GAPB[2]+=(m-ins); D_V_HIST[2][D_hbuck(m-ins)]++;", 1),
    # --- D5b shared loops (all 3 sites, indexed) ---
    ("        vis[v] = 1u;",
     "        vis[v] = 1u; D_V_MARKS[D_VSEL]++;", 3),
    ("    for (i = m; i > ins;) {\n        --i;",
     "    for (i = m; i > ins;) {\n        --i; D_V_SCAN[D_VSEL]++;", 3),
    # --- D5c span3 verdicts ---
    ("        int r = md->rss;",
     "        int r = md->rss;\n        D_C_SP3++;", 1),
    ("            if (end1) {\n                /* Q1:",
     "            if (end1) { D_C_END1++;\n                /* Q1:", 1),
    ("                if (rl >= 4u)\n                    skip = 1;",
     "                D_RL_HIST[D_hbuck(rl)]++;\n                if (rl >= 4u) { D_C_END1SK++; skip = 1; }", 1),
    ("            } else if (cur != LZMESH_U2_EMPTY && cur < size\n                && tdist <= 19u\n                && lzmesh_i5_heq(src, size, cur, i, 3u)) {",
     "            } else if (cur != LZMESH_U2_EMPTY && cur < size\n                && tdist <= 19u\n                && lzmesh_i5_heq(src, size, cur, i, 3u)) {\n                D_C_JOINT++;", 1),
    ("                if (legA || legB)\n                    skip = 1;",
     "                if (legA) D_C_LEGA++; if (legB) D_C_LEGB++;\n                if (legA || legB)\n                    skip = 1;", 1),
    ("        if (!skip && !kdskip && !f3skip && !nsskip && !tcskip) {",
     "        { if (skip) D_C_SSK++; if (kdskip) D_C_SKD++; if (f3skip) D_C_SF3++; if (nsskip) D_C_SNS++; if (tcskip) D_C_STC++; }\n        if (!skip && !kdskip && !f3skip && !nsskip && !tcskip) {", 1),
    ("        if (!kdskip && !f3skip && !nsskip && !tcskip) {",
     "        { if (kdskip) D_C_DKD++; if (f3skip) D_C_DF3++; if (nsskip) D_C_DNS++; if (tcskip) D_C_DTC++; }\n        if (!kdskip && !f3skip && !nsskip && !tcskip) {", 1),
    ("            if (cur != 0u && !kdskip && !f3skip && !nsskip && !tcskip) {",
     "            { if (cur==0u) D_C_FPOS0++; if (kdskip) D_C_FKD++; if (f3skip) D_C_FF3++; if (nsskip) D_C_FNS++; if (tcskip) D_C_FTC++; }\n            if (cur != 0u && !kdskip && !f3skip && !nsskip && !tcskip) {", 1),
    ("static int lzmesh_i5_heq(const uint8_t *src, size_t size, uint32_t cur,\n                         size_t i, unsigned hd) {",
     "static int lzmesh_i5_heq(const uint8_t *src, size_t size, uint32_t cur,\n                         size_t i, unsigned hd) {\n    D_HEQ++;", 1),
    # --- D5d qlink + walks ---
    ("    if (qlink != NULL && cur != (uint32_t)i)\n        qlink[i] = cur;",
     "    if (qlink != NULL && cur != (uint32_t)i) {\n        D_QLINK_WR++;\n        qlink[i] = cur;\n    }", 1),
    ("            uint32_t c = sprev[q];\n            size_t steps = 0u;",
     "            uint32_t c = sprev[q];\n            size_t steps = 0u;\n            D_W9_WALKS++;", 1),
    # --- P1a cuts ---
    ("            size_t nh = 0u;\n            while (nh < ncut && pos >= cuts[nh])\n                nh++;",
     "            size_t nh = 0u;\n            D_P1A_E1++; D_P1A_H1[D_hbuck(ncut)]++;\n            while (nh < ncut && pos >= cuts[nh])\n                { nh++; D_P1A_IT1++; }", 1),
    ("                size_t ci = ncut_seen;\n                while (ci < ncut && cuts[ci] <= pos)\n                    ci++;",
     "                size_t ci = ncut_seen;\n                D_P1A_E2++; D_P1A_H2[D_hbuck(ncut)]++;\n                while (ci < ncut && cuts[ci] <= pos)\n                    { ci++; D_P1A_IT2++; }", 1),
    # --- P1b tier ---
    ("static int lzmesh_i4_tier(const uint8_t *src, size_t size, size_t pos,\n                          const uint32_t *big, const uint32_t *small,\n                          unsigned hb) {",
     "static int lzmesh_i4_tier(const uint8_t *src, size_t size, size_t pos,\n                          const uint32_t *big, const uint32_t *small,\n                          unsigned hb) {\n    D_T_CALLS++; if (pos==D_T_PREVPOS) D_T_SAMEPOS++; D_T_PREVPOS=pos;", 1),
    ("&& lzmesh_u2_head_eq(src + pos, src + q, 7u))\n            return 7;",
     "&& lzmesh_u2_head_eq(src + pos, src + q, 7u))\n            { D_T7++; return 7; }", 1),
    ("&& lzmesh_u2_head_eq(src + pos, src + q, 5u))\n            return 5;",
     "&& lzmesh_u2_head_eq(src + pos, src + q, 5u))\n            { D_T5++; return 5; }", 1),
    ("&& lzmesh_u2_head_eq(src + pos, src + q, 3u))\n            return 3;\n    }\n    return 0;",
     "&& lzmesh_u2_head_eq(src + pos, src + q, 3u))\n            { D_T3++; return 3; }\n    }\n    D_T0++;\n    return 0;", 1),
]

CELLS = [
    ("text-256k.bin", "e01"), ("text-256k.bin", "e05"), ("text-256k.bin", "e09"),
    ("mixed-128k.bin", "e01"), ("mixed-128k.bin", "e05"), ("mixed-128k.bin", "e09"),
    ("zeros-64k.bin", "e01"), ("zeros-64k.bin", "e05"), ("zeros-64k.bin", "e09"),
]


def main():
    only_patch = "--patch-only" in sys.argv
    os.makedirs(BED, exist_ok=True)
    with open(SRC) as f:
        src = f.read()
    for anchor, repl, expect in PATCHES:
        n = src.count(anchor)
        if n != expect:
            sys.exit(f"ANCHOR x{n} (want {expect}): {anchor[:90]!r}")
        src = src.replace(anchor, repl)
    bed_c = BED + "/enc_d5.c"
    with open(bed_c, "w") as f:
        f.write(src)
    print(f"patched OK ({len(PATCHES)} groups)")
    if only_patch:
        return
    cc = ["cc", "-O2", "-std=c11", "-Wall", "-Wextra",
          "-I" + ROOT + "/port/include", "-o", BED + "/port_cli_bed",
          bed_c, ROOT + "/port/src/lzmesh_dec.c", ROOT + "/port/src/port_cli.c"]
    r = subprocess.run(cc, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("BED BUILD FAIL:\n" + r.stderr[-3000:])
    cc0 = ["cc", "-O2", "-std=c11", "-Wall", "-Wextra",
           "-I" + ROOT + "/port/include", "-o", BED + "/port_cli_base",
           ROOT + "/port/src/lzmesh_enc.c",
           ROOT + "/port/src/lzmesh_dec.c", ROOT + "/port/src/port_cli.c"]
    r = subprocess.run(cc0, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("BASE BUILD FAIL:\n" + r.stderr[-3000:])
    print("bed+base build OK")
    outdir = BED + "/out"
    os.makedirs(outdir, exist_ok=True)
    all_ident = True
    for corpus, sel in CELLS:
        with open(ROOT + "/port/bench/corpus/" + corpus, "rb") as f:
            data = f.read()
        b = subprocess.run([BED + "/port_cli_bed", "enc", sel],
                           input=data, capture_output=True)
        o = subprocess.run([BED + "/port_cli_base", "enc", sel],
                           input=data, capture_output=True)
        ident = (b.returncode == o.returncode == 0 and b.stdout == o.stdout)
        all_ident &= ident
        tag = f"{corpus}:{sel}"
        with open(f"{outdir}/{tag}.census", "w") as f:
            f.write(b.stderr.decode())
        print(f"--- {tag} takes-IDENT={ident} out={len(b.stdout)}B")
        for line in b.stderr.decode().splitlines():
            if line.startswith("CENSUS"):
                print("   ", line)
    print("ALL-IDENT" if all_ident else "DIVERGED (bed bug)")


if __name__ == "__main__":
    main()

