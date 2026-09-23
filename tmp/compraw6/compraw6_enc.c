/* compraw6_enc: black-box Apple encoder ONLY via dlopen. No link-time compression. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint32_t u32le(uint8_t *p) { return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24); }
static uint32_t u16le(uint8_t *p) { return (uint32_t)p[0] | ((uint32_t)p[1] << 8); }

int main(int argc, char **argv) {
    if (argc != 4) { fprintf(stderr, "usage: %s <algo_hex> <in> <out>\n", argv[0]); return 2; }
    int algo = (int)strtol(argv[1], 0, 16);
    FILE *f = fopen(argv[2], "rb");
    if (!f) { perror("in"); return 2; }
    fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *in = malloc(n); fread(in, 1, n, f); fclose(f);

    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 2; }
    size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int) = dlsym(h, "compression_encode_buffer");
    size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int) = dlsym(h, "compression_decode_buffer");
    size_t (*dss_fn)(int) = dlsym(h, "compression_decode_scratch_buffer_size");
    size_t (*ess_fn)(int) = dlsym(h, "compression_encode_scratch_buffer_size");
    if (!enc_fn || !dec_fn || !dss_fn || !ess_fn) { fprintf(stderr, "dlsym fail\n"); return 2; }

    size_t cap = n + 1024;
    uint8_t *enc = malloc(cap);
    size_t e = enc_fn(enc, cap, in, n, NULL, algo);
    size_t ds = dss_fn(algo), es = ess_fn(algo);
    size_t d = 0; int match = 0;
    uint8_t *dec = malloc(n ? n : 1);
    if (e > 0) {
        d = dec_fn(dec, n, enc, e, NULL, algo);
        match = (d == (size_t)n && memcmp(in, dec, n) == 0);
        FILE *o = fopen(argv[3], "wb"); fwrite(enc, 1, e, o); fclose(o);
    }
    /* container walk: 0x00 stored 5+u32@1; 0x01 comp 10+u16@7; 0xFF end */
    int blocks = 0, walk = 0, tag0 = -1;
    size_t raw_sum = 0;
    if (e > 0) {
        tag0 = enc[0];
        size_t off = 0;
        walk = 1;
        for (;;) {
            if (off >= e) { walk = 0; break; }
            uint8_t t = enc[off];
            if (t == 0xFF) { walk = (off == e - 1); break; }
            if (t == 0x00) {
                if (off + 5 > e) { walk = 0; break; }
                uint32_t r = u32le(enc + off + 1);
                raw_sum += r; off += 5 + r; blocks++;
            } else if (t == 0x01) {
                if (off + 10 > e) { walk = 0; break; }
                uint32_t r = u32le(enc + off + 1);
                uint32_t f2 = u16le(enc + off + 7);
                raw_sum += r; off += 10 + f2; blocks++;
            } else { walk = 0; break; }
            if (blocks > 16) { walk = 0; break; }
        }
    }
    printf("algo=0x%X enc=%zu dec=%zu match=%d blocks=%d tag0=0x%02X raw_sum=%zu walk=%d ds=%zu es=%zu\n",
           algo, e, d, match, blocks, tag0 & 0xFF, raw_sum, walk, ds, es);
    return 0;
}
