/* am3_harness.c — clean-room black-box CLI for Apple libcompression.
 * Built locally in tmp/am3contested/. Uses ONLY public buffer API:
 * compression_encode_buffer / compression_decode_buffer / scratch sizes.
 * Resolves via dlopen(TARGET_DYLIB) to record provenance; falls back to
 * linked symbols if dlopen path fails (cache-only lib).
 * Build: xcrun clang -g -O2 -o am3_harness am3_harness.c -lcompression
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

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);

static enc_fn p_enc = NULL;
static dec_fn p_dec = NULL;
static sz_fn p_enc_sz = NULL, p_dec_sz = NULL;
static const char *loaded_via = "?";
static void *handle = NULL;

static int resolve(const char *dylib_path) {
    /* Try explicit dlopen first (records TARGET_DYLIB provenance). */
    const char *cands[4];
    int n = 0;
    if (dylib_path && dylib_path[0]) cands[n++] = dylib_path;
    cands[n++] = "/usr/lib/libcompression.dylib";
    cands[n++] = "libcompression.dylib";
    cands[n++] = NULL; /* RTLD_DEFAULT fallback */
    for (int i = 0; i < n; i++) {
        void *h = NULL;
        if (cands[i] == NULL) {
            h = RTLD_DEFAULT;
        } else {
            h = dlopen(cands[i], RTLD_NOW);
            if (!h) continue;
        }
        enc_fn e = (enc_fn)dlsym(h, "compression_encode_buffer");
        dec_fn d = (dec_fn)dlsym(h, "compression_decode_buffer");
        sz_fn es = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
        sz_fn ds = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
        if (e && d && es && ds) {
            p_enc = e; p_dec = d; p_enc_sz = es; p_dec_sz = ds;
            handle = h;
            loaded_via = cands[i] ? cands[i] : "(RTLD_DEFAULT linked)";
            return 0;
        }
        if (h && h != RTLD_DEFAULT) dlclose(h);
    }
    return -1;
}

static uint8_t *read_file(const char *path, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror(path); return NULL; }
    fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t *b = (uint8_t *)malloc((size_t)n ? (size_t)n : 1);
    if (n > 0 && fread(b, 1, (size_t)n, f) != (size_t)n) { perror("fread"); fclose(f); free(b); return NULL; }
    fclose(f);
    *out_n = (size_t)n;
    return b;
}

static int write_file(const char *path, const uint8_t *b, size_t n) {
    FILE *f = fopen(path, "wb");
    if (!f) { perror(path); return -1; }
    if (n > 0 && fwrite(b, 1, n, f) != n) { perror("fwrite"); fclose(f); return -1; }
    fclose(f);
    return 0;
}

static void hexdump(const uint8_t *b, size_t n, size_t maxb) {
    size_t m = n < maxb ? n : maxb;
    for (size_t i = 0; i < m; i++) {
        printf("%02x%s", b[i], (i + 1 < m) ? " " : "");
        if ((i + 1) % 32 == 0 && i + 1 < m) printf("\n");
    }
    if (n > m) printf(" ...(+%zu)", n - m);
    printf("\n");
}

static void usage(const char *a0) {
    fprintf(stderr,
        "usage:\n"
        "  %s info [dylib_path]\n"
        "  %s selectors [dylib_path]\n"
        "  %s encode <algo_hex> <in> <out> [dylib_path]\n"
        "  %s decode <algo_hex> <in> <out> <dst_cap> [dylib_path]\n"
        "  %s roundtrip <algo_hex> <in> [dylib_path]\n",
        a0, a0, a0, a0, a0);
}

int main(int argc, char **argv) {
    if (argc < 2) { usage(argv[0]); return 2; }
    const char *cmd = argv[1];

    if (!strcmp(cmd, "info")) {
        const char *dp = argc > 2 ? argv[2] : NULL;
        if (resolve(dp)) { fprintf(stderr, "resolve FAILED\n"); return 1; }
        printf("loaded_via=%s handle=%p\n", loaded_via, handle);
        printf("enc=%p dec=%p enc_sz=%p dec_sz=%p\n", (void*)p_enc, (void*)p_dec, (void*)p_enc_sz, (void*)p_dec_sz);
        int algos[] = {0xE00, 0xE01, 0xE05, 0xE09, 0xE05};
        for (int i = 0; i < 5; i++) {
            compression_algorithm a = (compression_algorithm)algos[i];
            printf("algo=0x%X enc_scratch=%zu dec_scratch=%zu\n", algos[i], p_enc_sz(a), p_dec_sz(a));
        }
        return 0;
    }
    if (!strcmp(cmd, "selectors")) {
        const char *dp = argc > 2 ? argv[2] : NULL;
        if (resolve(dp)) { fprintf(stderr, "resolve FAILED\n"); return 1; }
        printf("loaded_via=%s\n", loaded_via);
        uint8_t in[256]; for (int i = 0; i < 256; i++) in[i] = (uint8_t)(i * 31 + 7);
        uint8_t enc[4096], dec[256];
        for (int a = 0xE00; a <= 0xE0F; a++) {
            size_t e = p_enc(enc, sizeof enc, in, sizeof in, NULL, (compression_algorithm)a);
            size_t d = 0;
            int match = 0;
            if (e > 0) {
                d = p_dec(dec, sizeof dec, enc, e, NULL, (compression_algorithm)0xE05);
                match = (d == sizeof in && !memcmp(in, dec, sizeof in));
            }
            printf("enc_algo=0x%X enc_bytes=%zu dec_under_E05=%zu match=%d\n", a, e, d, match);
        }
        return 0;
    }
    if (!strcmp(cmd, "encode")) {
        if (argc < 5) { usage(argv[0]); return 2; }
        unsigned algo; sscanf(argv[2], "%x", &algo);
        const char *dp = argc > 5 ? argv[5] : NULL;
        if (resolve(dp)) { fprintf(stderr, "resolve FAILED\n"); return 1; }
        size_t in_n; uint8_t *in = read_file(argv[3], &in_n);
        if (!in) return 1;
        size_t cap = in_n + 1024; if (cap < 1024) cap = 1024;
        /* worst-case +6 per spec S2.7, but give margin */
        uint8_t *out = (uint8_t *)malloc(cap);
        size_t e = p_enc(out, cap, in, in_n, NULL, (compression_algorithm)algo);
        printf("in=%zu enc=%zu loaded_via=%s\n", in_n, e, loaded_via);
        if (e > 0) { hexdump(out, e, 128); if (write_file(argv[4], out, e)) return 1; }
        else printf("encode returned 0\n");
        free(in); free(out);
        return 0;
    }
    if (!strcmp(cmd, "decode")) {
        if (argc < 6) { usage(argv[0]); return 2; }
        unsigned algo; sscanf(argv[2], "%x", &algo);
        size_t cap = (size_t)strtoull(argv[5], NULL, 10);
        const char *dp = argc > 6 ? argv[6] : NULL;
        if (resolve(dp)) { fprintf(stderr, "resolve FAILED\n"); return 1; }
        size_t in_n; uint8_t *in = read_file(argv[3], &in_n);
        if (!in) return 1;
        uint8_t *out = (uint8_t *)malloc(cap ? cap : 1);
        memset(out, 0xCC, cap ? cap : 1);
        size_t d = p_dec(out, cap, in, in_n, NULL, (compression_algorithm)algo);
        printf("enc=%zu cap=%zu dec=%zu loaded_via=%s\n", in_n, cap, d, loaded_via);
        if (d > 0) { hexdump(out, d, 128); if (write_file(argv[4], out, d)) return 1; }
        else printf("decode returned 0 (REJECT)\n");
        free(in); free(out);
        return 0;
    }
    if (!strcmp(cmd, "roundtrip")) {
        if (argc < 4) { usage(argv[0]); return 2; }
        unsigned algo; sscanf(argv[2], "%x", &algo);
        const char *dp = argc > 4 ? argv[4] : NULL;
        if (resolve(dp)) { fprintf(stderr, "resolve FAILED\n"); return 1; }
        size_t in_n; uint8_t *in = read_file(argv[3], &in_n);
        if (!in) return 1;
        size_t ecap = in_n + 1024; if (ecap < 1024) ecap = 1024;
        uint8_t *enc = (uint8_t *)malloc(ecap);
        size_t e = p_enc(enc, ecap, in, in_n, NULL, (compression_algorithm)algo);
        size_t d = 0; int match = 0;
        uint8_t *dec = NULL;
        if (e > 0) {
            dec = (uint8_t *)malloc(in_n ? in_n : 1);
            d = p_dec(dec, in_n, enc, e, NULL, (compression_algorithm)0xE05);
            match = (d == in_n && (in_n == 0 || !memcmp(in, dec, in_n)));
        }
        printf("in=%zu enc=%zu dec=%zu match=%d loaded_via=%s\n", in_n, e, d, match, loaded_via);
        if (e > 0) { printf("enc_hex: "); hexdump(enc, e, 128); }
        free(in); free(enc); if (dec) free(dec);
        return (e > 0 && match) ? 0 : 3;
    }
    usage(argv[0]);
    return 2;
}
