/* apple_probe.c — OWN Apple-codec harness (stage6battery).
 * Uses ONLY public libcompression buffer API (compression.h, APPLE-DOC).
 * Selectors passed as raw ints; mapping E00=0xE00 etc is INFERRED, validated
 * behaviorally against STAGE6-READINESS recorded Apple bytes.
 * Usage:
 *   apple_probe enc <algohex> <infile> <outfile> [dstcap]
 *   apple_probe dec <algohex> <infile> <outfile> [dstcap]
 *   apple_probe escratch <algohex>   (encode scratch size)
 *   apple_probe dscratch <algohex>   (decode scratch size)
 * Prints: RET=<n> SRC=<n> DSTCAP=<n> on stdout. Exit 0 always (ret 0 = codec reject).
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint8_t *slurp(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror("fopen"); exit(3); }
    fseek(f, 0, SEEK_END);
    long L = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (L < 0) L = 0;
    uint8_t *b = malloc((size_t)L + 1);
    if (!b && L) { perror("malloc"); exit(3); }
    if (L && fread(b, 1, (size_t)L, f) != (size_t)L) { perror("fread"); exit(3); }
    fclose(f);
    *n = (size_t)L;
    return b;
}

static void spew(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror("fopen-out"); exit(3); }
    if (n && fwrite(b, 1, n, f) != n) { perror("fwrite"); exit(3); }
    fclose(f);
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage\n"); return 2; }
    if (!strcmp(argv[1], "escratch") && argc == 3) {
        compression_algorithm a = (compression_algorithm)strtoul(argv[2], 0, 0);
        printf("ESCRATCH=0x%x %zu\n", (unsigned)a,
               compression_encode_scratch_buffer_size(a));
        return 0;
    }
    if (!strcmp(argv[1], "dscratch") && argc == 3) {
        compression_algorithm a = (compression_algorithm)strtoul(argv[2], 0, 0);
        printf("DSCRATCH=0x%x %zu\n", (unsigned)a,
               compression_decode_scratch_buffer_size(a));
        return 0;
    }
    if (argc < 5) { fprintf(stderr, "usage\n"); return 2; }
    int is_enc = !strcmp(argv[1], "enc");
    int is_dec = !strcmp(argv[1], "dec");
    if (!is_enc && !is_dec) { fprintf(stderr, "usage\n"); return 2; }
    compression_algorithm algo = (compression_algorithm)strtoul(argv[2], 0, 0);
    size_t sn = 0;
    uint8_t *src = slurp(argv[3], &sn);
    size_t cap = 0;
    if (argc >= 6) cap = strtoull(argv[5], 0, 0);
    else cap = is_enc ? (sn + sn / 16 + 65536) : (64u * 1024u * 1024u);
    if (cap == 0) cap = 1; /* malloc(0) guard; codec still sees 0 below */
    size_t want = (argc >= 6) ? strtoull(argv[5], 0, 0) : cap;
    uint8_t *dst = malloc(cap ? cap : 1);
    if (!dst) { perror("malloc"); exit(3); }
    memset(dst, 0xAA, cap);
    size_t ret;
    if (is_enc)
        ret = compression_encode_buffer(dst, want, src, sn, NULL, algo);
    else
        ret = compression_decode_buffer(dst, want, src, sn, NULL, algo);
    spew(argv[4], dst, ret);
    printf("RET=%zu SRC=%zu DSTCAP=%zu ALGO=0x%x\n", ret, sn, want, (unsigned)algo);
    free(src);
    free(dst);
    return 0;
}
