/* u34 bigcheck: dual want/emit + framing for big inputs. */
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

int main(int argc, char **argv) {
    int ai, bad = 0;
    for (ai = 1; ai < argc; ai++) {
        char pi[256], po[256];
        FILE *f;
        uint8_t *v, *o1, *o2;
        size_t n, ne0 = 0u, ne1 = 0u;
        uint32_t *sc;
        int w0, w1;
        clock_t c0;
        double el0, el1;
        snprintf(pi, sizeof pi,
            "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34/vec_%s.bin",
            argv[ai]);
        f = fopen(pi, "rb");
        if (!f) {
            printf("%s: MISSING\n", argv[ai]);
            bad = 1;
            continue;
        }
        fseek(f, 0, SEEK_END);
        n = (size_t)ftell(f);
        fseek(f, 0, SEEK_SET);
        v = malloc(n);
        if (fread(v, 1, n, f) != n) {
            printf("%s: READFAIL\n", argv[ai]);
            fclose(f);
            free(v);
            bad = 1;
            continue;
        }
        fclose(f);
        o1 = malloc(n + 1024u);
        o2 = malloc(n + 1024u);
        sc = malloc(4u * n + 64u);
        c0 = clock();
        w0 = lzmesh_u35_want(v, n, 1);
        if (w0)
            ne0 = lzmesh_u35_emit(o1, n + 1024u, v, n, 1);
        el0 = (double)(clock() - c0) / CLOCKS_PER_SEC;
        c0 = clock();
        w1 = lzmesh_u35_want_scratch(v, n, 1, sc);
        if (w1)
            ne1 = lzmesh_u35_emit_scratch(o2, n + 1024u, v, n, 1, sc);
        el1 = (double)(clock() - c0) / CLOCKS_PER_SEC;
        printf("%s: n=%lu want=%d/%d emit=%lu/%lu time_null=%.2f "
               "time_scratch=%.2f %s\n",
            argv[ai], (unsigned long)n, w0, w1, (unsigned long)ne0,
            (unsigned long)ne1, el0, el1,
            (w0 == w1 && ne0 == ne1
                && (ne0 == 0u || memcmp(o1, o2, ne0) == 0)) ? "agree"
                                                            : "MISMATCH");
        if (!(w0 == w1 && ne0 == ne1
            && (ne0 == 0u || memcmp(o1, o2, ne0) == 0)))
            bad = 1;
        if (w0 && ne0 > 0u) {
            uint32_t ds = (uint32_t)o1[1] | ((uint32_t)o1[2] << 8)
                | ((uint32_t)o1[3] << 16) | ((uint32_t)o1[4] << 24);
            unsigned bo = (unsigned)o1[5] | ((unsigned)o1[6] << 8);
            unsigned fo = (unsigned)o1[7] | ((unsigned)o1[8] << 8);
            int ok = (o1[0] == 0x01 && o1[ne0 - 1u] == 0xff && ds == n
                && bo < fo && fo + 10u + 1u == ne0);
            printf("  frame=%s bo=%u fo=%u ratio=%.3f\n",
                ok ? "ok" : "BAD", bo, fo, (double)ne0 / (double)n);
            if (!ok)
                bad = 1;
            snprintf(po, sizeof po,
                "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34/gold_%s.bin",
                argv[ai]);
            f = fopen(po, "wb");
            if (f) {
                fwrite(o1, 1, ne0, f);
                fclose(f);
            }
        }
        free(v);
        free(o1);
        free(o2);
        free(sc);
    }
    printf("bigcheck: %s\n", bad ? "BAD" : "ALL-OK");
    return bad;
}
