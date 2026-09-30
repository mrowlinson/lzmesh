#!/usr/bin/env python3
"""B-SPANLIVE bed patch (p18-finder): span-live pattern census (phase 2).

Extends B-SPANREAD shadow tags with writer sidecars (wpos,tm,tend,tdist) +
reader sidecars (rpos,rtier); emits one BSPAND detail line per LIVE span
store (kinds 1-3) at overwrite/drain. BSPAN summary lines kept for
cross-check vs phase 1 (must match EXACTLY). Tags reset at the REAL table
init (inline memsets in u37_parse; lzmesh_u2_init is dead code, no callers).
Zero behavior change.

Usage: bed_p18_spanlive.py <src/lzmesh_enc.c>  (patches in place; copy first)
Gates: anchors x1 + 0 warnings + bed==base IDENT 12/12 + BSPAN==phase1.
"""
import sys

HDR = r'''
/* === B-SPANLIVE bed (p18-finder; bed-only, shadow tags + sidecars) === */
#define BSPAN_NBIG ((size_t)1 << 21)
#define BSPAN_NSMALL 4096u
static unsigned char bspan_big[(size_t)1 << 21];
static unsigned char bspan_small[4096];
static uint32_t bspan_big_wpos[(size_t)1 << 21];
static uint32_t bspan_big_tm[(size_t)1 << 21];
static uint32_t bspan_big_te[(size_t)1 << 21];
static uint32_t bspan_big_td[(size_t)1 << 21];
static uint32_t bspan_big_rp[(size_t)1 << 21];
static unsigned char bspan_big_rt[(size_t)1 << 21];
static uint32_t bspan_small_wpos[4096];
static uint32_t bspan_small_tm[4096];
static uint32_t bspan_small_te[4096];
static uint32_t bspan_small_td[4096];
static uint32_t bspan_small_rp[4096];
static unsigned char bspan_small_rt[4096];
static unsigned long long B_stores[16], B_live[16], B_exc[8], B_oob, B_ninit;
static int bspan_detail = -1;
static void bspan_emit(unsigned k, uint32_t wpos, uint32_t tm, uint32_t te,
                       uint32_t td, uint32_t rpos, unsigned rt) {
    if (bspan_detail == -1)
        bspan_detail = (getenv("BED_SPANLIVE") != NULL) ? 1 : 0;
    if (k >= 1u && k <= 3u && bspan_detail)
        fprintf(stderr, "BSPAND k=%u w=%u tm=%u te=%u td=%u r=%u rt=%u\n",
                k, wpos, tm, te, td, rpos, rt);
}
static void bspan_livehit(unsigned o, uint32_t wpos, uint32_t tm, uint32_t te,
                          uint32_t td, uint32_t rpos, unsigned rt) {
    B_live[o & 0x7Fu]++;
    bspan_emit(o & 0x7Fu, wpos, tm, te, td, rpos, rt);
}
static void bspan_drain(void) {
    size_t i;
    unsigned o;
    for (i = 0; i < BSPAN_NBIG; i++) {
        o = bspan_big[i];
        if (o & 0x80u)
            bspan_livehit(o, bspan_big_wpos[i], bspan_big_tm[i],
                          bspan_big_te[i], bspan_big_td[i], bspan_big_rp[i],
                          bspan_big_rt[i]);
    }
    for (i = 0; i < BSPAN_NSMALL; i++) {
        o = bspan_small[i];
        if (o & 0x80u)
            bspan_livehit(o, bspan_small_wpos[i], bspan_small_tm[i],
                          bspan_small_te[i], bspan_small_td[i],
                          bspan_small_rp[i], bspan_small_rt[i]);
    }
}
static void bspan_reinit(void) {
    bspan_drain();
    memset(bspan_big, 0, sizeof bspan_big);
    memset(bspan_small, 0, sizeof bspan_small);
    B_ninit++;
}
static void bspan_stb(uint32_t s, unsigned k, uint32_t wpos, uint32_t tm,
                      uint32_t te, uint32_t td) {
    unsigned o;
    if ((size_t)s >= BSPAN_NBIG) { B_oob++; return; }
    o = bspan_big[s];
    if (o & 0x80u)
        bspan_livehit(o, bspan_big_wpos[s], bspan_big_tm[s], bspan_big_te[s],
                      bspan_big_td[s], bspan_big_rp[s], bspan_big_rt[s]);
    B_stores[k]++;
    bspan_big[s] = (unsigned char)k;
    bspan_big_wpos[s] = wpos;
    bspan_big_tm[s] = tm;
    bspan_big_te[s] = te;
    bspan_big_td[s] = td;
}
static void bspan_sts(uint32_t s, unsigned k, uint32_t wpos, uint32_t tm,
                      uint32_t te, uint32_t td) {
    unsigned o;
    if ((size_t)s >= BSPAN_NSMALL) { B_oob++; return; }
    o = bspan_small[s];
    if (o & 0x80u)
        bspan_livehit(o, bspan_small_wpos[s], bspan_small_tm[s],
                      bspan_small_te[s], bspan_small_td[s], bspan_small_rp[s],
                      bspan_small_rt[s]);
    B_stores[k]++;
    bspan_small[s] = (unsigned char)k;
    bspan_small_wpos[s] = wpos;
    bspan_small_tm[s] = tm;
    bspan_small_te[s] = te;
    bspan_small_td[s] = td;
}
static void bspan_exb(uint32_t s, unsigned w, uint32_t rpos) {
    if ((size_t)s >= BSPAN_NBIG) { B_oob++; return; }
    bspan_big[s] |= 0x80u;
    bspan_big_rp[s] = rpos;
    bspan_big_rt[s] = (unsigned char)w;
    B_exc[w]++;
}
static void bspan_exs(uint32_t s, unsigned w, uint32_t rpos) {
    if ((size_t)s >= BSPAN_NSMALL) { B_oob++; return; }
    bspan_small[s] |= 0x80u;
    bspan_small_rp[s] = rpos;
    bspan_small_rt[s] = (unsigned char)w;
    B_exc[w]++;
}
/* examine channels: 0 slot-h1 1 slot-h2 2 slot-h3 3 i4-h1 4 i4-h2 5 i4-h3 */
static void bspan_dump(void) {
    int i;
    if (getenv("BED_SPANLIVE") == NULL && getenv("BED_SPANREAD") == NULL)
        return;
    bspan_drain();
    for (i = 0; i < 13; i++)
        fprintf(stderr, "BSPAN stores_%d=%llu live_%d=%llu\n",
                i, (unsigned long long)B_stores[i],
                i, (unsigned long long)B_live[i]);
    for (i = 0; i < 6; i++)
        fprintf(stderr, "BSPAN exc_%d=%llu\n", i, (unsigned long long)B_exc[i]);
    fprintf(stderr, "BSPAN oob=%llu ninit=%llu\n",
            (unsigned long long)B_oob, (unsigned long long)B_ninit);
}
__attribute__((constructor)) static void bspan_reg(void) {
    atexit(bspan_dump);
}
/* === end B-SPANLIVE === */
'''

H1EX = ("lzmesh_u2_h1(p11_fused ? (p11_w8 & 0xFFFFFFFFFFFFFFull)"
        " : lzmesh_u2_load_n(src + pos, 7u), hb)")
H2EX = ("lzmesh_u2_h2(p11_fused ? (p11_w8 & 0xFFFFFFFFFFull)"
        " : lzmesh_u2_load_n(src + pos, 5u), hb)")
H3I4 = ("lzmesh_u2_h3((uint32_t)(p11_fused ? (p11_w8 & 0xFFFFFFu)"
        " : lzmesh_u2_load_n(src + pos, 3u)))")

P = [
 # 0. header before table_bytes (first use is u2_init below it)
 ("size_t lzmesh_u2_table_bytes(unsigned hb, int level) {",
  HDR + "\nsize_t lzmesh_u2_table_bytes(unsigned hb, int level) {"),
 # 1. tag reset at the REAL table init (inline in u37_parse; u2_init dead)
 ("        memset(big, 0xFF, nbig * sizeof *big);",
  "        memset(big, 0xFF, nbig * sizeof *big);\n        bspan_reinit();"),
 # 2. slot h1 examine
 ("    if (pos + 7u <= size) {\n        q = big[lzmesh_u2_h1(p11_fused ? (p11_w8 & 0xFFFFFFFFFFFFFFull)\n                                       : lzmesh_u2_load_n(src + pos, 7u),\n                             hb)];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 7u)) {",
  "    if (pos + 7u <= size) {\n        bspan_exb(" + H1EX + ", 0, (uint32_t)pos);\n        q = big[lzmesh_u2_h1(p11_fused ? (p11_w8 & 0xFFFFFFFFFFFFFFull)\n                                       : lzmesh_u2_load_n(src + pos, 7u),\n                             hb)];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 7u)) {"),
 # 3. slot h2 examine
 ("    if (pos + 5u <= size) {\n        q = big[lzmesh_u2_h2(p11_fused ? (p11_w8 & 0xFFFFFFFFFFull)\n                                       : lzmesh_u2_load_n(src + pos, 5u),\n                             hb)];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 5u)) {",
  "    if (pos + 5u <= size) {\n        bspan_exb(" + H2EX + ", 1, (uint32_t)pos);\n        q = big[lzmesh_u2_h2(p11_fused ? (p11_w8 & 0xFFFFFFFFFFull)\n                                       : lzmesh_u2_load_n(src + pos, 5u),\n                             hb)];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 5u)) {"),
 # 4. slot h3 examine (s in scope)
 ("        q = small[s];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 3u)) {",
  "        bspan_exs(s, 2, (uint32_t)pos);\n        q = small[s];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 3u)) {"),
 # 5. i4 h1 examine (mirror arm, counted separately)
 ("        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 7u))\n            return 7;",
  "        bspan_exb(" + H1EX + ", 3, (uint32_t)pos);\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 7u))\n            return 7;"),
 # 6. i4 h2 examine
 ("        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 5u))\n            return 5;",
  "        bspan_exb(" + H2EX + ", 4, (uint32_t)pos);\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 5u))\n            return 5;"),
 # 7. i4 h3 examine
 ("        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 3u))\n            return 3;",
  "        bspan_exs(" + H3I4 + ", 5, (uint32_t)pos);\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 3u))\n            return 3;"),
 # 8. SPAN_H3 store
 ("            lzmesh_w9_prev_record(md->qlink, cur, i);\n            small[s] = (uint32_t)i;",
  "            bspan_sts(s, 1, (uint32_t)i, (uint32_t)tm, (uint32_t)tend, tdist);\n            lzmesh_w9_prev_record(md->qlink, cur, i);\n            small[s] = (uint32_t)i;"),
 # 9. SPAN_H2 store
 ('                lzmesh_i5_tr(s, i, "span");\n            big[s] = (uint32_t)i;',
  '                lzmesh_i5_tr(s, i, "span");\n            bspan_stb(s, 2, (uint32_t)i, (uint32_t)tm, (uint32_t)tend, tdist);\n            big[s] = (uint32_t)i;'),
 # 10. SPAN_H1 store
 ("                big[s1] = (uint32_t)i;",
  "                bspan_stb(s1, 3, (uint32_t)i, (uint32_t)tm, (uint32_t)tend, tdist);\n                big[s1] = (uint32_t)i;"),
 # 11. FLOOD_H3 store
 ("                lzmesh_w9_prev_record(md->qlink, cur, i);\n                small[s] = (uint32_t)i;",
  "                bspan_sts(s, 4, (uint32_t)i, 0u, 0u, 0u);\n                lzmesh_w9_prev_record(md->qlink, cur, i);\n                small[s] = (uint32_t)i;"),
 # 12. FLOOD_H2 store
 ('                    lzmesh_i5_tr(s, i, "flood2");\n                big[s] = (uint32_t)i;',
  '                    lzmesh_i5_tr(s, i, "flood2");\n                bspan_stb(s, 5, (uint32_t)i, 0u, 0u, 0u);\n                big[s] = (uint32_t)i;'),
 # 13. FLOOD_H1 store
 ('                    lzmesh_i5_tr(s, i, "flood1");\n                big[s] = (uint32_t)i;',
  '                    lzmesh_i5_tr(s, i, "flood1");\n                bspan_stb(s, 6, (uint32_t)i, 0u, 0u, 0u);\n                big[s] = (uint32_t)i;'),
 # 14. DIR_H3 store
 ("            lzmesh_w9_prev_record(md->qlink, cur, pos);\n            small[s3] = (uint32_t)pos;",
  "            bspan_sts(s3, 7, (uint32_t)pos, 0u, 0u, 0u);\n            lzmesh_w9_prev_record(md->qlink, cur, pos);\n            small[s3] = (uint32_t)pos;"),
 # 15. DIR_H2 store
 ('            lzmesh_i5_tr(s, pos, "direct");\n        big[s] = (uint32_t)pos;',
  '            lzmesh_i5_tr(s, pos, "direct");\n        bspan_stb(s, 8, (uint32_t)pos, 0u, 0u, 0u);\n        big[s] = (uint32_t)pos;'),
 # 16. DIR_H1 store
 ("        big[s1] = (uint32_t)pos;",
  "        bspan_stb(s1, 9, (uint32_t)pos, 0u, 0u, 0u);\n        big[s1] = (uint32_t)pos;"),
 # 17. WIN_H2 store
 ('                    lzmesh_i5_tr(s, i, "win2");\n                big[s] = (uint32_t)i;',
  '                    lzmesh_i5_tr(s, i, "win2");\n                bspan_stb(s, 10, (uint32_t)i, 0u, 0u, 0u);\n                big[s] = (uint32_t)i;'),
 # 18. SB_H2 store
 ('                lzmesh_i5_tr(s, i, "skip2");\n            big[s] = (uint32_t)i;',
  '                lzmesh_i5_tr(s, i, "skip2");\n            bspan_stb(s, 11, (uint32_t)i, 0u, 0u, 0u);\n            big[s] = (uint32_t)i;'),
 # 19. SB_H1 store
 ('                lzmesh_i5_tr(s, i, "skip1");\n            big[s] = (uint32_t)i;',
  '                lzmesh_i5_tr(s, i, "skip1");\n            bspan_stb(s, 12, (uint32_t)i, 0u, 0u, 0u);\n            big[s] = (uint32_t)i;'),
]


def main():
    path = sys.argv[1]
    src = open(path).read()
    for i, (a, b) in enumerate(P):
        n = src.count(a)
        assert n == 1, f"patch {i}: anchor x{n}\n{a[:120]}"
        src = src.replace(a, b, 1)
    open(path, "w").write(src)
    print(f"B-SPANLIVE patched {len(P)} sites OK")


if __name__ == "__main__":
    main()
