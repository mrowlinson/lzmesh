/* R4 emission+solver fuzz (throwaway, NOT a lane change).
 * Seeds: in-wall Q15-derived bytes (e5 rebuild per u33dbg recipe,
 * h1 INH per solver probe, d06/f1-f4/h6 per battery/sweep).
 * Usage: fuzzenc_r4 <seed> <iters> <mode>  (mode: emit|solve|mixed)
 * Checks framing sanity; anomalies printed + counted, exit 0
 * unless a sanitizer aborts (the signal we want).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

size_t lzmesh_encode(uint8_t *d, size_t c, const uint8_t *s, size_t n,
    void *t, int l);
unsigned lzmesh_pack1_selftest_pack1(void);
unsigned lzmesh_pack1_lengths(const uint32_t *freq, unsigned nsym,
    unsigned maxlen, uint8_t *lens);
unsigned lzmesh_pack1_bitmap(const uint8_t *lens, uint32_t *bm);
unsigned lzmesh_pack1_gather(const uint8_t *lens, uint32_t bm, uint8_t *vals);
int lzmesh_u4_build(const uint32_t *freq, unsigned nsym, unsigned maxlen,
    unsigned char *lens, unsigned *idx, uint32_t *items, unsigned char *sel);
size_t lzmesh_u4_build_items_u32(unsigned nsym, unsigned maxlen);
size_t lzmesh_u4_build_sel_bytes(unsigned nsym, unsigned maxlen);

static uint64_t rng;
static uint64_t next(void) {
    rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17;
    return rng;
}

static uint8_t SEED[7][1024];
static size_t SEEDN[7];
static const char *SEEDF[7] = { "seed_e5.hex", "seed_h1.hex", "seed_d06.hex",
    "seed_f1.hex", "seed_f2.hex", "seed_f3.hex", "seed_f4.hex" };
/* note: 7 files listed but array holds 6 file seeds + e5 rebuilt = index 0 */

static int hx(char c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    if (c >= 'A' && c <= 'F') return c - 'A' + 10;
    return -1;
}
static size_t loadhex(const char *fn, uint8_t *out, size_t cap) {
    FILE *f = fopen(fn, "rb");
    size_t n = 0;
    int a, b, ca, cb;
    if (!f) return 0;
    for (;;) {
        ca = fgetc(f); cb = fgetc(f);
        if (ca == EOF || cb == EOF) break;
        a = hx((char)ca); b = hx((char)cb);
        if (a < 0 || b < 0 || n >= cap) break;
        out[n++] = (uint8_t)((a << 4) | b);
    }
    fclose(f);
    return n;
}

static uint8_t IN[2048], EMIT[16384];
static const int LEVELS[8] = { 0xE01, 0xE01, 0xE01, 0xE00, 0xE05, 0xE09,
    0x001 /*bare-invalid*/, 0xE02 /*bogus*/ };

int main(int argc, char **argv) {
    unsigned long iters, i;
    int mode; /* 0 emit, 1 solve, 2 mixed */
    unsigned long anom = 0, acc = 0, refused = 0, raw = 0, comp = 0;
    unsigned long solve_ok = 0, solve_n = 0;
    size_t j;
    if (argc != 4) { printf("usage: %s seed iters emit|solve|mixed\n", argv[0]); return 2; }
    rng = (uint64_t)strtoull(argv[1], 0, 0) | 1u;
    iters = strtoul(argv[2], 0, 0);
    mode = !strcmp(argv[3], "emit") ? 0 : !strcmp(argv[3], "solve") ? 1 : 2;
    /* e5 rebuild (u33dbg recipe, in-wall): 10x7 + 10x44 */
    for (i = 0; i < 10; i++)
        memcpy(SEED[0] + i*7, (uint8_t[]){1,2,3,4,5,6,7}, 7);
    for (i = 0; i < 10; i++)
        for (j = 0; j < 44; j++) SEED[0][70 + i*44 + j] = (uint8_t)(j+1);
    SEEDN[0] = 510;
    for (i = 1; i < 7; i++) {
        SEEDN[i] = loadhex(SEEDF[i], SEED[i], sizeof SEED[i]);
        if (!SEEDN[i]) { printf("SEED-LOAD-FAIL %s\n", SEEDF[i]); return 2; }
    }
    printf("selftest=%u seeds=%u,%u,%u,%u,%u,%u,%u\n",
        lzmesh_pack1_selftest_pack1(), (unsigned)SEEDN[0], (unsigned)SEEDN[1],
        (unsigned)SEEDN[2], (unsigned)SEEDN[3], (unsigned)SEEDN[4],
        (unsigned)SEEDN[5], (unsigned)SEEDN[6]);
    for (i = 0; i < iters; i++) {
        int leg = mode == 2 ? (int)(next() & 1) : mode;
        if (leg == 0) { /* ---- emission ---- */
            unsigned s = (unsigned)(next() % 7);
            size_t n = SEEDN[s], nn = n, w, cap;
            int level = LEVELS[next() % 8];
            unsigned mut = (unsigned)(next() % 6);
            if (n > sizeof IN) n = sizeof IN;
            memcpy(IN, SEED[s], n);
            if (mut == 0) { /* byte pokes */
                unsigned k, nk = 1 + (unsigned)(next() % 8);
                for (k = 0; k < nk; k++)
                    IN[next() % n] = (uint8_t)next();
            } else if (mut == 1) { /* truncate (incl. 0/1) */
                nn = (size_t)(next() % (n + 1));
            } else if (mut == 2) { /* extend with pattern */
                size_t x = (size_t)(next() % 512);
                unsigned k;
                if (n + x > sizeof IN) x = sizeof IN - n;
                for (k = 0; k < x; k++)
                    IN[n + k] = (uint8_t)(0x41 + ((n + k) & 3));
                nn = n + x;
            } else if (mut == 3) { /* periodic rewrite p1 4..8 + p2 */
                unsigned p1 = 4 + (unsigned)(next() % 5);
                unsigned p2 = 9 + (unsigned)(next() % 60);
                size_t cut = (size_t)(next() % (n + 1));
                unsigned k;
                for (k = 0; k < cut && k < sizeof IN; k++)
                    IN[k] = (uint8_t)(1 + (k % p1));
                for (; k < n && k < sizeof IN; k++)
                    IN[k] = (uint8_t)(1 + ((k - cut) % p2));
            } else if (mut == 4) { /* memset runs / skewed alpha */
                unsigned k, alpha = 1 + (unsigned)(next() % 44);
                for (k = 0; k < n; k++)
                    IN[k] = (uint8_t)(1 + (next() % alpha));
            } /* mut 5: clean seed */
            /* dst capacity dice: full / tight / tiny / zero */
            { unsigned d = (unsigned)(next() % 10);
              if (d < 6) cap = sizeof EMIT;
              else if (d < 8) cap = (size_t)(next() % 128);
              else if (d == 8) cap = (size_t)(next() % 8);
              else cap = 0; }
            memset(EMIT, 0xA5, sizeof EMIT);
            w = lzmesh_encode(EMIT, cap, IN, nn, NULL, level);
            if (w > cap) { printf("ANOM iter=%lu w>cap w=%u cap=%u\n",
                i, (unsigned)w, (unsigned)cap); anom++; }
            else if (w == 0) refused++;
            else {
                acc++;
                if (EMIT[0] == 0x00) {
                    raw++;
                    /* RAW: tag + u32le ds + payload + END */
                    if (w < 6 || EMIT[w-1] != 0xff) {
                        printf("ANOM iter=%lu raw-framing w=%u\n",
                            i, (unsigned)w); anom++;
                    } else {
                        uint32_t ds = (uint32_t)EMIT[1] |
                            ((uint32_t)EMIT[2] << 8) |
                            ((uint32_t)EMIT[3] << 16) |
                            ((uint32_t)EMIT[4] << 24);
                        if ((size_t)ds + 6 != w) {
                            printf("ANOM iter=%lu raw-ds ds=%u w=%u\n",
                                i, ds, (unsigned)w); anom++;
                        }
                    }
                } else if (EMIT[0] == 0x01) comp++;
                else if (EMIT[0] == 0xff && w == 1 && nn == 0) { /* END-only: legal (S1.7/S2.7) */ }
                else { printf("ANOM iter=%lu bad-tag %02x w=%u nn=%u\n",
                    i, EMIT[0], (unsigned)w, (unsigned)nn); anom++; }
            }
        } else { /* ---- solver ---- */
            uint32_t freq[256];
            uint8_t lens[256], vals[256];
            unsigned char ul[256];
            unsigned idx[256];
            uint32_t bm = 0;
            unsigned nsym = 2 + (unsigned)(next() % 255);
            unsigned maxlen = 1 + (unsigned)(next() % 11);
            unsigned style = (unsigned)(next() % 4);
            int pr, ur;
            unsigned u;
            /* valgrind-quiet static bufs sized for worst case */
            static uint32_t items[64*1024];
            static unsigned char sel[16*1024];
            size_t need_i, need_s;
            for (u = 0; u < 256; u++) freq[u] = 0;
            if (style == 0) { for (u = 0; u < nsym; u++)
                freq[u] = 1 + (unsigned)(next() % 600); }
            else if (style == 1) { for (u = 0; u < nsym; u++)
                freq[u] = (next() & 3) ? 0 : 1 + (unsigned)(next() % 50); }
            else if (style == 2) { freq[0] = 1000000u;
                for (u = 1; u < nsym; u++) freq[u] = 1; }
            else { for (u = 0; u < nsym; u++)
                freq[u] = (unsigned)(next() % 3); }
            need_i = lzmesh_u4_build_items_u32(nsym, maxlen);
            need_s = lzmesh_u4_build_sel_bytes(nsym, maxlen);
            solve_n++;
            pr = (int)lzmesh_pack1_lengths(freq, nsym, maxlen, lens);
            if (pr) {
                unsigned k;
                solve_ok++;
                (void)lzmesh_pack1_bitmap(lens, &bm);
                (void)lzmesh_pack1_gather(lens, bm, vals);
                for (k = 0; k < nsym; k++)
                    if (lens[k] > maxlen) {
                        printf("ANOM iter=%lu pack1 len>max k=%u\n", i, k);
                        anom++;
                        break;
                    }
            }
            if (need_i * 4 <= sizeof items && need_s <= sizeof sel) {
                ur = lzmesh_u4_build(freq, nsym, maxlen, ul, idx,
                    items, sel);
                if (ur) {
                    unsigned k;
                    for (k = 0; k < nsym; k++)
                        if (ul[k] > maxlen) {
                            printf("ANOM iter=%lu u4 len>max k=%u\n", i, k);
                            anom++;
                            break;
                        }
                }
            } else {
                printf("ANOM iter=%lu u4-size-huge nsym=%u maxlen=%u i=%u s=%u\n",
                    i, nsym, maxlen, (unsigned)need_i, (unsigned)need_s);
                anom++;
            }
        }
    }
    /* ---- API-gate probes (contract: all safe, never crash) ---- */
    { size_t g = 0;
      static uint8_t dst[32];
      if (lzmesh_encode(NULL, sizeof dst, IN, 10, NULL, 0xE01) != 0)
        { printf("ANOM gate dst-NULL\n"); anom++; }
      g += lzmesh_encode(dst, sizeof dst, NULL, 0, NULL, 0xE01); /* END-only */
      if (lzmesh_encode(dst, sizeof dst, NULL, 9, NULL, 0xE01) != 0)
        { printf("ANOM gate src-NULL-n9\n"); anom++; }
      if (lzmesh_encode(dst, 0, IN, 0, NULL, 0xE01) != 0)
        { printf("ANOM gate cap0-empty\n"); anom++; }
      if (g != 1 || dst[0] != 0xff)
        { printf("ANOM gate src-NULL-empty g=%u\n", (unsigned)g); anom++; }
    }
    printf("FUZZDONE iters=%lu acc=%lu refused=%lu raw=%lu comp=%lu solve=%lu/%lu anom=%lu\n",
        iters, acc, refused, raw, comp, solve_ok, solve_n, anom);
    return 0;
}
