/* P12-W8 differential (scratch -> unit if green): real pack1_solve vs
 * candidate skip-solve Huffman multisets over harvested + fuzz vectors.
 * Usage: w8_diff vec1.bin ... [--fuzz N seed]
 * Exit 0 iff zero DANGER/MISMATCH for at least one variant.
 * Gate rule tested: hmax<=limit -> PM must succeed with equal multiset.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh_enc.c" /* real solve (static) in-TU; link WITHOUT liblzmesh.a */

static uint64_t rng_state;
static uint32_t rnd(void) {
    uint64_t x = rng_state;
    x ^= x << 13;
    x ^= x >> 7;
    x ^= x << 17;
    rng_state = x;
    return (uint32_t)(x >> 11);
}

/* base order: (freq,sym) asc insertion (mirrors PM base). */
static void base_sort(const uint32_t *freq, unsigned nsym, uint16_t *ord,
                      unsigned *nout) {
    unsigned i, n = 0u;
    for (i = 0u; i < nsym; i++)
        if (freq[i] != 0u)
            ord[n++] = (uint16_t)i;
    for (i = 1u; i < n; i++) {
        uint16_t x = ord[i];
        unsigned j = i;
        while (j > 0u && (freq[x] < freq[ord[j - 1u]]
               || (freq[x] == freq[ord[j - 1u]] && x < ord[j - 1u]))) {
            ord[j] = ord[j - 1u];
            j--;
        }
        ord[j] = x;
    }
    *nout = n;
}

/* Two-queue Huffman. listfirst: leaf wins weight ties vs package.
 * Returns maxlen (99 if degenerate), fills lens (0 for unused). */
static unsigned huff_2q(const uint32_t *freq, unsigned nsym, uint8_t *lens,
                        int listfirst) {
    uint16_t ord[256];
    uint32_t pw[256];
    uint16_t pa[256][2];
    unsigned pl[256];
    unsigned n = 0u, p = 0u, qh = 0u, qt = 0u;
    unsigned i, mx = 0u;
    unsigned nn;
    static unsigned char isleaf[512];
    static uint16_t ch[512][2];
    base_sort(freq, nsym, ord, &n);
    for (i = 0u; i < nsym; i++)
        lens[i] = 0u;
    if (n < 2u)
        return 0u;
    nn = 0u;
    for (i = 0u; i < n; i++) {
        isleaf[i] = 1u;
        (void)ord[i];
    }
    {
        uint32_t lw[256];
        for (i = 0u; i < n; i++)
            lw[i] = freq[ord[i]];
        nn = n;
        for (i = 0u; i < n - 1u; i++) {
            unsigned a, b;
            unsigned ai, bi;
            int aq, bq;
            unsigned k;
            for (k = 0u; k < 2u; k++) {
                uint32_t lc = (p < n) ? lw[p] : 0xFFFFFFFFu;
                uint32_t qc = (qt > qh) ? pw[qh] : 0xFFFFFFFFu;
                int takeleaf;
                if (lc < qc)
                    takeleaf = 1;
                else if (lc > qc)
                    takeleaf = 0;
                else
                    takeleaf = listfirst ? (p < n) : (qt <= qh);
                if (p >= n && qt <= qh)
                    return 99u;
                if (takeleaf && p >= n)
                    takeleaf = 0;
                if (!takeleaf && qt <= qh)
                    takeleaf = 1;
                if (k == 0u) {
                    if (takeleaf) {
                        a = p++;
                        aq = 1;
                    } else {
                        a = qh++;
                        aq = 0;
                    }
                } else {
                    if (takeleaf) {
                        b = p++;
                        bq = 1;
                    } else {
                        b = qh++;
                        bq = 0;
                    }
                }
            }
            {
                uint32_t wa = aq ? lw[a] : pw[a];
                uint32_t wb = bq ? lw[b] : pw[b];
                unsigned na = aq ? a : 0x100u + a;
                unsigned nb = bq ? b : 0x100u + b;
                (void)nn;
                pw[qt] = wa + wb;
                pa[qt][0] = (uint16_t)na;
                pa[qt][1] = (uint16_t)nb;
                pl[qt] = 0u;
                qt++;
                (void)ai;
                (void)bi;
            }
        }
    }
    /* depths: process packages in reverse (children have smaller ids). */
    {
        unsigned dp[512];
        for (i = 0u; i < 512u; i++)
            dp[i] = 0xFFu;
        if (qt == 0u)
            return 99u;
        dp[0x100u + qt - 1u] = 0u;
        for (i = qt; i > 0u; i--) {
            unsigned id = 0x100u + i - 1u;
            unsigned d = dp[id];
            unsigned c0, c1;
            if (d == 0xFFu)
                return 99u;
            c0 = pa[i - 1u][0];
            c1 = pa[i - 1u][1];
            dp[c0] = d + 1u;
            dp[c1] = d + 1u;
        }
        for (i = 0u; i < n; i++) {
            unsigned d = dp[i];
            if (d == 0xFFu)
                return 99u;
            lens[ord[i]] = (uint8_t)d;
            if (d > mx)
                mx = d;
        }
    }
    return mx;
}

static void ms_count(const uint8_t *lens, unsigned nsym, unsigned *cnt) {
    unsigned i;
    for (i = 0u; i <= 32u; i++)
        cnt[i] = 0u;
    for (i = 0u; i < nsym; i++)
        if (lens[i] != 0u && lens[i] <= 32u)
            cnt[lens[i]]++;
}

static unsigned long long ncase, nbind[3], nfit[3], nmm[3], ndanger, ncons;

static void check_case(const uint32_t *freq, unsigned nsym, unsigned limit,
                       const char *tag) {
    uint8_t lens[256], hl[256];
    unsigned pmr, hm, cnt1[33], cnt2[33];
    int v;
    ncase++;
    pmr = lzmesh_pack1_solve(freq, nsym, limit, lens);
    for (v = 0; v < 3; v++) {
        if (v < 2) {
            hm = huff_2q(freq, nsym, hl, v == 0);
            if (hm > limit) {
                nbind[v]++;
                continue;
            }
        } else {
            /* V2 = ship rule: s3 success + hmax<=limit -> skip PM. */
            uint8_t v0l[256];
            unsigned v0m;
            int s3r;
            v0m = huff_2q(freq, nsym, v0l, 1);
            s3r = lzmesh_s3_huff(freq, nsym, hl);
            hm = v0m;
            if (s3r == 0 || v0m > limit) {
                unsigned t2, pmx = 0u;
                nbind[v]++;
                if (pmr != 0u && v0m <= limit) {
                    for (t2 = 0u; t2 < nsym; t2++)
                        if (lens[t2] > pmx)
                            pmx = lens[t2];
                    if (pmx <= limit) {
                        ncons++;
                        if (ncons < 4)
                            printf("CONS %s nsym=%u lim=%u pmx=%u s3r=%d\n",
                                   tag, nsym, limit, pmx, s3r);
                    }
                }
                continue;
            }
            /* s3 ok + fits: s3 lens must equal V0 lens exactly. */
            if (memcmp(hl, v0l, nsym) != 0) {
                nmm[v]++;
                if (nmm[v] < 4)
                    printf("S3NEV0 %s nsym=%u lim=%u\n", tag, nsym, limit);
                continue;
            }
        }
        nfit[v]++;
        if (pmr == 0u) {
            ndanger++;
            if (ndanger < 5)
                printf("DANGER %s v=%d nsym=%u lim=%u hmax=%u\n",
                       tag, v, nsym, limit, hm);
            continue;
        }
        ms_count(lens, nsym, cnt1);
        ms_count(hl, nsym, cnt2);
        if (memcmp(cnt1, cnt2, sizeof cnt1) != 0) {
            nmm[v]++;
            if (nmm[v] < 4) {
                unsigned i;
                printf("MM %s v=%d nsym=%u lim=%u hmax=%u\n  pm:", tag, v,
                       nsym, limit, hm);
                for (i = 1u; i <= 12u; i++)
                    printf(" %u:%u", i, cnt1[i]);
                printf("\n  hf:");
                for (i = 1u; i <= 12u; i++)
                    printf(" %u:%u", i, cnt2[i]);
                printf("\n");
            }
        }
    }
}

int main(int argc, char **argv) {
    int v;
    unsigned long long fuzzn = 0u;
    uint64_t fuzzseed = 12345u;
    int ai;
    for (ai = 1; ai < argc; ai++) {
        if (strcmp(argv[ai], "--fuzz") == 0 && ai + 2 < argc) {
            fuzzn = strtoull(argv[++ai], 0, 10);
            fuzzseed = strtoull(argv[++ai], 0, 10);
        }
    }
    /* harvested files */
    for (ai = 1; ai < argc; ai++) {
        FILE *f;
        uint8_t hdr[8];
        if (strcmp(argv[ai], "--fuzz") == 0) {
            ai += 2;
            continue;
        }
        f = fopen(argv[ai], "rb");
        if (f == 0) {
            fprintf(stderr, "open %s fail\n", argv[ai]);
            return 2;
        }
        while (fread(hdr, 1, 8, f) == 8) {
            uint32_t nsym, limit, freq[256];
            char tag[256];
            memcpy(&nsym, hdr, 4);
            memcpy(&limit, hdr + 4, 4);
            if (nsym == 0u || nsym > 256u || fread(freq, 4, nsym, f) != nsym)
                break;
            snprintf(tag, sizeof tag, "f=%s case=%llu", argv[ai], ncase + 1);
            check_case(freq, nsym, limit, tag);
        }
        fclose(f);
    }
    /* fuzz */
    rng_state = fuzzseed * 2u + 1u;
    {
        unsigned long long fi;
        const unsigned nset[] = { 2, 3, 4, 5, 6, 7, 8, 12, 16, 24, 32, 48,
                                  64, 96, 128, 180, 256 };
        for (fi = 0u; fi < fuzzn; fi++) {
            uint32_t freq[256], nsym = 256u, limit = 10u, n;
            uint8_t lens[256], hl[256];
            unsigned pmr, hm, cnt1[33], cnt2[33], i, shape;
            n = nset[rnd() % (sizeof nset / sizeof nset[0])];
            shape = rnd() % 8u;
            for (i = 0u; i < nsym; i++)
                freq[i] = 0u;
            {
                unsigned base = rnd() % nsym;
                for (i = 0u; i < n; i++) {
                    unsigned s = (base + i) % nsym;
                    uint32_t f;
                    switch (shape) {
                    case 0:
                        f = 1u + rnd() % 1000u;
                        break;
                    case 1:
                        f = 1u + rnd() % 4u;
                        break; /* ties */
                    case 2:
                        f = (i == 0u) ? 100000u : 1u + rnd() % 10u;
                        break; /* spike */
                    case 3:
                        f = 1u << (rnd() % 12u);
                        break; /* pow2 */
                    case 4: {
                        uint32_t qq = 1u + rnd() % 2048u;
                        uint32_t r = 1u + rnd() % 5000u;
                        f = (r < qq) ? qq : r;
                        break;
                    } /* qfloor */
                    case 5:
                        f = 1u + (i * i) % 500u;
                        break; /* quad */
                    case 6:
                        f = 5000u - i * 3u;
                        break; /* ramp */
                    default:
                        f = 1u + rnd() % 65536u;
                        break;
                    }
                    freq[s] = f;
                }
            }
            if ((rnd() % 5u) == 0u) {
                limit = 5u;
                nsym = 11u;
                for (i = 0u; i < 256u; i++)
                    freq[i] = 0u;
                n = 2u + rnd() % 10u;
                for (i = 0u; i < n; i++)
                    freq[i] = 1u + rnd() % (shape == 1u ? 3u : 200u);
            }
            {
                char tag[128];
                snprintf(tag, sizeof tag, "fuzz=%llu n=%u lim=%u shape=%u",
                         fi, n, limit, shape);
                check_case(freq, nsym, limit, tag);
            }
        }
    }
    printf("cases=%llu\n", ncase);
    for (v = 0; v < 3; v++)
        printf("V%d fit=%llu bind=%llu MM=%llu\n", v, nfit[v], nbind[v],
               nmm[v]);
    printf("DANGER(pm-fail+hfit)=%llu CONS=%llu\n", ndanger, ncons);
    return (ndanger == 0u && nmm[2] == 0u) ? 0 : 1;
}
