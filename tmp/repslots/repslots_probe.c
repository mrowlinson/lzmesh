/* repslots_probe.c — dlopen Apple libcompression, encode/decode files.
 * build: xcrun clang -g -O0 -o repslots_probe repslots_probe.c -ldl
 * usage:
 *   ./repslots_probe encode <algo_hex> <in_path> <out_path>
 *   ./repslots_probe decode <algo_hex> <in_path> <out_path> <dst_capacity>
 *   ./repslots_probe scratch <algo_hex>
 *   ./repslots_probe info
 * reads/writes raw bytes. prints sizes + hex to stdout/stderr.
 * TARGET_DYLIB tried in order: /usr/lib/libcompression.dylib, libcompression.dylib
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);

static void *h = NULL;
static enc_fn p_enc = NULL;
static dec_fn p_dec = NULL;
static sz_fn p_encsz = NULL, p_decsz = NULL;
static char loaded_from[512] = {0};

static int load_lib(void) {
    const char *cands[] = {"/usr/lib/libcompression.dylib", "libcompression.dylib", NULL};
    for (int i = 0; cands[i]; i++) {
        h = dlopen(cands[i], RTLD_NOW);
        if (h) {
            strncpy(loaded_from, cands[i], sizeof(loaded_from)-1);
            break;
        }
    }
    if (!h) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return -1; }
    p_enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    p_dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    p_encsz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    p_decsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!p_enc || !p_dec) { fprintf(stderr, "dlsym fail: %s\n", dlerror()); return -1; }
    return 0;
}

static uint8_t *read_file(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror("fopen in"); return NULL; }
    fseek(f, 0, SEEK_END); long s = ftell(f); fseek(f, 0, SEEK_SET);
    if (s < 0) s = 0;
    uint8_t *b = (uint8_t*)malloc((size_t)s ? (size_t)s : 1);
    if (s && fread(b, 1, (size_t)s, f) != (size_t)s) { perror("fread"); fclose(f); free(b); return NULL; }
    fclose(f); *n = (size_t)s; return b;
}

static int write_file(const char *p, uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror("fopen out"); return -1; }
    if (n && fwrite(b, 1, n, f) != n) { perror("fwrite"); fclose(f); return -1; }
    fclose(f); return 0;
}

static void hexdump(const uint8_t *b, size_t n, size_t maxb) {
    size_t m = n < maxb ? n : maxb;
    for (size_t i = 0; i < m; i++) {
        printf("%02x%s", b[i], (i+1)%16==0 ? "\n" : ((i+1)%4==0 ? "  " : " "));
    }
    if (m % 16) printf("\n");
    if (n > maxb) printf("... (%zu bytes total)\n", n);
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s {encode|decode|scratch|info} ...\n", argv[0]); return 2; }
    if (load_lib() != 0) return 1;
    if (!strcmp(argv[1], "info")) {
        printf("loaded_from=%s\nenc=%p dec=%p encsz=%p decsz=%p\n",
            loaded_from, (void*)p_enc, (void*)p_dec, (void*)p_encsz, (void*)p_decsz);
        int algos[] = {0xE00, 0xE01, 0xE05, 0xE09, 0xE02, 0xE0F};
        for (unsigned i = 0; i < sizeof(algos)/sizeof(algos[0]); i++) {
            size_t e = p_encsz ? p_encsz(algos[i]) : 0;
            size_t d = p_decsz ? p_decsz(algos[i]) : 0;
            printf("algo=0x%X enc_scratch=%zu dec_scratch=%zu\n", algos[i], e, d);
        }
        return 0;
    }
    if (!strcmp(argv[1], "scratch") && argc == 4) {
        int a = (int)strtol(argv[2], NULL, 0);
        /* argv[3] unused, kept for CLI symmetry; scratch needs only algo */
        printf("algo=0x%X enc_scratch=%zu dec_scratch=%zu\n", a,
            p_encsz ? p_encsz(a) : 0, p_decsz ? p_decsz(a) : 0);
        return 0;
    }
    if (!strcmp(argv[1], "encode") && argc == 5) {
        int a = (int)strtol(argv[2], NULL, 0);
        size_t ilen = 0; uint8_t *ib = read_file(argv[3], &ilen);
        if (!ib) return 1;
        size_t ocap = ilen + 1024 + 64;
        if (ocap < 1024) ocap = 1024;
        uint8_t *ob = (uint8_t*)malloc(ocap);
        size_t e = p_enc(ob, ocap, ib, ilen, NULL, a);
        fprintf(stderr, "encode algo=0x%X in=%zu out=%zu loaded=%s\n", a, ilen, e, loaded_from);
        if (e > 0) {
            if (write_file(argv[4], ob, e) != 0) return 1;
            printf("out=%zu\n", e);
            hexdump(ob, e, 256);
        } else {
            printf("out=0 (encode failed/empty)\n");
            /* write empty file for pipeline */
            FILE *f = fopen(argv[4], "wb"); if (f) fclose(f);
        }
        free(ib); free(ob); return 0;
    }
    if (!strcmp(argv[1], "decode") && argc == 6) {
        int a = (int)strtol(argv[2], NULL, 0);
        size_t ilen = 0; uint8_t *ib = read_file(argv[3], &ilen);
        if (!ib) return 1;
        size_t ocap = (size_t)strtoull(argv[5], NULL, 0);
        if (ocap == 0) ocap = 1<<20;
        uint8_t *ob = (uint8_t*)malloc(ocap);
        memset(ob, 0xCC, ocap);
        size_t d = p_dec(ob, ocap, ib, ilen, NULL, a);
        fprintf(stderr, "decode algo=0x%X in=%zu cap=%zu out=%zu loaded=%s\n", a, ilen, ocap, d, loaded_from);
        if (d > 0) {
            size_t w = d <= ocap ? d : ocap;
            if (write_file(argv[4], ob, w) != 0) return 1;
            printf("out=%zu\n", d);
            hexdump(ob, w, 256);
        } else {
            printf("out=0 (decode failed)\n");
            FILE *f = fopen(argv[4], "wb"); if (f) fclose(f);
        }
        free(ib); free(ob); return 0;
    }
    fprintf(stderr, "bad args\n");
    return 2;
}
