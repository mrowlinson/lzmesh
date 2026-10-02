/* bench_regions.c — R13-L0RES pricing micro-bench (scratch only, never ship).
 * Includes combo variant TU for REAL s3_huff/rank_assign; replicates H1 hist
 * + V2d bitc loops VERBATIM for pricing. Inputs: real dumped blocks.
 * Usage: ./bench_regions <dump> <mode> <iters>
 * modes: huff rank bitc hist  (env R13_NOHSORT/R13_NOMSORT/R13_NOBITC gate)
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#include "var/enc-combo.c"

#define MAXB 64

static uint8_t *g_blk[MAXB];
static uint32_t g_freq[MAXB][256];
static uint8_t g_lens[MAXB][256];
static uint32_t g_n[MAXB];
static int g_nb = 0;

static uint64_t now_ns(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint64_t)ts.tv_sec * 1000000000u + (uint64_t)ts.tv_nsec;
}

static int load_dump(const char *path) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror("fopen"); return 0; }
    for (;;) {
        uint32_t n;
        if (fread(&n, 4, 1, f) != 1) break;
        if (g_nb >= MAXB || n == 0u || n > 131072u) { fclose(f); return 0; }
        if (fread(g_freq[g_nb], 4, 256, f) != 256) { fclose(f); return 0; }
        if (fread(g_lens[g_nb], 1, 256, f) != 256) { fclose(f); return 0; }
        g_blk[g_nb] = malloc(n ? n : 1);
        if (!g_blk[g_nb]) { fclose(f); return 0; }
        if (fread(g_blk[g_nb], 1, n, f) != n) { fclose(f); return 0; }
        g_n[g_nb] = n;
        g_nb++;
    }
    fclose(f);
    return g_nb > 0;
}

static volatile uint64_t g_sink;

int main(int argc, char **argv) {
    int iters, it, b;
    uint64_t t0, dt, ck = 1469598103934665603ull;
    if (argc != 4) { fprintf(stderr, "usage: %s dump mode iters\n", argv[0]); return 2; }
    if (!load_dump(argv[1])) return 2;
    iters = atoi(argv[3]);
    if (iters < 1) return 2;
    if (!strcmp(argv[2], "huff")) {
        /* replicate q-floor single pass + s3_huff (real static fn) */
        static uint8_t wlens[256];
        t0 = now_ns();
        for (it = 0; it < iters; it++) {
            for (b = 0; b < g_nb; b++) {
                uint32_t qfreq[256];
                unsigned unsym = 0u, wbound, qq, i2;
                for (i2 = 0u; i2 < 256u; i2++)
                    if (g_freq[b][i2] != 0u) unsym++;
                wbound = lzmesh_pack1_w23(unsym, 10u);
                if (wbound == 0u || wbound > 10u) return 1;
                qq = (g_n[b] >> wbound) + 1u;
                for (i2 = 0u; i2 < 256u; i2++)
                    qfreq[i2] = (g_freq[b][i2] != 0u && g_freq[b][i2] < qq)
                        ? qq : g_freq[b][i2];
                if (!lzmesh_s3_huff(qfreq, 256u, wlens)) return 1;
                for (i2 = 0u; i2 < 256u; i2 += 37u) {
                    ck ^= wlens[i2]; ck *= 1099511628211ull;
                }
            }
        }
        dt = now_ns() - t0;
    } else if (!strcmp(argv[2], "rank")) {
        static uint8_t wlens[256];
        t0 = now_ns();
        for (it = 0; it < iters; it++) {
            for (b = 0; b < g_nb; b++) {
                unsigned i2;
                memcpy(wlens, g_lens[b], 256);
                lzmesh_u35_rank_assign(g_freq[b], wlens);
                for (i2 = 0u; i2 < 256u; i2 += 37u) {
                    ck ^= wlens[i2]; ck *= 1099511628211ull;
                }
            }
        }
        dt = now_ns() - t0;
    } else if (!strcmp(argv[2], "bitc")) {
        /* verbatim V2d replication */
        int nobitc = getenv("R13_NOBITC") != NULL;
        t0 = now_ns();
        for (it = 0; it < iters; it++) {
            for (b = 0; b < g_nb; b++) {
                const uint8_t *s = g_blk[b];
                const uint8_t *lens = g_lens[b];
                unsigned bitc[8] = { 65u, 1u, 1u, 1u, 1u, 1u, 1u, 1u };
                uint64_t dbits = 0u;
                unsigned i, n8 = g_n[b], m8 = n8 & ~7u;
                uint8_t L0, L1, L2, L3, L4, L5, L6, L7;
                if (nobitc) {
                    for (i = 0u; i < m8; i += 8u)
                        dbits += 8u;
                    for (i = m8; i < n8; i++)
                        dbits += 1u;
                } else {
                    for (i = 0u; i < m8; i += 8u) {
                        L0 = lens[s[i]];
                        L1 = lens[s[i + 1u]];
                        L2 = lens[s[i + 2u]];
                        L3 = lens[s[i + 3u]];
                        L4 = lens[s[i + 4u]];
                        L5 = lens[s[i + 5u]];
                        L6 = lens[s[i + 6u]];
                        L7 = lens[s[i + 7u]];
                        bitc[0] += L0;
                        bitc[1] += L1;
                        bitc[2] += L2;
                        bitc[3] += L3;
                        bitc[4] += L4;
                        bitc[5] += L5;
                        bitc[6] += L6;
                        bitc[7] += L7;
                        dbits += (uint64_t)(L0 + L1 + L2 + L3 + L4 + L5 + L6 + L7);
                    }
                    for (i = m8; i < n8; i++) {
                        L0 = lens[s[i]];
                        bitc[i & 7u] += L0;
                        dbits += L0;
                    }
                }
                ck ^= dbits ^ bitc[0] ^ bitc[7]; ck *= 1099511628211ull;
            }
        }
        dt = now_ns() - t0;
    } else if (!strcmp(argv[2], "hist")) {
        /* verbatim H1 4-lane replication */
        t0 = now_ns();
        for (it = 0; it < iters; it++) {
            for (b = 0; b < g_nb; b++) {
                const uint8_t *s = g_blk[b];
                uint32_t freq[256];
                uint32_t f1[256], f2[256], f3[256];
                unsigned i;
                for (i = 0u; i < 256u; i++) {
                    freq[i] = 0u; f1[i] = 0u; f2[i] = 0u; f3[i] = 0u;
                }
                {
                    unsigned n4 = g_n[b], m4 = n4 & ~3u;
                    for (i = 0u; i < m4; i += 4u) {
                        freq[s[i]]++;
                        f1[s[i + 1u]]++;
                        f2[s[i + 2u]]++;
                        f3[s[i + 3u]]++;
                    }
                    for (; i < n4; i++)
                        freq[s[i]]++;
                    for (i = 0u; i < 256u; i++)
                        freq[i] += f1[i] + f2[i] + f3[i];
                }
                for (i = 0u; i < 256u; i += 37u) {
                    ck ^= freq[i]; ck *= 1099511628211ull;
                }
            }
        }
        dt = now_ns() - t0;
    } else {
        fprintf(stderr, "bad mode\n");
        return 2;
    }
    g_sink = ck;
    printf("mode=%s iters=%d nblocks=%d ns=%llu ns_per_rep=%.1f ck=%llx\n",
           argv[2], iters, g_nb, (unsigned long long)dt,
           (double)dt / (double)iters,
           (unsigned long long)ck);
    return 0;
}
