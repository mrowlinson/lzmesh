/* perfmust.c R2 — Apple-vs-port throughput bench, own corpus (Stage-6 VERIFY).
 * R2 delta vs v2: port levels full-form (M14 reverted M1 dual-accept; bare
 * rejects). TSV level labels stay bare 0/1/5/9 for R1 comparability.
 * v2 fixes: mach_absolute_time clock (clock_gettime quantum is 1us here),
 * per-side inner iters (port needs more at small sizes; both sides hot),
 * long-period text gen (v1 200B-period sentence triggered Apple long-match
 * fast paths, inflating E01+ text numbers), FNV blob hashes per cell.
 * Levels: port bare 0/1/5/9, Apple 0xE00/0xE01/0xE05/0xE09, Apple decode
 * with COMPRESSION_LZMESH default (selector-blind). Decode timed on each
 * side's OWN bytes.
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

static uint64_t g_rng;
static uint64_t next64(void) {
    uint64_t x = g_rng;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    g_rng = x;
    return x * (uint64_t)0x2545F4914F6CDD1DULL;
}

static const char *kWords[] = {
    "time", "packet", "window", "forest", "river", "mountain", "cipher",
    "bridge", "lantern", "harbor", "copper", "signal", "meadow", "stone",
    "cloud", "engine", "garden", "harvest", "island", "jungle", "kernel",
    "ladder", "magnet", "needle", "orchard", "pilot", "quartz", "radar",
    "saddle", "temple", "umbra", "valley", "winter", "yellow", "zebra",
    "anchor", "boulder", "canyon", "drift", "ember", "flint", "glacier",
    "hammer", "ivory", "juniper", "kettle", "lumen", "marble", "north",
    "onyx", "prairie", "quarry", "ridge", "summit", "thunder", "union",
    "voyage", "willow", "xenon", "yonder", "zephyr", "amber", "basalt",
    "cinder", "dune", "elm", "fjord",
};
#define NWORDS (sizeof kWords / sizeof kWords[0])

static void gen_text(unsigned char *d, size_t n) {
    size_t pos = 0;
    while (pos < n) {
        const char *w = kWords[next64() % NWORDS];
        size_t wl = strlen(w);
        if (pos + wl + 2 > n) break;
        memcpy(d + pos, w, wl); pos += wl;
        {
            uint64_t r = next64() % 16;
            if (r == 0) { d[pos++] = '.'; d[pos++] = ' '; }
            else if (r == 1) d[pos++] = '\n';
            else d[pos++] = ' ';
        }
    }
    while (pos < n) d[pos++] = 'x';
}

static void gen_input(unsigned char *d, size_t n, int fam, unsigned seed) {
    size_t i;
    g_rng = (uint64_t)seed * (uint64_t)0x9E3779B97F4A7C15ULL + 0x12345ULL;
    switch (fam) {
    case 0: /* text: word salad, long period */
        gen_text(d, n);
        break;
    case 1: /* random */
        for (i = 0; i < n; i++) d[i] = (unsigned char)(next64() >> 37);
        break;
    case 2: /* zeros */
        memset(d, 0, n);
        break;
    case 3: { /* runs */
        size_t pos = 0;
        unsigned char v = (unsigned char)(seed + 1);
        while (pos < n) {
            size_t rl = 16 + (size_t)(next64() % 240);
            if (rl > n - pos) rl = n - pos;
            memset(d + pos, v, rl);
            pos += rl; v = (unsigned char)(v * 31 + 17);
        }
        break;
    }
    case 4: { /* mixed: 512 text / 512 random */
        size_t pos = 0;
        int chunk = 0;
        while (pos < n) {
            size_t ch = (n - pos < 512) ? n - pos : 512;
            if (chunk % 2 == 0) {
                size_t end = pos + ch, p = pos;
                while (p < end) {
                    const char *w = kWords[next64() % NWORDS];
                    size_t wl = strlen(w);
                    if (p + wl + 1 > end) break;
                    memcpy(d + p, w, wl); p += wl;
                    d[p++] = ' ';
                }
                while (p < end) d[p++] = 'y';
            } else {
                size_t j;
                for (j = 0; j < ch; j++)
                    d[pos + j] = (unsigned char)(next64() >> 37);
            }
            pos += ch; chunk++;
        }
        break;
    }
    default: /* edge: AA/55 + sparse random */
        for (i = 0; i < n; i++) {
            d[i] = (i % 2 == 0) ? 0xAA : 0x55;
            if (i % 97 == 0) d[i] = (unsigned char)(next64() >> 41);
        }
        break;
    }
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

/* inner iters per side: port needs more at small sizes (memcpy-fast ops);
 * Apple ops are slow enough that small inners suffice. Per-op ns reported. */
static int inner_apple(size_t n) {
    return (n <= 1024) ? 4 : (n <= 16384) ? 2 : 1;
}
static int inner_port(size_t n) {
    return (n <= 1024) ? 200 : (n <= 16384) ? 20 : (n <= 65536) ? 5 : 1;
}

static int g_alg[4] = { 0xE00, 0xE01, 0xE05, 0xE09 };
static int g_lv[4] = { 0, 1, 5, 9 };
static int g_plv[4] = { 0xE00, 0xE01, 0xE05, 0xE09 }; /* R2: port full-form-only (M14) */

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

static const char *kFam[6] = { "text", "random", "zeros", "runs", "mixed", "edge" };
static size_t kSize[4] = { 1024, 16384, 65536, 262144 };
static unsigned kSeed[3] = { 0, 38, 76 };

int main(void) {
    FILE *f;
    int si, fi, gi, li;
    mach_timebase_info(&g_tb);
    f = fopen("perfmust.tsv", "w");
    if (!f) { perror("fopen"); return 1; }
    fprintf(f, "seed\tsize\tfam\tlevel\tinnerA\tinnerP\ta_encB\ta_hash\t"
               "a_enc_med\ta_enc_min\ta_dec_med\ta_dec_min\ta_st\tp_encB\t"
               "p_hash\tp_enc_med\tp_enc_min\tp_dec_med\tp_dec_min\tp_st\t"
               "parity\txAP\txPA\ta_nd\tp_nd\n");
    for (li = 0; li < 4; li++) {
        size_t pa = compression_encode_scratch_buffer_size(g_alg[li]);
        size_t pp = lzmesh_encode_scratch_size(g_plv[li]);
        printf("L%d apple_scr=%zu port_scr=%zu %s\n", g_lv[li], pa, pp,
               pa == pp ? "MATCH" : "DIFF");
    }
    printf("dec_scratch apple=%zu port=%zu\n",
           compression_decode_scratch_buffer_size(ALG_DFLT),
           lzmesh_decode_scratch_size());
    fflush(stdout);
    for (si = 0; si < 4; si++) {
        for (fi = 0; fi < 6; fi++) {
            for (gi = 0; gi < 3; gi++) {
                size_t n = kSize[si];
                gen_input(g_src, n, fi, kSeed[gi]);
                for (li = 0; li < 4; li++) {
                    Side a = run_apple(g_src, n, li);
                    Side p = run_port(g_src, n, li);
                    uint64_t ha = fnv1a(g_blobA, a.enc_bytes);
                    uint64_t hp = fnv1a(g_blobP, p.enc_bytes);
                    int parity = (strcmp(a.status, "OK") == 0 &&
                                  a.enc_bytes == p.enc_bytes && ha == hp &&
                                  memcmp(g_blobA, g_blobP, a.enc_bytes) == 0);
                    size_t xa = compression_decode_buffer(
                        g_dec, n, g_blobP, p.enc_bytes, g_adscr, ALG_DFLT);
                    int xAP = (xa == n && (n == 0 || memcmp(g_dec, g_src, n) == 0));
                    size_t xp = lzmesh_decode(g_dec, n, g_blobA, a.enc_bytes, g_pdscr);
                    int xPA = (xp == n && (n == 0 || memcmp(g_dec, g_src, n) == 0));
                    fprintf(f, "%u\t%zu\t%s\t%d\t%d\t%d\t%zu\t%llx\t"
                               "%llu\t%llu\t%llu\t%llu\t%s\t%zu\t%llx\t"
                               "%llu\t%llu\t%llu\t%llu\t%s\t%d\t%d\t%d\t"
                               "%d\t%d\n",
                            kSeed[gi], n, kFam[fi], g_lv[li],
                            inner_apple(n), inner_port(n),
                            a.enc_bytes, (unsigned long long)ha,
                            (unsigned long long)a.enc_med,
                            (unsigned long long)a.enc_min,
                            (unsigned long long)a.dec_med,
                            (unsigned long long)a.dec_min, a.status,
                            p.enc_bytes, (unsigned long long)hp,
                            (unsigned long long)p.enc_med,
                            (unsigned long long)p.enc_min,
                            (unsigned long long)p.dec_med,
                            (unsigned long long)p.dec_min, p.status,
                            parity, xAP, xPA, a.nondet, p.nondet);
                    fflush(f);
                }
                printf("done size=%zu fam=%s seed=%u\n", n, kFam[fi], kSeed[gi]);
                fflush(stdout);
            }
        }
    }
    fclose(f);
    printf("wrote perfmust.tsv\n");
    return 0;
}
