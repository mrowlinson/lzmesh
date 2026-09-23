/* u11probe — U11CLOSER own harness. dlopen + dlsym, no Apple headers.
 * usage:
 *   u11probe enc <in> <out> <level 0|1|5|9>   -> prints enc=<n>
 *   u11probe dec <in> <out> <dstcap>           -> prints dec=<n>
 *   u11probe info                              -> scratch sizes + smoke vectors
 * exit 0 always on harness-ok; prints ERROR=... on failure.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int32_t ca_t;
static size_t (*p_enc)(uint8_t *, size_t, const uint8_t *, size_t, void *, ca_t);
static size_t (*p_dec)(uint8_t *, size_t, const uint8_t *, size_t, void *, ca_t);
static size_t (*p_esz)(ca_t);
static size_t (*p_dsz)(ca_t);

static int bind_all(void) {
    const char *names[] = {"libcompression.dylib",
                           "/usr/lib/libcompression.dylib", NULL};
    void *h = NULL;
    for (int i = 0; names[i] && !h; i++) h = dlopen(names[i], RTLD_NOW);
    if (!h) h = dlopen(NULL, RTLD_NOW); /* linked fallback */
    if (!h) return -1;
    p_enc = dlsym(h, "compression_encode_buffer");
    p_dec = dlsym(h, "compression_decode_buffer");
    p_esz = dlsym(h, "compression_encode_scratch_buffer_size");
    p_dsz = dlsym(h, "compression_decode_scratch_buffer_size");
    return (p_enc && p_dec && p_esz && p_dsz) ? 0 : -2;
}

static uint8_t *slurp(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END);
    long s = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t *b = malloc(s > 0 ? (size_t)s : 1);
    if (s > 0 && fread(b, 1, (size_t)s, f) != (size_t)s) {
        fclose(f);
        free(b);
        return NULL;
    }
    fclose(f);
    *n = (size_t)(s > 0 ? s : 0);
    return b;
}

static int dump(const char *p, uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) return -1;
    if (n && fwrite(b, 1, n, f) != n) {
        fclose(f);
        return -1;
    }
    fclose(f);
    return 0;
}

static ca_t alg(int level) { return (ca_t)(0xE00 + level); }

int main(int argc, char **argv) {
    if (argc < 2) {
        printf("ERROR=usage\n");
        return 0;
    }
    if (bind_all() != 0) {
        printf("ERROR=bind\n");
        return 0;
    }
    if (!strcmp(argv[1], "info")) {
        int lv[] = {0, 1, 5, 9};
        for (int i = 0; i < 4; i++)
            printf("scratch E%02X enc=%zu dec=%zu\n", lv[i], p_esz(alg(lv[i])),
                   p_dsz(alg(lv[i])));
        /* smoke vectors through E05 */
        uint8_t enc[64], dec[64];
        size_t e;
        e = p_enc(enc, sizeof enc, (uint8_t *)"", 0, NULL, alg(5));
        printf("smoke empty enc=%zu hex=", e);
        for (size_t i = 0; i < e; i++) printf("%02x", enc[i]);
        printf("\n");
        e = p_enc(enc, sizeof enc, (uint8_t *)"A", 1, NULL, alg(5));
        printf("smoke A enc=%zu hex=", e);
        for (size_t i = 0; i < e; i++) printf("%02x", enc[i]);
        printf(" dec=%zu\n",
               p_dec(dec, sizeof dec, enc, e, NULL, alg(5)));
        e = p_enc(enc, sizeof enc, (uint8_t *)"AB", 2, NULL, alg(5));
        printf("smoke AB enc=%zu hex=", e);
        for (size_t i = 0; i < e; i++) printf("%02x", enc[i]);
        printf(" dec=%zu\n",
               p_dec(dec, sizeof dec, enc, e, NULL, alg(5)));
        /* selector acceptance */
        uint8_t in[1024];
        memset(in, 'x', sizeof in);
        for (int s = 0; s <= 0xF; s++) {
            ca_t a = (ca_t)(0xE00 + s);
            size_t r = p_enc(enc, sizeof enc, in, sizeof in, NULL, a);
            printf("sel %03X enc=%zu\n", 0xE00 + s, r);
        }
        return 0;
    }
    if (!strcmp(argv[1], "enc") && argc == 5) {
        size_t n;
        uint8_t *in = slurp(argv[2], &n);
        if (!in) {
            printf("ERROR=slurp\n");
            return 0;
        }
        size_t cap = n + 1024;
        if (cap < 65536) cap = 65536;
        uint8_t *out = malloc(cap);
        size_t e = p_enc(out, cap, in, n, NULL, alg(atoi(argv[4])));
        if (dump(argv[3], out, e) != 0) {
            printf("ERROR=dump\n");
            return 0;
        }
        printf("enc=%zu\n", e);
        free(in);
        free(out);
        return 0;
    }
    if (!strcmp(argv[1], "dec") && argc == 5) {
        size_t n;
        uint8_t *in = slurp(argv[2], &n);
        if (!in) {
            printf("ERROR=slurp\n");
            return 0;
        }
        size_t cap = (size_t)atol(argv[4]);
        if (cap == 0) cap = 1;
        uint8_t *out = malloc(cap);
        size_t d = p_dec(out, cap, in, n, NULL, alg(5));
        if (dump(argv[3], out, d) != 0) {
            printf("ERROR=dump\n");
            return 0;
        }
        printf("dec=%zu\n", d);
        free(in);
        free(out);
        return 0;
    }
    printf("ERROR=usage\n");
    return 0;
}
