/* enc_probe.c — own black-box harness, no LZMESH repo contact.
 * build: xcrun clang -O2 -o enc_probe enc_probe.c -lcompression
 * usage: ./enc_probe <infile> <outfile> <selector_hex>   e.g. 0xE05 0xE09
 * prints: in_len enc_len dec_len roundtrip_ok dec_scratch enc_scratch
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void *xmalloc(size_t n) {
    void *p = malloc(n ? n : 1);
    if (!p) { fprintf(stderr, "oom %zu\n", n); exit(2); }
    return p;
}

int main(int argc, char **argv) {
    if (argc != 4) {
        fprintf(stderr, "usage: %s <in> <out> <selhex>\n", argv[0]);
        return 2;
    }
    const char *inpath = argv[1], *outpath = argv[2];
    unsigned sel = (unsigned)strtoul(argv[3], NULL, 0);
    compression_algorithm algo = (compression_algorithm)sel;

    FILE *f = fopen(inpath, "rb");
    if (!f) { perror("fopen in"); return 2; }
    fseek(f, 0, SEEK_END);
    long in_len = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (in_len < 0) { perror("ftell"); return 2; }
    uint8_t *in = xmalloc((size_t)in_len ? (size_t)in_len : 1);
    if (in_len > 0 && fread(in, 1, (size_t)in_len, f) != (size_t)in_len) {
        perror("fread"); return 2;
    }
    fclose(f);

    size_t enc_cap = (size_t)in_len + 1048576; /* slack for multi-block overhead */
    if (enc_cap < 1048576) enc_cap = 1048576;
    uint8_t *enc = xmalloc(enc_cap);
    size_t dec_cap = (size_t)in_len ? (size_t)in_len : 1;
    uint8_t *dec = xmalloc(dec_cap);

    size_t e = compression_encode_buffer(enc, enc_cap, in, (size_t)in_len, NULL, algo);
    if (e == 0) {
        printf("in=%ld enc=0 dec=NA ok=0\n", in_len);
        return 1;
    }
    size_t d = compression_decode_buffer(dec, dec_cap, enc, e, NULL, algo);
    int ok = (d == (size_t)in_len && (in_len == 0 || memcmp(in, dec, (size_t)in_len) == 0));

    FILE *o = fopen(outpath, "wb");
    if (!o) { perror("fopen out"); return 2; }
    if (fwrite(enc, 1, e, o) != e) { perror("fwrite"); return 2; }
    fclose(o);

    size_t ds = compression_decode_scratch_buffer_size(algo);
    size_t es = compression_encode_scratch_buffer_size(algo);
    printf("in=%ld enc=%zu dec=%zu ok=%d dec_scratch=%zu enc_scratch=%zu sel=0x%X\n",
           in_len, e, d, ok, ds, es, sel);
    return ok ? 0 : 1;
}
