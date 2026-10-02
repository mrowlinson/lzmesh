/* diff_sorts.c — R13-L0RES-D1 exactness: radix vs stock sorts (scratch).
 * Compares lzmesh_u35_radix_idx (real, via TU include) against verbatim
 * stock insertion (huff site) + msort (rank site) over random vectors.
 * Usage: ./diff_sorts <seed> <nvectors>
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#include "var/enc-d1.c" /* copy of D1 tree (frozen at harness build) */

/* verbatim stock huff insertion */
static void stock_ins(const uint32_t *freq, uint16_t *q1, unsigned n1) {
    unsigned i;
    for (i = 1u; i < n1; i++) {
        uint16_t x = q1[i];
        unsigned j = i;
        while (j > 0u && freq[x] < freq[q1[j - 1u]]) {
            q1[j] = q1[j - 1u];
            j--;
        }
        q1[j] = x;
    }
}

/* verbatim stock rank msort */
static void stock_msort(const uint32_t *freq, uint16_t *list,
    uint16_t *tmp, unsigned n)
{
    uint16_t *a = list;
    uint16_t *b = tmp;
    unsigned w;
    unsigned i;
    if (n < 2u)
        return;
    for (w = 1u; w < n; w <<= 1) {
        for (i = 0u; i < n; i += w << 1) {
            unsigned lo = i;
            unsigned mid = (i + w < n) ? i + w : n;
            unsigned hi = (i + (w << 1) < n) ? i + (w << 1) : n;
            unsigned x = lo;
            unsigned y = mid;
            unsigned o = lo;
            while (x < mid && y < hi) {
                uint16_t lx = a[x];
                uint16_t ry = a[y];
                if (freq[ry] > freq[lx]
                    || (freq[ry] == freq[lx] && ry > lx))
                    b[o++] = a[y++];
                else
                    b[o++] = a[x++];
            }
            while (x < mid)
                b[o++] = a[x++];
            while (y < hi)
                b[o++] = a[y++];
        }
        {
            uint16_t *t = a;
            a = b;
            b = t;
        }
    }
    if (a != list) {
        for (i = 0u; i < n; i++)
            list[i] = a[i];
    }
}

static uint64_t rng_state;
static uint32_t rnd(void) {
    rng_state ^= rng_state << 13;
    rng_state ^= rng_state >> 7;
    rng_state ^= rng_state << 17;
    return (uint32_t)(rng_state >> 11);
}

int main(int argc, char **argv) {
    long nv;
    long v;
    unsigned fails = 0u;
    if (argc != 3) { fprintf(stderr, "usage: %s seed nvectors\n", argv[0]); return 2; }
    rng_state = (uint64_t)atoi(argv[1]) * 0x9E3779B97F4A7C15ull + 1u;
    nv = atol(argv[2]);
    for (v = 0; v < nv; v++) {
        uint32_t freq[256], nf[256];
        uint16_t init[256], a[256], b[256], t[256];
        unsigned n, i, mode;
        /* n: bias edges + gate neighborhood + full */
        mode = rnd() % 10u;
        if (mode < 2u) n = 2u + rnd() % 62u;
        else if (mode < 4u) n = 60u + rnd() % 12u;
        else if (mode < 6u) n = 2u + rnd() % 255u;
        else n = 200u + rnd() % 57u;
        if (n < 2u) n = 2u;
        if (n > 256u) n = 256u;
        /* freq: ties-heavy / wide / extremes */
        mode = rnd() % 6u;
        for (i = 0u; i < n; i++) {
            uint32_t f;
            if (mode == 0u) f = 1u + rnd() % 7u;
            else if (mode == 1u) f = 1u + rnd() % 65535u;
            else if (mode == 2u) f = rnd();
            else if (mode == 3u) f = (rnd() % 3u == 0u) ? 1u : 1u + rnd() % 100000u;
            else if (mode == 4u) f = 1u;
            else f = (rnd() % 2u) ? 0xFFFFFFFFu : 1u + rnd() % 255u;
            if (f == 0u) f = 1u;
            freq[i] = f;
        }
        /* huff-shape: init sym-ASC, key freq ASC */
        for (i = 0u; i < n; i++)
            init[i] = (uint16_t)i;
        memcpy(a, init, n * 2);
        memcpy(b, init, n * 2);
        stock_ins(freq, a, n);
        lzmesh_u35_radix_idx(freq, b, t, n);
        if (memcmp(a, b, n * 2)) {
            printf("HUFF-ASC-FAIL v=%ld n=%u\n", v, n);
            if (++fails > 5u) return 1;
        }
        /* huff-shape with permuted (ord) init */
        for (i = n; i > 1u; i--) {
            unsigned j = rnd() % i;
            uint16_t tt = init[i - 1u];
            init[i - 1u] = init[j];
            init[j] = tt;
        }
        memcpy(a, init, n * 2);
        memcpy(b, init, n * 2);
        stock_ins(freq, a, n);
        lzmesh_u35_radix_idx(freq, b, t, n);
        if (memcmp(a, b, n * 2)) {
            printf("HUFF-ORD-FAIL v=%ld n=%u\n", v, n);
            if (++fails > 5u) return 1;
        }
        /* rank-shape: init sym-DESC of subset, key ~freq ASC */
        for (i = 0u; i < n; i++)
            init[i] = (uint16_t)(n - 1u - i);
        for (i = 0u; i < n; i++)
            nf[i] = ~freq[i];
        /* stock msort takes ASC init (it reorders fully anyway) */
        for (i = 0u; i < n; i++)
            a[i] = (uint16_t)i;
        memcpy(b, init, n * 2);
        stock_msort(freq, a, t, n);
        lzmesh_u35_radix_idx(nf, b, t, n);
        if (memcmp(a, b, n * 2)) {
            printf("RANK-FAIL v=%ld n=%u\n", v, n);
            if (++fails > 5u) return 1;
        }
    }
    printf("diff_sorts: %ld vectors x3 shapes, fails=%u\n", nv, fails);
    return fails ? 1 : 0;
}
