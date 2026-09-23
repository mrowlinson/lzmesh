/* pack7 battery: validity-not-identity on emission (filed recipes only).
 * a) selftest_pack1==0  b) IDENT-emit footer counts vs filed table (Q10)
 * c) S3.3 lane round-trip on f3 region (pack6f recipe + index_pack)
 * d) dist formula on 7 filed (d,sb,low,suf) pairs (pack6f/Q10 instances)
 * e) h6 totals recompute (pack6f FLUSH2 numbers, independent C path) */
#include <stdio.h>
#include <string.h>
#include "lzmesh.h"
unsigned lzmesh_pack1_selftest_pack1(void);
size_t lzmesh_encode(uint8_t *d, size_t c, const uint8_t *s, size_t n, void *t, int l);
unsigned lzmesh_pack1_index_bits(unsigned need);
unsigned lzmesh_pack1_index_size(unsigned ib);
unsigned lzmesh_pack1_index_pack(const unsigned lane[8], uint8_t *out,
    unsigned outcap);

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
static uint16_t u16(const uint8_t *p) { return (uint16_t)(p[0] | (p[1] << 8)); }

static const char *G_d06 = "01160000000c000c0041070c49000100010001000000ff";
static const char *G_f1 = "01000200001200120041427fffdd0100000108020100050002000100ff";
static const char *G_f2 = "01000200001500150041424344ff00ffdb0100000308020100060004000100ff";
static const char *G_f3 = "010002000021002600000102030405060708090a0b0c0d0e0fff0cffcf0100000f020100000808020100060010000100ff";
static const char *G_f4 = "01000200000e000e0041420747f640000200020002000000ff";
/* h6 body 63B (Q11 L164): pre-data + lane region */
static const char *B_h6 = "010102020303040405050606070708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff2fffaa0100001207010000";

static uint8_t IN_d06[22], IN_h6[510], IN_f1[512], IN_f2[512], IN_f3[512],
    IN_f4[512], EMIT[4096], GOLD[64];
static int fails = 0;
#define CK(c, msg) do { if (!(c)) { printf("FAIL %s\n", msg); fails++; } \
    else printf("ok %s\n", msg); } while (0)

/* footer order modes,tc,lc,litc,dc per Q10 d06 filed split (L46-49) */
static void counts(const char *nm, const uint8_t *in, size_t nn,
        unsigned modes, unsigned tc, unsigned lc, unsigned litc, unsigned dc) {
    size_t w = lzmesh_encode(EMIT, sizeof EMIT, in, nn, NULL, 0xE01);
    size_t fo;
    char m[96];
    if (w < 20) { snprintf(m, sizeof m, "%s emit-len", nm); CK(0, m); return; }
    fo = u16(EMIT + 7);
    snprintf(m, sizeof m, "%s counts", nm);
    CK(fo + 10 < w && u16(EMIT + fo) == modes && u16(EMIT + fo + 2) == tc &&
       u16(EMIT + fo + 4) == lc && u16(EMIT + fo + 6) == litc &&
       u16(EMIT + fo + 8) == dc, m);
}

int main(void) {
    size_t i, w;
    uint8_t lit51[51] = {1,1,2,2,3,3,4,4,5,5,6,6,7,7,
        8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,
        29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44};
    /* dist pairs (d,sb,low,suf): h6 pack6f; f1/f2/f3/e5/g1 Q10 filed */
    static const unsigned DP[][4] = {
        {2,0,1,0}, {4,0,3,0}, {7,0,6,0}, {16,1,7,0},
        {44,2,3,2}, {51,2,2,3}, {256,5,7,0}
    };
    memset(IN_d06, 0x41, sizeof IN_d06);
    memcpy(IN_h6, lit51, 51);
    for (i = 51; i < 510; i++) IN_h6[i] = IN_h6[i-51];
    for (i = 0; i < 512; i++) IN_f1[i] = (uint8_t)(0x41 + (i & 1));
    for (i = 0; i < 512; i++) IN_f2[i] = (uint8_t)(0x41 + (i & 3));
    for (i = 0; i < 512; i++) IN_f3[i] = (uint8_t)(i & 15);
    for (i = 0; i < 256; i++) IN_f4[i] = 0x41;
    for (i = 256; i < 512; i++) IN_f4[i] = 0x42;

    CK(lzmesh_pack1_selftest_pack1() == 0, "selftest_pack1=0");
    /* b) PACK1-COUNT-REPLAY at P4: emit footer vs filed counts */
    counts("d06", IN_d06, 22, 0x0049, 1, 1, 1, 0);
    counts("f1", IN_f1, 512, 0x0208, 1, 5, 2, 1);
    counts("f2", IN_f2, 512, 0x0208, 1, 6, 4, 1);
    counts("f3", IN_f3, 512, 0x0208, 1, 6, 16, 1);
    counts("f4", IN_f4, 512, 0x0040, 2, 2, 2, 0);
    /* c) S3.3 round-trip on f3 emit region (pack6f recipe: ib,fields) */
    w = lzmesh_encode(EMIT, sizeof EMIT, IN_f3, 512, NULL, 0xE01);
    {
        size_t bo = u16(EMIT + 5), fo = u16(EMIT + 7);
        const uint8_t *rg = EMIT + bo;
        size_t rn = fo - bo;
        unsigned ib = rg[rn-1] >> 3, isz, f, b, bit = 0;
        unsigned L[8] = {0,0,0,0,0,0,0,0};
        uint8_t rep[8];
        unsigned rs;
        isz = lzmesh_pack1_index_size(ib);
        for (f = 0; f < 7; f++) { unsigned v = 0;
            for (b = 0; b < ib; b++) {
                unsigned p = bit++;
                if (rg[rn-isz+(p>>3)] & (1u << (p&7))) v |= 1u << b;
            } L[f] = v; }
        /* L7 = remainder */
        { unsigned tot = 0; for (f = 0; f < 7; f++) tot += L[f];
          L[7] = (unsigned)(rn - isz) - tot; }
        rs = lzmesh_pack1_index_pack(L, rep, sizeof rep);
        CK(rn == 5 && ib == 1 && isz == 4 && L[0] == 1 && rs == 4 &&
           memcmp(rep, rg + rn - isz, 4) == 0, "f3 S3.3 region round-trip");
    }
    /* empty-region vectors: bo==fo (d06/f1/f2/f4) */
    {
        const char *G[] = {G_d06, G_f1, G_f2, G_f4};
        int all = 1;
        for (i = 0; i < 4; i++) {
            size_t n = unhex(G[i], GOLD, sizeof GOLD);
            (void)n;
            if (u16(GOLD + 5) != u16(GOLD + 7)) all = 0;
        }
        CK(all, "d06/f1/f2/f4 bo==fo empty-region");
    }
    /* d) dist formula d=(8<<sb)+low+8*suf-7 on 7 filed pairs */
    {
        int all = 1;
        for (i = 0; i < 7; i++) {
            unsigned d = DP[i][0], sb = DP[i][1], lo = DP[i][2], su = DP[i][3];
            if ((8u << sb) + lo + 8u * su - 7u != d) all = 0;
        }
        CK(all, "dist-formula 7/7 filed pairs");
    }
    /* e) h6 63B body totals recompute (pack6f FLUSH2 recipe, C path) */
    {
        size_t n = unhex(B_h6, GOLD, sizeof GOLD);
        unsigned lrun, mc, ml, d;
        int okshape;
        /* lits[51] freq shape: 1-7 x2, 8-44 x1 */
        unsigned fr[45] = {0};
        for (i = 0; i < 51; i++) if (GOLD[i] < 45) fr[GOLD[i]]++;
        okshape = (n == 63);
        for (i = 1; i <= 7 && okshape; i++) okshape = (fr[i] == 2);
        for (i = 8; i <= 44 && okshape; i++) okshape = (fr[i] == 1);
        CK(okshape, "h6 63B lit-freq shape");
        /* tok=GOLD[51]=0xff, len bytes [52..57], dist=[58] */
        lrun = (GOLD[52] & 0x7F) + 3; /* lit-extra 0x2f -> 47+3=50 */
        mc = 31 + (GOLD[54] | ((unsigned)GOLD[55] << 8) |
             ((unsigned)GOLD[56] << 16)); /* 0xff->u32le 0x1aa */
        ml = mc + 2;
        d = (8u << 2) + (GOLD[58] & 7) + 8u * (GOLD[59] & 3) - 7u;
        CK(GOLD[51] == 0xff && GOLD[53] == 0xff && lrun == 50 && mc == 457 &&
           ml == 459, "h6 len-chain mc457/ml459");
        CK(1 + lrun + ml == 510, "h6 totals 510=ds");
        CK(d == 51, "h6 dist d51");
        /* lane region [59,63): lane0 07 + idx 01000008 -> pads */
        CK(GOLD[59] == 0x07 && GOLD[60] == 0x01 && GOLD[61] == 0x00 &&
           GOLD[62] == 0x00, "h6 region bytes (idx head; ib in tail)");
    }
    printf(fails ? "BATTERY FAILS=%d\n" : "BATTERY ALL-OK\n", fails);
    return fails != 0;
}
