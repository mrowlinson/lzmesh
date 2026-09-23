/* lenbound dec_test — own harness, decode mutated Apple output.
 * Usage: ./dec_test src.bin expected_N
 * dst = expected_N + 65536 slack (avoids undersized-truncation ambiguity).
 * Prints ret, match info. ret==0 => REJECT.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s src.bin expected_N\n", argv[0]); return 2; }
    const char *path = argv[1];
    long EN = atol(argv[2]);
    if (EN < 0 || EN > 40000000) { fprintf(stderr, "bad expected_N\n"); return 2; }
    size_t exp_n = (size_t)EN;
    FILE *f = fopen(path, "rb");
    if (!f) { perror("fopen"); return 1; }
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (sz <= 0) { fprintf(stderr, "empty file\n"); return 1; }
    size_t src_size = (size_t)sz;
    uint8_t *src = malloc(src_size);
    if (!src) return 1;
    if (fread(src, 1, src_size, f) != src_size) { perror("fread"); return 1; }
    fclose(f);
    size_t dst_cap = exp_n + 65536;
    if (dst_cap < 65536) dst_cap = 65536;
    uint8_t *dst = malloc(dst_cap);
    if (!dst) return 1;
    memset(dst, 0xCC, dst_cap);
    size_t r = compression_decode_buffer(dst, dst_cap, src, src_size, NULL, COMPRESSION_LZMESH);
    printf("src=%s src_size=%zu dst_cap=%zu exp_n=%zu ret=%zu\n", path, src_size, dst_cap, exp_n, r);
    if (r == 0) {
        printf("verdict=REJECT ret0\n");
        free(src); free(dst);
        return 0;
    }
    /* compare to 'A' x exp_n prefix */
    size_t cmp = r < exp_n ? r : exp_n;
    size_t first_diff = cmp;
    for (size_t i = 0; i < cmp; i++) {
        if (dst[i] != (uint8_t)'A') { first_diff = i; break; }
    }
    int prefix_match = (first_diff == cmp);
    printf("ret_eq_exp=%d prefix_match=%d first_diff=%zu cmp_len=%zu\n",
           (r == exp_n), prefix_match, first_diff, cmp);
    if (r != exp_n) {
        printf("verdict=%s ret!=exp (ret=%zu exp=%zu)\n",
               (r == dst_cap) ? "TRUNC?-at-cap" : "LENGTH-MISMATCH", r, exp_n);
    } else if (!prefix_match) {
        printf("verdict=CONTENT-MISMATCH first_diff=%zu got=0x%02x\n", first_diff, dst[first_diff]);
    } else {
        printf("verdict=ACCEPT full-match\n");
    }
    /* dump first 32 decoded bytes hex for evidence */
    printf("dec_head:");
    for (size_t i = 0; i < r && i < 32; i++) printf(" %02x", dst[i]);
    printf("\n");
    free(src); free(dst);
    return 0;
}
