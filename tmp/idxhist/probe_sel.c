#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
static uint64_t rng = 0xabcdef123456789ULL;
static uint32_t rnd32(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return (uint32_t)(rng >> 11); }
int main(int argc, char **argv) {
    unsigned sel = 0xE05;
    if (argc > 1) sel = (unsigned)strtoul(argv[1], 0, 0);
    size_t n = 1048576;
    uint8_t *in = malloc(n), *enc = malloc(n+1024), *dec = malloc(n);
    for (size_t j = 0; j < n; j++) in[j] = (uint8_t)(' ' + (rnd32() % 64));
    // plant duplicates at varied distances to exercise T4
    size_t Ds[] = {16,64,256,1024,4096,16384,65536,262144,524288};
    for (unsigned i = 0; i < 9; i++) {
        size_t D = Ds[i], L = 1024, src = 5000 + i*100000, dst = src + D;
        if (dst + L < n) memcpy(in+dst, in+src, L);
    }
    size_t e = compression_encode_buffer(enc, n+1024, in, n, NULL, (compression_algorithm)sel);
    size_t d = compression_decode_buffer(dec, n, enc, e, NULL, (compression_algorithm)sel);
    int ok = (d==n && memcmp(in,dec,n)==0);
    fprintf(stderr, "SEL 0x%x n=%zu enc=%zu dec=%zu ok=%d\n", sel, n, e, d, ok);
    return ok?0:1;
}
