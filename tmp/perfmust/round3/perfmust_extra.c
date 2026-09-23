/* perfmust_extra.c R3 — targeted new-shape cells (u12/u15/u17/u18, new since R2).
 * Same clock/inners/reps/runners as perfmust.c; different corpus:
 *  - L0 zeros sweep n={32768,62880,62881,62882,65536,100000,262144} (u16/u17 M12)
 *  - periodic tile(bytes(range(p))) p={9,16,27,31,32} n=100 L1/L5/L9 (u18 M21)
 *  - AABA n=100/400 L5 (u15 SHAPE-P-LONG), altAB n=35 L5 + P7 n=100 L5 (u12)
 * Levels: Apple 0xE00/0xE01/0xE05/0xE09, port full-form (M14+).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <mach/mach_time.h>
#include <compression.h>

extern size_t lzmesh_encode(void *, size_t, const void *, size_t, void *, int);
extern size_t lzmesh_decode(void *, size_t, const void *, size_t, void *);
extern size_t lzmesh_encode_scratch_size(int);
extern size_t lzmesh_decode_scratch_size(void);

#define WARMUP 3
#define REPS 11
#define MAXN (262144)
#define ENCCAP (MAXN + (MAXN >> 4) + 4096)
#define ALG_DFLT COMPRESSION_LZMESH /* 0xE05 */

static unsigned char g_src[MAXN];
static unsigned char g_enc[ENCCAP];
static unsigned char g_dec[MAXN];
static unsigned char g_blobA[ENCCAP];
static unsigned char g_blobP[ENCCAP];
static unsigned char g_aescr[4][8728460 + 64];
static unsigned char g_adscr[65536 + 64];
static unsigned char g_pescr[4][8728460 + 64];
static unsigned char g_pdscr[65536 + 64];

static mach_timebase_info_data_t g_tb;
static uint64_t now_ns(void) {
    return mach_absolute_time() * g_tb.numer / g_tb.denom;
}

static uint64_t fnv1a(const unsigned char *d, size_t n) {
    uint64_t h = 0xcbf29ce484222325ULL;
    size_t i;
    for (i = 0; i < n; i++) { h ^= d[i]; h *= 0x100000001b3ULL; }
    return h;
}

static int cmp_u64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
    return (x > y) - (x < y);
}
static uint64_t median_of(uint64_t *v, int n) {
    qsort(v, (size_t)n, sizeof *v, cmp_u64);
    return v[n / 2];
}

static int inner_apple(size_t n) {
    return (n <= 1024) ? 4 : (n <= 16384) ? 2 : 1;
}
static int inner_port(size_t n) {
    return (n <= 1024) ? 200 : (n <= 16384) ? 20 : (n <= 65536) ? 5 : 1;
}

static int g_alg[4] = { 0xE00, 0xE01, 0xE05, 0xE09 };
static int g_lv[4] = { 0, 1, 5, 9 };
static int g_plv[4] = { 0xE00, 0xE01, 0xE05, 0xE09 };

typedef struct {
    uint64_t enc_med, enc_min, dec_med, dec_min;
    size_t enc_bytes;
    int nondet;
    char status[32];
} Side;

static Side run_apple(const unsigned char *src, size_t n, int li) {
    Side s;
    uint64_t t[REPS];
    size_t cnts[REPS];
    int r, k, inner;
    int alg = g_alg[li];
    void *es = g_aescr[li], *ds = g_adscr;
    size_t cap = n + (n >> 4) + 4096;
    if (cap > ENCCAP) cap = ENCCAP;
    inner = inner_apple(n);
    for (r = 0; r < WARMUP; r++)
        for (k = 0; k < inner; k++)
            compression_encode_buffer(g_enc, cap, src, n, es, alg);
    for (r = 0; r < REPS; r++) {
        uint64_t t0 = now_ns();
        size_t c = 0;
        for (k = 0; k < inner; k++)
            c = compression_encode_buffer(g_enc, cap, src, n, es, alg);
        t[r] = (now_ns() - t0) / (uint64_t)inner;
        cnts[r] = c;
    }
    s.enc_med = median_of(t, REPS);
    s.enc_min = t[0];
    s.nondet = 0;
    for (r = 1; r < REPS; r++) if (cnts[r] != cnts[0]) s.nondet = 1;
    s.enc_bytes = compression_encode_buffer(g_blobA, ENCCAP, src, n, es, alg);
    strcpy(s.status, "OK");
    if (n > 0 && s.enc_bytes == 0) strcpy(s.status, "ENC_FAIL");
    for (r = 0; r < WARMUP; r++)
        for (k = 0; k < inner; k++)
            compression_decode_buffer(g_dec, n, g_blobA, s.enc_bytes, ds, ALG_DFLT);
    for (r = 0; r < REPS; r++) {
        uint64_t t0 = now_ns();
        size_t c = 0;
        for (k = 0; k < inner; k++)
            c = compression_decode_buffer(g_dec, n, g_blobA, s.enc_bytes, ds, ALG_DFLT);
        t[r] = (now_ns() - t0) / (uint64_t)inner;
        cnts[r] = c;
    }
    s.dec_med = median_of(t, REPS);
    s.dec_min = t[0];
    for (r = 1; r < REPS; r++) if (cnts[r] != cnts[0]) s.nondet = 1;
    if (strcmp(s.status, "OK") == 0) {
        int shortd = 0;
        for (r = 0; r < REPS; r++) if (cnts[r] != n) shortd = 1;
        if (shortd) strcpy(s.status, "DEC_SHORT");
        else {
            compression_decode_buffer(g_dec, n, g_blobA, s.enc_bytes, ds, ALG_DFLT);
            if (n > 0 && memcmp(g_dec, src, n) != 0) strcpy(s.status, "ROUNDTRIP_BAD");
        }
    }
    return s;
}

static Side run_port(const unsigned char *src, size_t n, int li) {
    Side s;
    uint64_t t[REPS];
    size_t cnts[REPS];
    int r, k, inner;
    int lv = g_plv[li];
    void *es = g_pescr[li], *ds = g_pdscr;
    size_t cap = n + (n >> 4) + 4096;
    if (cap > ENCCAP) cap = ENCCAP;
    inner = inner_port(n);
    for (r = 0; r < WARMUP; r++)
        for (k = 0; k < inner; k++)
            lzmesh_encode(g_enc, cap, src, n, es, lv);
    for (r = 0; r < REPS; r++) {
        uint64_t t0 = now_ns();
        size_t c = 0;
        for (k = 0; k < inner; k++)
            c = lzmesh_encode(g_enc, cap, src, n, es, lv);
        t[r] = (now_ns() - t0) / (uint64_t)inner;
        cnts[r] = c;
    }
    s.enc_med = median_of(t, REPS);
    s.enc_min = t[0];
    s.nondet = 0;
    for (r = 1; r < REPS; r++) if (cnts[r] != cnts[0]) s.nondet = 1;
    s.enc_bytes = lzmesh_encode(g_blobP, ENCCAP, src, n, es, lv);
    strcpy(s.status, "OK");
    if (n > 0 && s.enc_bytes == 0) strcpy(s.status, "ENC_FAIL");
    for (r = 0; r < WARMUP; r++)
        for (k = 0; k < inner; k++)
            lzmesh_decode(g_dec, n, g_blobP, s.enc_bytes, ds);
    for (r = 0; r < REPS; r++) {
        uint64_t t0 = now_ns();
        size_t c = 0;
        for (k = 0; k < inner; k++)
            c = lzmesh_decode(g_dec, n, g_blobP, s.enc_bytes, ds);
        t[r] = (now_ns() - t0) / (uint64_t)inner;
        cnts[r] = c;
    }
    s.dec_med = median_of(t, REPS);
    s.dec_min = t[0];
    for (r = 1; r < REPS; r++) if (cnts[r] != cnts[0]) s.nondet = 1;
    if (strcmp(s.status, "OK") == 0) {
        int shortd = 0;
        for (r = 0; r < REPS; r++) if (cnts[r] != n) shortd = 1;
        if (shortd) strcpy(s.status, "DEC_SHORT");
        else {
            lzmesh_decode(g_dec, n, g_blobP, s.enc_bytes, ds);
            if (n > 0 && memcmp(g_dec, src, n) != 0) strcpy(s.status, "ROUNDTRIP_BAD");
        }
    }
    return s;
}

enum { K_ZEROS, K_PERIODIC, K_AABA, K_ALT, K_P7 };

typedef struct { const char *name; int kind; int p; size_t n; int li; } Cell;

static void gen_cell(unsigned char *d, const Cell *c) {
    size_t i;
    switch (c->kind) {
    case K_ZEROS: memset(d, 0, c->n); break;
    case K_PERIODIC: for (i = 0; i < c->n; i++) d[i] = (unsigned char)(i % (size_t)c->p); break;
    case K_AABA:
        for (i = 0; i < c->n; i++) d[i] = (unsigned char)("AABA"[i % 4]);
        break;
    case K_ALT:
        for (i = 0; i < c->n; i++) d[i] = (i % 2 == 0) ? 0x7f : 0x00;
        break;
    default: /* P7: 7 distinct bytes tiled */
        for (i = 0; i < c->n; i++) d[i] = (unsigned char)(0x41 + (i % 7));
        break;
    }
}

static double mbps(size_t n, uint64_t ns) {
    return (ns && n) ? ((double)n / ((double)ns / 1e9)) / 1e6 : 0.0;
}

int main(void) {
    FILE *f;
    size_t ci, ncell;
    static const size_t kL0n[] = { 32768, 40000, 50000, 60000, 61000, 62000, 62500,
                                  62800, 62879, 62880, 62881, 62882, 63500, 64500,
                                  65535, 65536, 100000, 262144 };
    static const int kP[] = { 9, 16, 27, 31, 32 };
    static const int kLI[] = { 1, 2, 3 }; /* L1/L5/L9 */
    static char names[64][32];
    Cell cells[64];
    mach_timebase_info(&g_tb);
    ncell = 0;
    for (ci = 0; ci < sizeof kL0n / sizeof kL0n[0]; ci++) {
        snprintf(names[ncell], 32, "L0zeros-n%zu", kL0n[ci]);
        cells[ncell] = (Cell){ names[ncell], K_ZEROS, 0, kL0n[ci], 0 };
        ncell++;
    }
    for (ci = 0; ci < sizeof kP / sizeof kP[0]; ci++) {
        size_t k;
        for (k = 0; k < 3; k++) {
            snprintf(names[ncell], 32, "P%d-n100", kP[ci]);
            cells[ncell] = (Cell){ names[ncell], K_PERIODIC, kP[ci], 100, kLI[k] };
            ncell++;
        }
    }
    cells[ncell] = (Cell){ "AABA-n100", K_AABA, 0, 100, 2 }; ncell++;
    cells[ncell] = (Cell){ "AABA-n400", K_AABA, 0, 400, 2 }; ncell++;
    cells[ncell] = (Cell){ "altAB-n35", K_ALT, 0, 35, 2 }; ncell++;
    cells[ncell] = (Cell){ "P7-n100", K_P7, 0, 100, 2 }; ncell++;
    f = fopen("perfmust_extra.tsv", "w");
    if (!f) { perror("fopen"); return 1; }
    fprintf(f, "name\tlevel\ta_encB\tp_encB\ta_hash\tp_hash\ta_enc_med\tp_enc_med\t"
               "a_dec_med\tp_dec_med\ta_st\tp_st\tparity\txAP\txPA\ta_nd\tp_nd\n");
    for (ci = 0; ci < ncell; ci++) {
        const Cell *c = &cells[ci];
        size_t n = c->n;
        int li = c->li;
        Side a, p;
        uint64_t ha, hp;
        int parity, xAP, xPA;
        size_t xa, xp;
        gen_cell(g_src, c);
        a = run_apple(g_src, n, li);
        p = run_port(g_src, n, li);
        ha = fnv1a(g_blobA, a.enc_bytes);
        hp = fnv1a(g_blobP, p.enc_bytes);
        parity = (strcmp(a.status, "OK") == 0 &&
                  a.enc_bytes == p.enc_bytes && ha == hp &&
                  memcmp(g_blobA, g_blobP, a.enc_bytes) == 0);
        xa = compression_decode_buffer(g_dec, n, g_blobP, p.enc_bytes, g_adscr, ALG_DFLT);
        xAP = (xa == n && (n == 0 || memcmp(g_dec, g_src, n) == 0));
        xp = lzmesh_decode(g_dec, n, g_blobA, a.enc_bytes, g_pdscr);
        xPA = (xp == n && (n == 0 || memcmp(g_dec, g_src, n) == 0));
        fprintf(f, "%s\t%d\t%zu\t%zu\t%llx\t%llx\t%llu\t%llu\t%llu\t%llu\t"
                   "%s\t%s\t%d\t%d\t%d\t%d\t%d\n",
                c->name, g_lv[li], a.enc_bytes, p.enc_bytes,
                (unsigned long long)ha, (unsigned long long)hp,
                (unsigned long long)a.enc_med, (unsigned long long)p.enc_med,
                (unsigned long long)a.dec_med, (unsigned long long)p.dec_med,
                a.status, p.status, parity, xAP, xPA, a.nondet, p.nondet);
        printf("%-14s L%d aB=%6zu pB=%6zu par=%d xAP=%d xPA=%d "
               "encA=%7.0f encP=%7.0f decA=%7.0f decP=%7.0f %s/%s\n",
               c->name, g_lv[li], a.enc_bytes, p.enc_bytes, parity, xAP, xPA,
               mbps(n, a.enc_med), mbps(n, p.enc_med),
               mbps(n, a.dec_med), mbps(n, p.dec_med), a.status, p.status);
        fflush(f); fflush(stdout);
    }
    fclose(f);
    printf("wrote perfmust_extra.tsv (%zu cells)\n", ncell);
    return 0;
}
