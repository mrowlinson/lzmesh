/* R20 want classifier: argv <file> <level>. Prints per-rung wants. */
#include <stdio.h>
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
#include "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/src/lzmesh_enc.c"

int main(int argc, char **argv) {
    FILE *f;
    uint8_t *src;
    size_t n, got;
    int level;
    if (argc != 3) { printf("usage: r20want file level\n"); return 1; }
    level = atoi(argv[2]);
    f = fopen(argv[1], "rb");
    if (!f) { printf("no input file\n"); return 1; }
    fseek(f, 0, SEEK_END);
    n = (size_t)ftell(f);
    fseek(f, 0, SEEK_SET);
    src = (uint8_t *)malloc(n ? n : 1);
    if (!src) { printf("oom\n"); fclose(f); return 1; }
    got = fread(src, 1, n, f);
    fclose(f);
    if (got != n) { printf("short read\n"); free(src); return 1; }
    printf("n=%zu level=%d run=%d\n", n, level,
        lzmesh_u9_is_run(src, n));
    printf("u12=%d u15=%d u18=%d u19=%d u21=%d u23=%d u27=%d u29=%d u30=%d u32=%d u33=%d u35=%d\n",
        lzmesh_u12_want(src, n, level), lzmesh_u15_want(src, n, level),
        lzmesh_u18_want(src, n, level), lzmesh_u19_want(src, n, level),
        lzmesh_u21_want(src, n, level), lzmesh_u23_want(src, n, level),
        lzmesh_u27_want(src, n, level), lzmesh_u29_want(src, n, level),
        lzmesh_u30_want(src, n, level), lzmesh_u32_want(src, n, level),
        lzmesh_u33_want(src, n, level), lzmesh_u35_want(src, n, level));
    printf("want_comp=%d\n",
        lzmesh_u4_want_comp(src, n, level, NULL));
    { /* emit-attempt splits lengths/layout fail (w=0) from keep veto (w>0) */
        uint8_t *dst = (uint8_t *)malloc(n + 6000u);
        size_t w = 0u;
        if (dst) {
            w = lzmesh_u35_emit(dst, n + 6000u, src, n, level);
            free(dst);
        }
        printf("u35_emit=%zu\n", w);
    }
    free(src);
    return 0;
}
