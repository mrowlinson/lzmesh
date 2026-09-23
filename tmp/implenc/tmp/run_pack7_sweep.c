/* pack7 sweep: emit reconstructed inputs via lzmesh_encode (0xE01),
 * byte-compare vs FILED Q10/Q11 goldens only. No oracle contact. */
#include <stdio.h>
#include <string.h>
#include "lzmesh.h"

static int hexch(char c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    return -1;
}
static size_t unhex(const char *h, uint8_t *out, size_t cap) {
    size_t n = strlen(h) / 2, i;
    if (n > cap) return 0;
    for (i = 0; i < n; i++) {
        int a = hexch(h[2*i]), b = hexch(h[2*i+1]);
        if (a < 0 || b < 0) return 0;
        out[i] = (uint8_t)((a << 4) | b);
    }
    return n;
}
static void hexprint(const uint8_t *p, size_t n) {
    size_t i;
    for (i = 0; i < n; i++) printf("%02x", p[i]);
}

/* goldens: filed bytes only (Q10-ANSWERS / Q11-ANSWERS Appendix A) */
static const char *G_d06 = "01160000000c000c0041070c49000100010001000000ff";
static const char *G_h6 = "01fe01000044004900010102020303040405050606070708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff2fffaa01000012070100000808020100060033000100ff";
static const char *G_e5 = "01fe010000400045000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff032522ff6b010000061306020000080800020008002c000200ff";
static const char *G_f1 = "01000200001200120041427fffdd0100000108020100050002000100ff";
static const char *G_f2 = "01000200001500150041424344ff00ffdb0100000308020100060004000100ff";
static const char *G_f3 = "010002000021002600000102030405060708090a0b0c0d0e0fff0cffcf0100000f020100000808020100060010000100ff";
static const char *G_f4 = "01000200000e000e0041420747f640000200020002000000ff";

static uint8_t IN_d06[22], IN_h6[510], IN_e5[510], IN_f1[512], IN_f2[512],
    IN_f3[512], IN_f4[512], GOLD[100], EMIT[4096];

static void build_inputs(void) {
    size_t i, p;
    uint8_t lit51[51] = {1,1,2,2,3,3,4,4,5,5,6,6,7,7,
        8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,
        29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44};
    memset(IN_d06, 0x41, sizeof IN_d06);
    /* h6: filed lit bytes + d51 match replay (pack6f FLUSH2 decode). */
    memcpy(IN_h6, lit51, 51);
    for (i = 51; i < 510; i++) IN_h6[i] = IN_h6[i-51];
    /* e5 HYPOTHESIS: [01..07]x10 ++ [01..2c]x10 = 70+440 = 510. */
    p = 0;
    for (i = 0; i < 10; i++) { unsigned k; for (k = 1; k <= 7; k++) IN_e5[p++] = (uint8_t)k; }
    for (i = 0; i < 10; i++) { unsigned k; for (k = 1; k <= 44; k++) IN_e5[p++] = (uint8_t)k; }
    for (i = 0; i < 512; i++) IN_f1[i] = (uint8_t)(0x41 + (i & 1));
    for (i = 0; i < 512; i++) IN_f2[i] = (uint8_t)(0x41 + (i & 3));
    for (i = 0; i < 512; i++) IN_f3[i] = (uint8_t)(i & 15);
    for (i = 0; i < 256; i++) IN_f4[i] = 0x41;
    for (i = 256; i < 512; i++) IN_f4[i] = 0x42;
}

static void one(const char *name, const uint8_t *in, size_t nn, const char *ghex) {
    size_t gn = unhex(ghex, GOLD, sizeof GOLD);
    size_t w, fo = 0, i, first = 0;
    int dif = 0, found = 0;
    size_t rh = 0, rb = 0, rf = 0, re = 0; /* region diff counts */
    w = lzmesh_encode(EMIT, sizeof EMIT, in, nn, NULL, 0xE01);
    printf("== %s in=%u gold=%u emit=%u: ", name, (unsigned)nn, (unsigned)gn, (unsigned)w);
    if (w != gn) { printf("DIF-LEN\n"); }
    if (gn >= 9) fo = (size_t)GOLD[7] | ((size_t)GOLD[8] << 8);
    for (i = 0; i < (w < gn ? w : gn); i++) {
        uint8_t e = EMIT[i], g = GOLD[i];
        if (e != g) {
            if (!found) { first = i; found = 1; }
            dif++;
            if (i < 9) rh++;
            else if (fo && i < fo) rb++;
            else if (fo && i < fo + 10) rf++;
            else re++;
        }
    }
    if (w == gn && !found) { printf("IDENT\n"); return; }
    printf("DIF bytes=%d first=%u regions hdr=%u body=%u foot=%u end=%u\n",
        dif + (int)(w > gn ? w - gn : gn - w), found ? (unsigned)first : 9999,
        (unsigned)rh, (unsigned)rb, (unsigned)rf, (unsigned)re);
    if (found) {
        size_t s = first > 4 ? first - 4 : 0;
        printf("  gold[%u..]: ", (unsigned)s); hexprint(GOLD + s, (gn - s) > 24 ? 24 : gn - s); printf("\n");
        if (s < w) { printf("  emit[%u..]: ", (unsigned)s); hexprint(EMIT + s, (w - s) > 24 ? 24 : w - s); printf("\n"); }
    } else if (w && gn) {
        printf("  gold: "); hexprint(GOLD, gn > 32 ? 32 : gn); printf("\n");
        printf("  emit: "); hexprint(EMIT, w > 32 ? 32 : w); printf("\n");
    }
}

int main(void) {
    printf("selftest_pack1=%u\n", lzmesh_pack1_selftest_pack1());
    build_inputs();
    one("T5-h6", IN_h6, sizeof IN_h6, G_h6);
    one("d06", IN_d06, sizeof IN_d06, G_d06);
    one("e5?", IN_e5, sizeof IN_e5, G_e5);
    one("f1", IN_f1, sizeof IN_f1, G_f1);
    one("f2", IN_f2, sizeof IN_f2, G_f2);
    one("f3", IN_f3, sizeof IN_f3, G_f3);
    one("f4", IN_f4, sizeof IN_f4, G_f4);
    return 0;
}
