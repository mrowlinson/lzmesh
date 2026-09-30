#!/usr/bin/env python3
"""B-SPANREAD bed patch (p18-finder): per-store read-before-overwrite census.

Shadow tag per big/small slot: writer-kind (low 7 bits) + read-flag (0x80).
Stores attribute liveness to the overwritten writer; cascade slot-reads set
the flag. Tags reset in sync with tables (u2_init hook). Drain at re-init +
at exit. Zero behavior change (separate arrays, pure recompute).

Kinds: 0 INIT 1 SP_H3 2 SP_H2 3 SP_H1 4 FL_H3 5 FL_H2 6 FL_H1 7 DR_H3
        8 DR_H2 9 DR_H1 10 WIN_H2 11 SB_H2 12 SB_H1.
L5 writers (h1/i4/k2 paths) are NOT tagged: L5 verdicts out of scope;
L9-only verdicts. i4_tier (L5-only reader) examines counted separately.

Usage: bed_p18_spanread.py <src/lzmesh_enc.c>  (patches in place; copy first)
Gates: anchors x1 + 0 warnings + bed==base IDENT 12/12 before any verdict.
"""
import sys

HDR = r'''
/* === B-SPANREAD bed (p18-finder; bed-only, shadow tags) === */
#define BSPAN_NBIG ((size_t)1 << 21)
#define BSPAN_NSMALL 4096u
static unsigned char bspan_big[(size_t)1 << 21];
static unsigned char bspan_small[4096];
static unsigned long long B_stores[16], B_live[16], B_exc[8], B_oob, B_ninit;
static void bspan_drain(void) {
    size_t i;
    unsigned o;
    for (i = 0; i < BSPAN_NBIG; i++) {
        o = bspan_big[i];
        if (o & 0x80u)
            B_live[o & 0x7Fu]++;
    }
    for (i = 0; i < BSPAN_NSMALL; i++) {
        o = bspan_small[i];
        if (o & 0x80u)
            B_live[o & 0x7Fu]++;
    }
}
static void bspan_reinit(void) {
    bspan_drain();
    memset(bspan_big, 0, sizeof bspan_big);
    memset(bspan_small, 0, sizeof bspan_small);
    B_ninit++;
}
static void bspan_stb(uint32_t s, unsigned k) {
    unsigned o;
    if ((size_t)s >= BSPAN_NBIG) { B_oob++; return; }
    o = bspan_big[s];
    if (o & 0x80u)
        B_live[o & 0x7Fu]++;
    B_stores[k]++;
    bspan_big[s] = (unsigned char)k;
}
static void bspan_sts(uint32_t s, unsigned k) {
    unsigned o;
    if ((size_t)s >= BSPAN_NSMALL) { B_oob++; return; }
    o = bspan_small[s];
    if (o & 0x80u)
        B_live[o & 0x7Fu]++;
    B_stores[k]++;
    bspan_small[s] = (unsigned char)k;
}
static void bspan_exb(uint32_t s, unsigned w) {
    if ((size_t)s >= BSPAN_NBIG) { B_oob++; return; }
    bspan_big[s] |= 0x80u;
    B_exc[w]++;
}
static void bspan_exs(uint32_t s, unsigned w) {
    if ((size_t)s >= BSPAN_NSMALL) { B_oob++; return; }
    bspan_small[s] |= 0x80u;
    B_exc[w]++;
}
/* examine channels: 0 slot-h1 1 slot-h2 2 slot-h3 3 i4-h1 4 i4-h2 5 i4-h3 */
static void bspan_dump(void) {
    int i;
    if (getenv("BED_SPANREAD") == NULL)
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
/* === end B-SPANREAD === */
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
 # 1. tag reset in sync with table init
 ("    memset(big, 0xFF, n * sizeof *big);",
  "    memset(big, 0xFF, n * sizeof *big);\n    bspan_reinit();"),
 # 2. slot h1 examine
 ("    if (pos + 7u <= size) {\n        q = big[lzmesh_u2_h1(p11_fused ? (p11_w8 & 0xFFFFFFFFFFFFFFull)\n                                       : lzmesh_u2_load_n(src + pos, 7u),\n                             hb)];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 7u)) {",
  "    if (pos + 7u <= size) {\n        bspan_exb(" + H1EX + ", 0);\n        q = big[lzmesh_u2_h1(p11_fused ? (p11_w8 & 0xFFFFFFFFFFFFFFull)\n                                       : lzmesh_u2_load_n(src + pos, 7u),\n                             hb)];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 7u)) {"),
 # 3. slot h2 examine
 ("    if (pos + 5u <= size) {\n        q = big[lzmesh_u2_h2(p11_fused ? (p11_w8 & 0xFFFFFFFFFFull)\n                                       : lzmesh_u2_load_n(src + pos, 5u),\n                             hb)];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 5u)) {",
  "    if (pos + 5u <= size) {\n        bspan_exb(" + H2EX + ", 1);\n        q = big[lzmesh_u2_h2(p11_fused ? (p11_w8 & 0xFFFFFFFFFFull)\n                                       : lzmesh_u2_load_n(src + pos, 5u),\n                             hb)];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 5u)) {"),
 # 4. slot h3 examine (s in scope)
 ("        q = small[s];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 3u)) {",
  "        bspan_exs(s, 2);\n        q = small[s];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 3u)) {"),
 # 5. i4 h1 examine (mirror arm, counted separately)
 ("        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 7u))\n            return 7;",
  "        bspan_exb(" + H1EX + ", 3);\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 7u))\n            return 7;"),
 # 6. i4 h2 examine
 ("        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 5u))\n            return 5;",
  "        bspan_exb(" + H2EX + ", 4);\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 5u))\n            return 5;"),
 # 7. i4 h3 examine
 ("        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 3u))\n            return 3;",
  "        bspan_exs(" + H3I4 + ", 5);\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 3u))\n            return 3;"),
 # 8. SPAN_H3 store
 ("            lzmesh_w9_prev_record(md->qlink, cur, i);\n            small[s] = (uint32_t)i;",
  "            bspan_sts(s, 1);\n            lzmesh_w9_prev_record(md->qlink, cur, i);\n            small[s] = (uint32_t)i;"),
 # 9. SPAN_H2 store
 ('                lzmesh_i5_tr(s, i, "span");\n            big[s] = (uint32_t)i;',
  '                lzmesh_i5_tr(s, i, "span");\n            bspan_stb(s, 2);\n            big[s] = (uint32_t)i;'),
 # 10. SPAN_H1 store
 ("                big[s1] = (uint32_t)i;",
  "                bspan_stb(s1, 3);\n                big[s1] = (uint32_t)i;"),
 # 11. FLOOD_H3 store
 ("                lzmesh_w9_prev_record(md->qlink, cur, i);\n                small[s] = (uint32_t)i;",
  "                bspan_sts(s, 4);\n                lzmesh_w9_prev_record(md->qlink, cur, i);\n                small[s] = (uint32_t)i;"),
 # 12. FLOOD_H2 store
 ('                    lzmesh_i5_tr(s, i, "flood2");\n                big[s] = (uint32_t)i;',
  '                    lzmesh_i5_tr(s, i, "flood2");\n                bspan_stb(s, 5);\n                big[s] = (uint32_t)i;'),
 # 13. FLOOD_H1 store
 ('                    lzmesh_i5_tr(s, i, "flood1");\n                big[s] = (uint32_t)i;',
  '                    lzmesh_i5_tr(s, i, "flood1");\n                bspan_stb(s, 6);\n                big[s] = (uint32_t)i;'),
 # 14. DIR_H3 store
 ("            lzmesh_w9_prev_record(md->qlink, cur, pos);\n            small[s3] = (uint32_t)pos;",
  "            bspan_sts(s3, 7);\n            lzmesh_w9_prev_record(md->qlink, cur, pos);\n            small[s3] = (uint32_t)pos;"),
 # 15. DIR_H2 store
 ('            lzmesh_i5_tr(s, pos, "direct");\n        big[s] = (uint32_t)pos;',
  '            lzmesh_i5_tr(s, pos, "direct");\n        bspan_stb(s, 8);\n        big[s] = (uint32_t)pos;'),
 # 16. DIR_H1 store
 ("        big[s1] = (uint32_t)pos;",
  "        bspan_stb(s1, 9);\n        big[s1] = (uint32_t)pos;"),
 # 17. WIN_H2 store
 ('                    lzmesh_i5_tr(s, i, "win2");\n                big[s] = (uint32_t)i;',
  '                    lzmesh_i5_tr(s, i, "win2");\n                bspan_stb(s, 10);\n                big[s] = (uint32_t)i;'),
 # 18. SB_H2 store
 ('                lzmesh_i5_tr(s, i, "skip2");\n            big[s] = (uint32_t)i;',
  '                lzmesh_i5_tr(s, i, "skip2");\n            bspan_stb(s, 11);\n            big[s] = (uint32_t)i;'),
 # 19. SB_H1 store
 ('                lzmesh_i5_tr(s, i, "skip1");\n            big[s] = (uint32_t)i;',
  '                lzmesh_i5_tr(s, i, "skip1");\n            bspan_stb(s, 12);\n            big[s] = (uint32_t)i;'),
]


def main():
    path = sys.argv[1]
    src = open(path).read()
    for i, (a, b) in enumerate(P):
        n = src.count(a)
        assert n == 1, f"patch {i}: anchor x{n}\n{a[:120]}"
        src = src.replace(a, b, 1)
    open(path, "w").write(src)
    print(f"B-SPANREAD patched {len(P)} sites OK")


if __name__ == "__main__":
    main()
