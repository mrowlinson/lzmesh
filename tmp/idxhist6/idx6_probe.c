#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*sz_fn)(int);

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "usage: %s <in> <enc_out> <selector_hex>\n", argv[0]);
        return 2;
    }
    const char *in_path = argv[1];
    const char *enc_path = argv[2];
    int algo = (int)strtol(argv[3], NULL, 0);
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 3; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn decsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    sz_fn encsz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    if (!enc || !dec || !decsz || !encsz) { fprintf(stderr, "dlsym fail\n"); return 4; }
    fprintf(stderr, "enc=%p dec=%p\n", (void *)enc, (void *)dec);
    FILE *f = fopen(in_path, "rb");
    if (!f) { perror("fopen in"); return 5; }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0 || n > (64 << 20)) { fprintf(stderr, "bad size %ld\n", n); fclose(f); return 6; }
    size_t in_n = (size_t)n;
    uint8_t *in = malloc(in_n ? in_n : 1);
    uint8_t *encb = malloc(in_n + 65536 + 16);
    uint8_t *decb = malloc(in_n ? in_n : 1);
    if (!in || !encb || !decb) { fprintf(stderr, "malloc fail\n"); return 7; }
    if (in_n && fread(in, 1, in_n, f) != in_n) { fprintf(stderr, "read fail\n"); return 8; }
    fclose(f);
    size_t e = enc(encb, in_n + 65536 + 16, in, in_n, NULL, algo);
    size_t d = 0;
    int match = 0;
    if (e > 0 && in_n > 0) {
        d = dec(decb, in_n, encb, e, NULL, algo);
        match = (d == in_n && memcmp(in, decb, in_n) == 0);
    } else if (e > 0 && in_n == 0) {
        d = 0; match = 1;
    }
    FILE *g = fopen(enc_path, "wb");
    if (!g) { perror("fopen enc"); return 9; }
    if (e && fwrite(encb, 1, e, g) != e) { fprintf(stderr, "write fail\n"); return 10; }
    fclose(g);
    fprintf(stderr, "enc=%zu dec=%zu match=%d dec_scratch=%zu enc_scratch=%zu algo=0x%x in=%zu\n",
            e, d, match, decsz(algo), encsz(algo), algo, in_n);
    free(in); free(encb); free(decb);
    dlclose(h);
    return 0;
}
