/* ffenc.c — freshfrac black-box harness, Apple libcompression only.
 * Build: xcrun clang -g -O0 -o ffenc ffenc.c -lcompression
 * Usage:
 *   ./ffenc <dylib> enc <sel_hex> <in> <out>
 *   ./ffenc <dylib> dec <sel_hex> <in> <out> <dstcap>
 *   ./ffenc <dylib> scratch <sel_hex>
 * dylib: path or bare name tried in order; use "auto" for default chain.
 * All black-box via compression_* only. No static analysis.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *,
                         int);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *,
                         int);
typedef size_t (*sz_fn)(int);

static void *open_lib(const char *want, char *used, size_t ulen) {
    const char *cands[4];
    int n = 0;
    if (want && strcmp(want, "auto") != 0)
        cands[n++] = want;
    cands[n++] = "libcompression.dylib";
    cands[n++] = "/usr/lib/libcompression.dylib";
    cands[n++] = NULL;
    for (int i = 0; i < n; i++) {
        const char *p = cands[i];
        if (!p)
            break;
        void *h = dlopen(p, RTLD_NOW);
        if (h) {
            snprintf(used, ulen, "%s", p);
            return h;
        }
    }
    /* last resort: self (linked -lcompression) */
    void *h = dlopen(NULL, RTLD_NOW);
    if (h) {
        void *s = dlsym(h, "compression_encode_buffer");
        if (s) {
            snprintf(used, ulen, "(self)");
            return h;
        }
    }
    return NULL;
}

static uint8_t *readfile(const char *p, size_t *len) {
    FILE *f = fopen(p, "rb");
    if (!f) {
        perror("fopen in");
        return NULL;
    }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0)
        n = 0;
    uint8_t *b = malloc((size_t)n + 1);
    if (n > 0 && fread(b, 1, (size_t)n, f) != (size_t)n) {
        perror("fread");
        fclose(f);
        free(b);
        return NULL;
    }
    fclose(f);
    *len = (size_t)n;
    return b;
}

static int writefile(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) {
        perror("fopen out");
        return 1;
    }
    if (n > 0 && fwrite(b, 1, n, f) != n) {
        perror("fwrite");
        fclose(f);
        return 1;
    }
    fclose(f);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr,
                "usage: %s <dylib|auto> enc <sel> <in> <out>\n"
                "       %s <dylib|auto> dec <sel> <in> <out> <dstcap>\n"
                "       %s <dylib|auto> scratch <sel>\n",
                argv[0], argv[0], argv[0]);
        return 2;
    }
    char used[256] = {0};
    void *h = open_lib(argv[1], used, sizeof used);
    if (!h) {
        fprintf(stderr, "dlopen fail: %s\n", dlerror());
        return 1;
    }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn esz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    sz_fn dsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!enc || !dec || !esz || !dsz) {
        fprintf(stderr, "dlsym fail enc=%p dec=%p esz=%p dsz=%p\n",
                (void *)enc, (void *)dec, (void *)esz, (void *)dsz);
        return 1;
    }
    const char *cmd = argv[2];
    if (strcmp(cmd, "scratch") == 0) {
        if (argc < 4)
            return 2;
        int sel = (int)strtol(argv[3], NULL, 0);
        size_t e = esz(sel), d = dsz(sel);
        printf("dylib=%s sel=0x%x enc_scratch=%zu dec_scratch=%zu\n", used,
               sel, e, d);
        return 0;
    } else if (strcmp(cmd, "enc") == 0) {
        if (argc < 6)
            return 2;
        int sel = (int)strtol(argv[3], NULL, 0);
        size_t ilen = 0;
        uint8_t *ib = readfile(argv[4], &ilen);
        if (!ib && ilen != 0)
            return 1;
        size_t ocap = ilen + 1024;
        if (ocap < 1024)
            ocap = 1024;
        uint8_t *ob = malloc(ocap);
        size_t o = enc(ob, ocap, ib ? ib : (uint8_t *)"", ilen, NULL, sel);
        printf("dylib=%s sel=0x%x in=%zu out=%zu\n", used, sel, ilen, o);
        if (o > 0) {
            if (writefile(argv[5], ob, o))
                return 1;
        } else {
            /* write empty to mark attempt */
            if (writefile(argv[5], ob, 0))
                return 1;
        }
        free(ib);
        free(ob);
        return 0;
    } else if (strcmp(cmd, "dec") == 0) {
        if (argc < 7)
            return 2;
        int sel = (int)strtol(argv[3], NULL, 0);
        size_t ilen = 0;
        uint8_t *ib = readfile(argv[4], &ilen);
        if (!ib && ilen != 0)
            return 1;
        size_t cap = (size_t)strtoull(argv[6], NULL, 0);
        uint8_t *ob = malloc(cap + 1);
        memset(ob, 0xA5, cap);
        size_t o = dec(ob, cap, ib ? ib : (uint8_t *)"", ilen, NULL, sel);
        printf("dylib=%s sel=0x%x in=%zu cap=%zu out=%zu\n", used, sel,
               ilen, cap, o);
        if (writefile(argv[5], ob, o))
            return 1;
        free(ib);
        free(ob);
        return 0;
    }
    fprintf(stderr, "unknown cmd %s\n", cmd);
    return 2;
}
