/* xharness3.c — own clean-room cross-build probe (xbuild3).
 * No Apple code, no third-party code. dlopen + dlsym only for sim cells;
 * LINKED mode uses host -lcompression for host cells.
 * CLI:
 *   xharness3 <libpath|LINKED> enc <algo_hex> <infile> <outfile>
 *   xharness3 <libpath|LINKED> dec <algo_hex> <infile> <outfile> <cap>
 *   xharness3 <libpath|LINKED> scratch <algo_hex>
 */
#include <compression.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);

static uint8_t *read_file(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { fprintf(stderr, "open-in %s\n", p); return NULL; }
    fseek(f, 0, SEEK_END);
    long L = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (L < 0) L = 0;
    uint8_t *b = malloc((size_t)L + 1);
    if (!b) { fclose(f); return NULL; }
    size_t r = fread(b, 1, (size_t)L, f);
    fclose(f);
    *n = r;
    return b;
}

static int write_file(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { fprintf(stderr, "open-out %s\n", p); return 1; }
    if (n && fwrite(b, 1, n, f) != n) { fclose(f); return 1; }
    fclose(f);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage\n"); return 2; }
    const char *lib = argv[1], *cmd = argv[2];
    enc_fn f_enc = NULL;
    dec_fn f_dec = NULL;
    sz_fn f_esz = NULL, f_dsz = NULL;
    void *h = NULL;
    if (!strcmp(lib, "LINKED")) {
#ifdef NO_LINKED
        fprintf(stderr, "LINKED unsupported in this build\n");
        return 2;
#else
        f_enc = compression_encode_buffer;
        f_dec = compression_decode_buffer;
        f_esz = compression_encode_scratch_buffer_size;
        f_dsz = compression_decode_scratch_buffer_size;
#endif
    } else {
        h = dlopen(lib, RTLD_NOW);
        if (!h) { fprintf(stderr, "dlopen %s: %s\n", lib, dlerror()); return 2; }
        f_enc = (enc_fn)dlsym(h, "compression_encode_buffer");
        f_dec = (dec_fn)dlsym(h, "compression_decode_buffer");
        f_esz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
        f_dsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
        if (!f_enc || !f_dec || !f_esz || !f_dsz) {
            fprintf(stderr, "dlsym missing\n");
            return 2;
        }
    }
    if (!strcmp(cmd, "scratch")) {
        if (argc != 4) return 2;
        compression_algorithm a = (compression_algorithm)strtoul(argv[3], 0, 0);
        printf("SCRATCH algo=0x%x dec=%zu enc=%zu\n", (unsigned)a, f_dsz(a), f_esz(a));
        return 0;
    }
    if (!strcmp(cmd, "enc")) {
        if (argc != 6) return 2;
        compression_algorithm a = (compression_algorithm)strtoul(argv[3], 0, 0);
        size_t ilen = 0;
        uint8_t *ib = read_file(argv[4], &ilen);
        if (!ib && ilen) return 1;
        if (!ib) { ib = malloc(1); ilen = 0; }
        size_t olen = ilen + 1024 + 64;
        uint8_t *ob = malloc(olen);
        if (!ob) return 1;
        size_t n = f_enc(ob, olen, ib, ilen, NULL, a);
        if (write_file(argv[5], ob, n)) return 1;
        printf("ENC algo=0x%x in=%zu n=%zu\n", (unsigned)a, ilen, n);
        return 0;
    }
    if (!strcmp(cmd, "dec")) {
        if (argc != 7) return 2;
        compression_algorithm a = (compression_algorithm)strtoul(argv[3], 0, 0);
        size_t ilen = 0;
        uint8_t *ib = read_file(argv[4], &ilen);
        if (!ib && ilen) return 1;
        if (!ib) { ib = malloc(1); ilen = 0; }
        size_t cap = strtoul(argv[6], 0, 0);
        uint8_t *ob = malloc(cap + 1);
        if (!ob) return 1;
        size_t n = f_dec(ob, cap, ib, ilen, NULL, a);
        if (write_file(argv[5], ob, n)) return 1;
        printf("DEC algo=0x%x in=%zu cap=%zu n=%zu\n", (unsigned)a, ilen, cap, n);
        return 0;
    }
    fprintf(stderr, "bad cmd\n");
    return 2;
}
