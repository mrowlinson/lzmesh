/* ENC-BATT-R3 probe: which u12 gate vetoes r3-min-e05 (n26 p4 @L5). */
#include <stdio.h>
#include <stdint.h>
#include <stddef.h>
#include <string.h>
#include <stdlib.h>
#include "../portrepo/src/lzmesh_enc.c"

static uint8_t buf[300000];
static size_t readf(const char *fn) {
    FILE *f = fopen(fn, "rb");
    size_t n = 0;
    if (!f) { printf("no %s\n", fn); return 0; }
    n = fread(buf, 1, sizeof buf, f);
    fclose(f);
    return n;
}

int main(int argc, char **argv) {
    const char *fn = argc > 1 ? argv[1] : "tmp/encbatt/r3-min-e05.bin";
    int level = argc > 2 ? atoi(argv[2]) : 5;
    size_t n = readf(fn);
    int p;
    uint32_t lenB, lenC, modes, bo, fo, ml;
    if (!n) return 1;
    printf("file=%s n=%zu level=%d\n", fn, n, level);
    printf("is_run=%d\n", lzmesh_u9_is_run(buf, n));
    p = lzmesh_u12_period(buf, n);
    printf("u12_period=%d\n", p);
    if (p >= 2) {
        ml = (uint32_t)n - (uint32_t)p;
        printf("ml=%u floor_ok=%d\n", ml,
               lzmesh_u3_take_floor_ok(level, 0, ml));
        printf("rep2@pp=%d rep2@pp1=%d rep2@pp2=%d\n",
               lzmesh_u12_rep2_live(buf, n, (size_t)p),
               lzmesh_u12_rep2_live(buf, n, (size_t)p + 1),
               lzmesh_u12_rep2_live(buf, n, (size_t)p + 2));
        printf("slots_clean=%d\n",
               lzmesh_u12_slots_clean(buf, n, (size_t)p, level));
        printf("hb(n)=%u hb(n-p)=%u\n", lzmesh_u2_hash_bits(n, level),
               lzmesh_u2_hash_bits(n - (size_t)p, level));
        if (lzmesh_u12_layout(n, (uint32_t)p, &lenB, &lenC, &modes,
                              &bo, &fo)) {
            printf("layout ok lenB=%u lenC=%u modes=0x%x bo=%u fo=%u\n",
                   lenB, lenC, modes, bo, fo);
            printf("gates_ok=%d tier1=%d tier2=%d comp_keep=%d\n",
                   lzmesh_u4_comp_gates_ok((uint32_t)n, bo, fo),
                   lzmesh_u3_tier1_comp((uint32_t)n, fo),
                   lzmesh_u3_tier2_keep((size_t)fo + 10u, n),
                   lzmesh_u7_comp_keep((uint32_t)n, fo,
                                        (size_t)fo + 10u, n,
                                        (uint32_t)n, bo,
                                        (uint32_t)p, 1));
        } else {
            printf("layout FAIL\n");
        }
    }
    printf("u12_want=%d u15_want=%d u18_want=%d want_comp=%d\n",
           lzmesh_u12_want(buf, n, level),
           lzmesh_u15_want(buf, n, level),
           lzmesh_u18_want(buf, n, level),
           lzmesh_u4_want_comp(buf, n, level, NULL));
    return 0;
}
