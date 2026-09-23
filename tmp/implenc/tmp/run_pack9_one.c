/* pack8 one-shot: emit input hex via lzmesh_encode (0xE01), compare vs golden hex.
 * Usage: run_pack8_one <name> <in_hex> <gold_hex>
 * No oracle contact; Q15 filed bytes only. */
#include <stdio.h>
#include <string.h>
#include "lzmesh.h"

unsigned lzmesh_pack1_selftest_pack1(void);
size_t lzmesh_encode(uint8_t *dst, size_t dst_capacity,
                     const uint8_t *src, size_t src_size,
                     void *scratch, int level);

static int hexch(char c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    if (c >= 'A' && c <= 'F') return c - 'A' + 10;
    return -1;
}
static size_t unhex(const char *h, uint8_t *out, size_t cap) {
    size_t n = strlen(h) / 2, i;
    if (strlen(h) % 2) return 0;
    if (n > cap || n == 0) return 0;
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

static uint8_t IN[4096], GOLD[4096], EMIT[8192];

int main(int argc, char **argv) {
    size_t nn, gn, w, fo = 0, i, first = 0;
    int dif = 0, found = 0;
    size_t rh = 0, rb = 0, rf = 0, re = 0;
    if (argc != 4) { printf("usage: %s name in_hex gold_hex\n", argv[0]); return 2; }
    nn = unhex(argv[2], IN, sizeof IN);
    gn = unhex(argv[3], GOLD, sizeof GOLD);
    if (!nn || !gn) { printf("%s: BADHEX nn=%u gn=%u\n", argv[1], (unsigned)nn, (unsigned)gn); return 2; }
    printf("selftest_pack1=%u\n", lzmesh_pack1_selftest_pack1());
    w = lzmesh_encode(EMIT, sizeof EMIT, IN, nn, NULL, 0xE01);
    printf("== %s in=%u gold=%u emit=%u tag_g=%02x tag_e=%02x: ", argv[1],
        (unsigned)nn, (unsigned)gn, (unsigned)w, GOLD[0], w ? EMIT[0] : 0xee);
    if (w != gn) printf("DIF-LEN ");
    if (gn >= 9 && GOLD[0] == 0x01) fo = (size_t)GOLD[7] | ((size_t)GOLD[8] << 8);
    for (i = 0; i < (w < gn ? w : gn); i++) {
        if (EMIT[i] != GOLD[i]) {
            if (!found) { first = i; found = 1; }
            dif++;
            if (i < 9) rh++;
            else if (fo && i < fo) rb++;
            else if (fo && i < fo + 10) rf++;
            else re++;
        }
    }
    if (w == gn && !found) { printf("IDENT\n"); return 0; }
    printf("DIF bytes=%d first=%u regions hdr=%u body=%u foot=%u end=%u\n",
        dif + (int)(w > gn ? w - gn : gn - w), found ? (unsigned)first : 9999,
        (unsigned)rh, (unsigned)rb, (unsigned)rf, (unsigned)re);
    if (found) {
        size_t s = first > 4 ? first - 4 : 0;
        printf("  gold[%u..]: ", (unsigned)s); hexprint(GOLD + s, (gn - s) > 32 ? 32 : gn - s); printf("\n");
        if (s < w) { printf("  emit[%u..]: ", (unsigned)s); hexprint(EMIT + s, (w - s) > 32 ? 32 : w - s); printf("\n"); }
    } else {
        printf("  gold: "); hexprint(GOLD, gn > 32 ? 32 : gn); printf("\n");
        printf("  emit: "); hexprint(EMIT, w > 32 ? 32 : w); printf("\n");
    }
    /* full emit hex for diagnosis (truncated at 600B) */
    printf("  emit_full[%u]: ", (unsigned)w);
    hexprint(EMIT, w > 600 ? 600 : w);
    if (w > 600) printf("...");
    printf("\n");
    return 0;
}
