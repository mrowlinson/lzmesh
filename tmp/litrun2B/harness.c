/* litrun2B harness — black-box Apple decoder only.
 * Usage: ./harness <in.bin> <cap> <out.bin>
 * Prints: ret (decimal) on stdout. Diagnostics on stderr.
 * Decoder: dlopen TARGET_DYLIB if set, else /usr/lib/libcompression.dylib,
 * else linked compression_decode_buffer. Scratch NULL. Alg 0xE05.
 * dst pre-filled 0xCC when cap>0.
 */
#include <compression.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

typedef size_t (*dec_fn_t)(uint8_t *, size_t, const uint8_t *, size_t, void *,
                           compression_algorithm);

static void *try_open(const char *p, dec_fn_t *out) {
    if (!p || !p[0]) return NULL;
    void *h = dlopen(p, RTLD_NOW);
    if (!h) return NULL;
    void *s = dlsym(h, "compression_decode_buffer");
    if (!s) return h; /* opened but no sym; caller keeps handle */
    *out = (dec_fn_t)s;
    return h;
}

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "usage: %s <in.bin> <cap> <out.bin>\n", argv[0]);
        return 2;
    }
    const char *in_path = argv[1];
    size_t cap = (size_t)strtoull(argv[2], NULL, 10);
    const char *out_path = argv[3];

    FILE *f = fopen(in_path, "rb");
    if (!f) { perror("fopen in"); return 2; }
    fseek(f, 0, SEEK_END);
    long in_len = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (in_len < 0) { perror("ftell"); return 2; }
    uint8_t *src = (uint8_t *)malloc((size_t)(in_len ? in_len : 1));
    if (!src) return 2;
    if (in_len && fread(src, 1, (size_t)in_len, f) != (size_t)in_len) {
        perror("fread"); return 2;
    }
    fclose(f);

    dec_fn_t dec = NULL;
    void *h = NULL;
    const char *env = getenv("TARGET_DYLIB");
    const char *used = NULL;
    if (env && env[0]) {
        h = try_open(env, &dec);
        if (h && dec) used = env;
        if (!h) fprintf(stderr, "dlopen TARGET_DYLIB=%s failed: %s\n", env, dlerror());
        if (h && !dec) fprintf(stderr, "dlsym decode in %s failed: %s\n", env, dlerror());
    }
    if (!dec) {
        void *h2 = try_open("/usr/lib/libcompression.dylib", &dec);
        if (h2 && dec) { h = h2; used = "/usr/lib/libcompression.dylib"; }
    }
    if (!dec) {
        void *h3 = try_open("libcompression.dylib", &dec);
        if (h3 && dec) { h = h3; used = "libcompression.dylib"; }
    }
    if (!dec) {
        dec = compression_decode_buffer;
        used = "(linked)";
    }
    fprintf(stderr, "dylib=%s in_len=%ld cap=%zu\n", used ? used : "(?)", in_len, cap);

    uint8_t *dst = NULL;
    if (cap > 0) {
        dst = (uint8_t *)malloc(cap);
        if (!dst) return 2;
        memset(dst, 0xCC, cap);
    }
    size_t ret = dec(dst, cap, src, (size_t)in_len, NULL, COMPRESSION_LZMESH);
    printf("%zu\n", ret);
    fflush(stdout);

    FILE *o = fopen(out_path, "wb");
    if (!o) { perror("fopen out"); return 2; }
    if (ret > 0 && dst && ret <= cap) {
        if (fwrite(dst, 1, ret, o) != ret) { perror("fwrite"); return 2; }
    }
    fclose(o);
    return 0;
}
