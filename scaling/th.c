/* th.c — residual-time scaling harness (scaling lane R2-4).
 *
 * Rebuilt equivalent of the deleted timing-lane th pattern: ONE process,
 * both codecs in-process (port linked, Apple via dlopen like abench.c),
 * interleaved ABBA rounds. One invocation = one cell:
 *   th <family> <level 5|9> <mode ST|MT> <sizeMiB> <reps> <rounds>
 * Corpus = prefix of the family's infinite word at the cell size:
 *   per251   251-byte xorshift block (seed 0xC0FFEE) tiled
 *   per65521 65521-byte xorshift block (seed 0xBADA55) tiled
 *   tm       Thue-Morse bits mapped to 'a'+bit
 *   fib      Fibonacci word (a->ab, b->a) over {'a','b'}
 * Ours: lzmesh_encode_ex(NULL scratch). Mode ST sets LZMESH_MT_DISABLE=1
 * in-process before any encode (whole-stream); MT unsets it (default
 * geometry + pool workers). Apple: compression_encode_buffer.
 * Warmup (untimed) pins bytes; every timed rep byte-checks vs warmup.
 * TSV rows: family level mode sizeMiB side round rep plen ns
 * Build: cc -O2 -std=c11 -I<port/include> -o th th.c liblzmesh.a -ldl
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "lzmesh.h"

typedef size_t (*encode_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*scratch_fn)(int);

static encode_fn oenc;
static scratch_fn oesz;

static uint64_t now_ns(void)
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint64_t)ts.tv_sec * 1000000000ull + (uint64_t)ts.tv_nsec;
}

static uint32_t xs32(uint32_t *s)
{
    uint32_t x = *s;
    x ^= x << 13; x ^= x >> 17; x ^= x << 5;
    *s = x;
    return x;
}

static uint8_t *gen_family(const char *fam, size_t n)
{
    uint8_t *p = malloc(n ? n : 1);
    size_t i;
    if (!p) return NULL;
    if (strcmp(fam, "per251") == 0 || strcmp(fam, "per65521") == 0) {
        size_t per = strcmp(fam, "per251") == 0 ? 251u : 65521u;
        uint32_t s = strcmp(fam, "per251") == 0 ? 0xC0FFEEu : 0xBADA55u;
        uint8_t *blk = malloc(per);
        size_t k;
        if (!blk) { free(p); return NULL; }
        for (k = 0; k < per; k++) blk[k] = (uint8_t)(xs32(&s) >> 24);
        for (i = 0; i < n; i++) p[i] = blk[i % per];
        free(blk);
    } else if (strcmp(fam, "tm") == 0) {
        /* Thue-Morse by doubling: block = block + complement */
        size_t filled = 1;
        if (n == 0) return p;
        p[0] = 'a';
        while (filled < n) {
            size_t take = filled < n - filled ? filled : n - filled;
            size_t k;
            for (k = 0; k < take; k++)
                p[filled + k] = (uint8_t)(p[k] == 'a' ? 'b' : 'a');
            filled += take;
        }
    } else if (strcmp(fam, "fib") == 0) {
        /* Fibonacci word prefix. Invariant: p[0..a_len) is the current
         * word S_k, p[0..b_len) is S_{k-1} (prefix property). Next word
         * appends S_{k-1} (first b_len bytes), via memmove. */
        size_t a_len = 1, b_len = 0;
        if (n == 0) return p;
        p[0] = 'a';
        while (a_len < n) {
            size_t take;
            if (b_len == 0) { p[1] = 'b'; b_len = 1; a_len = 2; continue; }
            take = b_len < n - a_len ? b_len : n - a_len;
            memmove(p + a_len, p, take);
            {
                size_t na = a_len + take;
                b_len = a_len;
                a_len = na;
            }
        }
    } else {
        free(p);
        return NULL;
    }
    return p;
}

static int fails;

static void run_leg(const char *fam, int level_bare, const char *mode,
                    size_t mib, const uint8_t *src, size_t n, int side,
                    int round, int reps, uint8_t *dst, size_t cap,
                    uint8_t *base, size_t *base_len, void *ascratch)
{
    int level_full = 0xE00 | level_bare;
    int r;
    for (r = 0; r < reps; r++) {
        uint64_t t0 = now_ns();
        size_t w;
        uint64_t dt;
        if (side == 0)
            w = lzmesh_encode_ex(dst, cap, src, n, level_full, NULL, 0, 0);
        else
            w = oenc(dst, cap, src, n, ascratch, level_full);
        dt = now_ns() - t0;
        if (w == 0 || w > *base_len + cap / 16 ||
            (*base_len != 0 && (w != *base_len || memcmp(dst, base, w) != 0))) {
            if (*base_len == 0 && w != 0 && w <= cap) {
                memcpy(base, dst, w);
                *base_len = w;
            } else {
                fprintf(stderr, "th: %s nondeterminism side=%d round=%d rep=%d w=%lu base=%lu\n",
                        fam, side, round, r, (unsigned long)w, (unsigned long)*base_len);
                fails++;
                continue;
            }
        }
        printf("%s\te%02d\t%s\t%lu\t%s\t%d\t%d\t%lu\t%llu\n", fam, level_bare,
               mode, (unsigned long)mib, side == 0 ? "ours" : "apple",
               round, r, (unsigned long)w, (unsigned long long)dt);
        fflush(stdout);
    }
}

int main(int argc, char **argv)
{
    const char *fam, *mode;
    int level_bare, reps, rounds;
    size_t mib, n, cap;
    uint8_t *src, *dst, *base_ours, *base_apple;
    size_t blen_ours = 0, blen_apple = 0;
    void *ascratch = NULL;
    size_t asc_sz = 0;
    const char *lib;
    void *h;
    int round;

    if (argc != 7) {
        fprintf(stderr, "usage: %s <family> <5|9> <ST|MT> <sizeMiB> <reps> <rounds>\n", argv[0]);
        return 2;
    }
    fam = argv[1];
    level_bare = atoi(argv[2]);
    mode = argv[3];
    mib = strtoul(argv[4], NULL, 10);
    reps = atoi(argv[5]);
    rounds = atoi(argv[6]);
    if ((level_bare != 5 && level_bare != 9) ||
        (strcmp(mode, "ST") != 0 && strcmp(mode, "MT") != 0) ||
        reps < 1 || rounds < 1 || mib < 1) {
        fprintf(stderr, "th: bad args\n");
        return 2;
    }
    n = mib << 20;
    src = gen_family(fam, n);
    if (!src) { fprintf(stderr, "th: corpus gen failed\n"); return 2; }
    cap = n + n / 8 + 4096;
    dst = malloc(cap);
    base_ours = malloc(cap);
    base_apple = malloc(cap);
    if (!dst || !base_ours || !base_apple) {
        fprintf(stderr, "th: oom buffers\n");
        return 2;
    }
    lib = getenv("ORACLE_LIB");
    if (!lib) lib = "/usr/lib/libcompression.dylib";
    h = dlopen(lib, RTLD_NOW);
    if (!h) { fprintf(stderr, "th: dlopen failed\n"); return 2; }
    oenc = (encode_fn)dlsym(h, "compression_encode_buffer");
    oesz = (scratch_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    if (!oenc || !oesz) { fprintf(stderr, "th: dlsym failed\n"); return 2; }
    asc_sz = oesz(0xE00 | level_bare);
    ascratch = malloc(asc_sz ? asc_sz : 1);
    if (!ascratch) { fprintf(stderr, "th: oom apple scratch\n"); return 2; }

    if (strcmp(mode, "ST") == 0)
        setenv("LZMESH_MT_DISABLE", "1", 1);
    else
        unsetenv("LZMESH_MT_DISABLE");

    /* Untimed warmups pin baseline bytes (and warm caches/pools). */
    {
        size_t w = lzmesh_encode_ex(dst, cap, src, n, 0xE00 | level_bare, NULL, 0, 0);
        if (w == 0) { fprintf(stderr, "th: ours warmup failed\n"); return 1; }
        memcpy(base_ours, dst, w);
        blen_ours = w;
        w = oenc(dst, cap, src, n, ascratch, 0xE00 | level_bare);
        if (w == 0) { fprintf(stderr, "th: apple warmup failed\n"); return 1; }
        memcpy(base_apple, dst, w);
        blen_apple = w;
    }
    printf("# th family=%s level=e%02d mode=%s sizeMiB=%lu reps=%d rounds=%d ours_plen=%lu apple_plen=%lu\n",
           fam, level_bare, mode, (unsigned long)mib, reps, rounds,
           (unsigned long)blen_ours, (unsigned long)blen_apple);
    fflush(stdout);
    for (round = 0; round < rounds; round++) {
        if ((round & 1) == 0) {
            run_leg(fam, level_bare, mode, mib, src, n, 0, round, reps,
                    dst, cap, base_ours, &blen_ours, ascratch);
            run_leg(fam, level_bare, mode, mib, src, n, 1, round, reps,
                    dst, cap, base_apple, &blen_apple, ascratch);
        } else {
            run_leg(fam, level_bare, mode, mib, src, n, 1, round, reps,
                    dst, cap, base_apple, &blen_apple, ascratch);
            run_leg(fam, level_bare, mode, mib, src, n, 0, round, reps,
                    dst, cap, base_ours, &blen_ours, ascratch);
        }
    }
    free(ascratch);
    free(dst);
    free(base_ours);
    free(base_apple);
    free(src);
    return fails ? 1 : 0;
}
