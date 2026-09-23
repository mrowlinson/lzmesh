/* ENC-BATT-R2 probe: which _want fires for s17-n24-sparse @L1. */
#include <stdio.h>
#include <stdint.h>
#include <stddef.h>
#include <string.h>
#include "src/lzmesh_enc.c"

int main(void) {
    /* s17-n24-sparse bytes (regenerated): print + test each wanter */
    uint8_t src[24];
    size_t i;
    /* bytes filled by argv-free regen: read from file */
    FILE *f = fopen("tmp/encbatt/s17.bin", "rb");
    if (!f) { printf("no input file\n"); return 1; }
    if (fread(src, 1, 24, f) != 24) { printf("short read\n"); return 1; }
    fclose(f);
    printf("input: ");
    for (i = 0; i < 24; i++) printf("%02x", src[i]);
    printf("\n");
    printf("u9_is_run=%d\n", lzmesh_u9_is_run(src, 24));
    printf("u12=%d u15=%d u18=%d u19=%d u21=%d u23=%d u27=%d u29=%d u30=%d u32=%d u33=%d u35=%d\n",
        lzmesh_u12_want(src, 24, 1), lzmesh_u15_want(src, 24, 1),
        lzmesh_u18_want(src, 24, 1), lzmesh_u19_want(src, 24, 1),
        lzmesh_u21_want(src, 24, 1), lzmesh_u23_want(src, 24, 1),
        lzmesh_u27_want(src, 24, 1), lzmesh_u29_want(src, 24, 1),
        lzmesh_u30_want(src, 24, 1), lzmesh_u32_want(src, 24, 1),
        lzmesh_u33_want(src, 24, 1), lzmesh_u35_want(src, 24, 1));
    printf("want_comp=%d\n", lzmesh_u4_want_comp(src, 24, 1, NULL));
    return 0;
}
