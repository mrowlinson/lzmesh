/* gapf4_probe.c — own dlopen harness, Apple libcompression only.
 * Build: xcrun clang -g -O0 -o gapf4_probe gapf4_probe.c -ldl
 * No -lcompression link. dlopen /usr/lib/libcompression.dylib + dlsym.
 * Cmds:
 *   ./gapf4_probe enc <level_hex> <in.bin> <out.lz>   (NULL scratch)
 *   ./gapf4_probe dec <in.lz> <out.bin> <cap>         (decode w/ 0xE05, NULL scratch, cap bytes)
 *   ./gapf4_probe scratch <level_hex>                 (print enc_scratch dec_scratch)
 * Prints: key=value lines to stdout. Exit 0 ok, 2 usage, 3 dlopen/dlsym, 4 io.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*sz_fn)(int);

static uint64_t fnv1a64(const uint8_t *b, size_t n) {
    uint64_t h = 14695981039346656037ULL;
    for (size_t i = 0; i < n; i++) { h ^= b[i]; h *= 1099511628211ULL; }
    return h;
}

static uint8_t *read_all(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END); long s = ftell(f); fseek(f, 0, SEEK_SET);
    if (s < 0) s = 0;
    uint8_t *b = (uint8_t*)malloc((size_t)s ? (size_t)s : 1);
    if (!b) { fclose(f); return NULL; }
    size_t r = s ? fread(b, 1, (size_t)s, f) : 0;
    fclose(f); *n = r; return b;
}
static int write_all(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) return -1;
    if (n && fwrite(b, 1, n, f) != n) { fclose(f); return -1; }
    fclose(f); return 0;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage\n"); return 2; }
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 3; }
    enc_fn E = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn D = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn ES = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    sz_fn DS = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!E || !D || !ES || !DS) { fprintf(stderr, "dlsym fail\n"); return 3; }

    if (!strcmp(argv[1], "scratch") && argc == 3) {
        int lv = (int)strtol(argv[2], 0, 0);
        printf("level=0x%x enc_scratch=%zu dec_scratch=%zu\n", lv, ES(lv), DS(lv));
        return 0;
    }
    if (!strcmp(argv[1], "enc") && argc == 5) {
        int lv = (int)strtol(argv[2], 0, 0);
        size_t in_n = 0; uint8_t *in = read_all(argv[3], &in_n);
        if (!in) return 4;
        size_t cap = in_n + 66560; if (cap < 1048576) cap = 1048576;
        /* cap for 2MB inputs: in_n+66560 covers worst +6 */
        uint8_t *out = (uint8_t*)malloc(cap);
        if (!out) return 4;
        size_t e = E(out, cap, in, in_n, NULL, lv);
        uint64_t f = e ? fnv1a64(out, e) : 0;
        printf("in_n=%zu enc=%zu fnv=%016llx\n", in_n, e, (unsigned long long)f);
        if (e) { if (write_all(argv[4], out, e)) return 4; }
        else { /* write empty on 0? no file */ remove(argv[4]); }
        free(in); free(out); return 0;
    }
    if (!strcmp(argv[1], "dec") && argc == 5) {
        size_t lz_n = 0; uint8_t *lz = read_all(argv[2], &lz_n);
        if (!lz) return 4;
        size_t cap = (size_t)strtoull(argv[4], 0, 0);
        /* argv[3] is out path; cap passed as argv[4]? fix: dec <in.lz> <out.bin> <cap> */
        uint8_t *out = (uint8_t*)malloc(cap ? cap : 1);
        if (!out) return 4;
        memset(out, 0xCC, cap);
        size_t d = D(out, cap, lz, lz_n, NULL, 0xE05);
        uint64_t f = d ? fnv1a64(out, d) : 0;
        printf("lz_n=%zu dec=%zu fnv=%016llx\n", lz_n, d, (unsigned long long)f);
        if (d) { if (write_all(argv[3], out, d)) return 4; }
        free(lz); free(out); return 0;
    }
    fprintf(stderr, "usage\n"); return 2;
}
