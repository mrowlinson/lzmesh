/* ENC-BATT-R3 probe2: u18 gate walk for r3-min-e01 (n45 p16 @L1). */
#include <stdio.h>
#include <stdint.h>
#include <stddef.h>
#include <string.h>
#include <stdlib.h>
#include "../portrepo/src/lzmesh_enc.c"

static uint8_t buf[300000];

int main(int argc, char **argv) {
    const char *fn = argc > 1 ? argv[1] : "../encbatt/r3-min-e01.bin";
    int level = argc > 2 ? atoi(argv[2]) : 1;
    FILE *f = fopen(fn, "rb");
    size_t n;
    int p;
    uint32_t lenB, lenC, modes, bo, fo, ml;
    if (!f) { printf("no %s\n", fn); return 1; }
    n = fread(buf, 1, sizeof buf, f);
    fclose(f);
    printf("file=%s n=%zu level=%d\n", fn, n, level);
    printf("is_run=%d u12_period=%d\n", lzmesh_u9_is_run(buf, n),
           lzmesh_u12_period(buf, n));
    p = lzmesh_u18_period(buf, n);
    printf("u18_period=%d\n", p);
    if (p < 9) return 0;
    ml = (uint32_t)n - (uint32_t)p;
    printf("ml=%u floor_ok=%d long_take=%d\n", ml,
           lzmesh_u3_take_floor_ok(level, 0, ml),
           lzmesh_u3_long_take(ml));
    printf("rep2@pp=%d rep2@pp1=%d rep2@pp2=%d\n",
           lzmesh_u12_rep2_live(buf, n, (size_t)p),
           lzmesh_u12_rep2_live(buf, n, (size_t)p + 1),
           lzmesh_u12_rep2_live(buf, n, (size_t)p + 2));
    printf("slots_clean=%d hb(n)=%u hb(n-p)=%u\n",
           lzmesh_u18_slots_clean(buf, n, (size_t)p, level),
           lzmesh_u2_hash_bits(n, level),
           lzmesh_u2_hash_bits(n - (size_t)p, level));
    if (lzmesh_u18_layout(n, (uint32_t)p, &lenB, &lenC, &modes, &bo,
                          &fo)) {
        printf("layout ok lenB=%u lenC=%u modes=0x%x bo=%u fo=%u\n",
               lenB, lenC, modes, bo, fo);
        printf("gates_ok=%d tier1=%d tier2=%d comp_keep=%d\n",
               lzmesh_u4_comp_gates_ok((uint32_t)n, bo, fo),
               lzmesh_u3_tier1_comp((uint32_t)n, fo),
               lzmesh_u3_tier2_keep((size_t)fo + 10u, n),
               lzmesh_u7_comp_keep((uint32_t)n, fo, (size_t)fo + 10u,
                                    n, (uint32_t)n, bo,
                                    (uint32_t)p, 1));
    } else {
        printf("layout FAIL\n");
    }
    /* all shape wants at this level */
    printf("u18_want=%d u19=%d u21=%d u23=%d u27=%d u29=%d u30=%d u32=%d u33=%d u35=%d want_comp=%d\n",
           lzmesh_u18_want(buf, n, level),
           lzmesh_u19_want(buf, n, level),
           lzmesh_u21_want(buf, n, level),
           lzmesh_u23_want(buf, n, level),
           lzmesh_u27_want(buf, n, level),
           lzmesh_u29_want(buf, n, level),
           lzmesh_u30_want(buf, n, level),
           lzmesh_u32_want(buf, n, level),
           lzmesh_u33_want(buf, n, level),
           lzmesh_u35_want(buf, n, level),
           lzmesh_u4_want_comp(buf, n, level, NULL));
    return 0;
}
