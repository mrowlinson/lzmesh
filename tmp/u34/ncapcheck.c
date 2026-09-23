/* u34 NCAP validation: wrapper(NULL) vs _scratch agreement + fuzz + bign. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

int lzmesh_u35_want(const uint8_t *src, size_t size, int level);
size_t lzmesh_u35_emit(uint8_t *dst, size_t dst_capacity,
    const uint8_t *src, size_t size, int level);
int lzmesh_u35_want_scratch(const uint8_t *src, size_t size, int level,
    void *scratch);
size_t lzmesh_u35_emit_scratch(uint8_t *dst, size_t dst_capacity,
    const uint8_t *src, size_t size, int level, void *scratch);
unsigned lzmesh_u35_cert_scratch_u32(size_t n);

static uint32_t rng = 0x243F6A88u;
static uint32_t nextr(void) {
    rng ^= rng << 13;
    rng ^= rng >> 17;
    rng ^= rng << 5;
    return rng;
}

static uint8_t *readf(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    uint8_t *b;
    long s;
    if (!f)
        return 0;
    fseek(f, 0, SEEK_END);
    s = ftell(f);
    fseek(f, 0, SEEK_SET);
    b = malloc((size_t)s ? (size_t)s : 1u);
    if (s > 0 && fread(b, 1, (size_t)s, f) != (size_t)s) {
        fclose(f);
        free(b);
        return 0;
    }
    fclose(f);
    *n = (size_t)s;
    return b;
}

/* returns mismatches; prints one line per case when verbose */
static int both(const uint8_t *v, size_t n, uint8_t *o1, uint8_t *o2,
    size_t cap, const char *tag, int verbose, size_t *ne) {
    uint32_t *sc = malloc(4u * n + 64u);
    int w0, w1;
    size_t e0 = 0u, e1 = 0u;
    int mm = 0;
    w0 = lzmesh_u35_want(v, n, 1);
    w1 = lzmesh_u35_want_scratch(v, n, 1, sc);
    if (w0 != w1) {
        if (verbose)
            printf("%s: WANT-MISMATCH null=%d scratch=%d\n", tag, w0, w1);
        free(sc);
        return 1;
    }
    if (w0) {
        e0 = lzmesh_u35_emit(o1, cap, v, n, 1);
        e1 = lzmesh_u35_emit_scratch(o2, cap, v, n, 1, sc);
        if (e0 != e1 || memcmp(o1, o2, e0) != 0)
            mm = 1;
    }
    if (verbose)
        printf("%s: n=%lu want=%d emit=%lu %s\n", tag, (unsigned long)n,
            w0, (unsigned long)e0, mm ? "MISMATCH" : "agree");
    if (ne)
        *ne = e0;
    free(sc);
    return mm;
}

int main(int argc, char **argv) {
    int ai, mm = 0, fuzz = 0, bg = 0;
    size_t cap = 200000u;
    uint8_t *o1 = malloc(cap), *o2 = malloc(cap);
    for (ai = 1; ai < argc; ai++) {
        if (strcmp(argv[ai], "fuzz") == 0) {
            fuzz = 1;
            continue;
        }
        if (strcmp(argv[ai], "big") == 0) {
            bg = 1;
            continue;
        }
        {
            char pv[256], pg[256];
            uint8_t *vec, *gold;
            size_t nv, ng, ne = 0u;
            snprintf(pv, sizeof pv,
                "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34/vec_%s.bin",
                argv[ai]);
            snprintf(pg, sizeof pg,
                "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34/gold_%s.bin",
                argv[ai]);
            vec = readf(pv, &nv);
            gold = readf(pg, &ng);
            if (!vec || !gold) {
                printf("%s: MISSING\n", argv[ai]);
                free(vec);
                free(gold);
                continue;
            }
            mm += both(vec, nv, o1, o2, cap, argv[ai], 0, &ne);
            printf("%s: dual-agree emit=%lu gold=%lu %s\n", argv[ai],
                (unsigned long)ne, (unsigned long)ng,
                (ne == ng && memcmp(o1, gold, ng) == 0) ? "IDENT" : "DIF");
            if (ne != ng || memcmp(o1, gold, ng) != 0)
                mm++;
            free(vec);
            free(gold);
        }
    }
    if (fuzz) {
        int t, acc = 0;
        for (t = 0; t < 400; t++) {
            static const unsigned alph[4] = { 2u, 4u, 44u, 256u };
            unsigned a = alph[nextr() % 4u];
            size_t n = 4u + nextr() % 4097u;
            uint8_t *v = malloc(n);
            size_t i;
            char tag[64];
            for (i = 0u; i < n; i++)
                v[i] = (uint8_t)(nextr() % a + 1u);
            /* sometimes plant quad / early 3-run */
            if (nextr() % 3u == 0u && n > 20u) {
                size_t p = nextr() % (n - 8u), q = nextr() % (n - 8u);
                memcpy(v + q, v + p, 4u);
            }
            if (nextr() % 4u == 0u && n > 260u) {
                size_t p = 1u + nextr() % 256u;
                v[p - 1u] = v[p];
                v[p + 1u] = v[p];
            }
            snprintf(tag, sizeof tag, "fz%d", t);
            if (lzmesh_u35_want(v, n, 1))
                acc++;
            mm += both(v, n, o1, o2, cap, tag, 0, NULL);
            free(v);
        }
        printf("fuzz: 400 cases, accepted=%d, mismatches=%d\n", acc, mm);
    }
    if (bg) {
        static const size_t ns[3] = { 5000u, 20000u, 65000u };
        int t;
        for (t = 0; t < 3; t++) {
            size_t n = ns[t], i, ne = 0u;
            uint8_t *v = malloc(n);
            char tag[64], po[256], pi[256];
            clock_t c0;
            double el;
            int tries = 0;
            do { /* random u255 until no-take accepted */
                for (i = 0u; i < n; i++)
                    v[i] = (uint8_t)(nextr() % 255u + 1u);
                tries++;
            } while (!lzmesh_u35_want_scratch(v, n, 1, malloc(4u * n))
                && tries < 10);
            snprintf(tag, sizeof tag, "big%lu", (unsigned long)n);
            c0 = clock();
            mm += both(v, n, o1, o2, cap, tag, 0, &ne);
            el = (double)(clock() - c0) / CLOCKS_PER_SEC;
            /* framing sanity: tag/END/bo/fo/footer */
            {
                uint32_t ds = 0u;
                unsigned bo = 0u, fo = 0u;
                int ok = 0;
                if (ne > 20u && o1[0] == 0x01 && o1[ne - 1u] == 0xff) {
                    ds = (uint32_t)o1[1] | ((uint32_t)o1[2] << 8)
                        | ((uint32_t)o1[3] << 16) | ((uint32_t)o1[4] << 24);
                    bo = (unsigned)o1[5] | ((unsigned)o1[6] << 8);
                    fo = (unsigned)o1[7] | ((unsigned)o1[8] << 8);
                    ok = (ds == n && bo < fo && fo + 10u + 1u == ne);
                }
                printf("%s: n=%lu emit=%lu frame=%s tries=%d time=%.2fs\n",
                    tag, (unsigned long)n, (unsigned long)ne,
                    ok ? "ok" : "BAD", tries, el);
                if (!ok)
                    mm++;
            }
            snprintf(pi, sizeof pi,
                "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34/vec_%s.bin",
                tag);
            snprintf(po, sizeof po,
                "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34/gold_%s.bin",
                tag);
            {
                FILE *f = fopen(pi, "wb");
                if (f) {
                    fwrite(v, 1, n, f);
                    fclose(f);
                }
                f = fopen(po, "wb");
                if (f) {
                    fwrite(o1, 1, ne, f);
                    fclose(f);
                }
            }
            free(v);
        }
    }
    printf("TOTAL mismatches=%d\n", mm);
    free(o1);
    free(o2);
    return mm != 0;
}
