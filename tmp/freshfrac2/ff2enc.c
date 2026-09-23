/* ff2enc.c — freshfrac2 black-box CLI harness (own code, clean-room).
 * build: xcrun clang -g -O2 -o ff2enc ff2enc.c -lcompression
 * usage:
 *   ff2enc enc <selhex> <infile> <outfile> [dylib]
 *   ff2enc dec <infile> <outfile> [dylib]
 *   ff2enc scratch <selhex> [dylib]
 * dlopen path optional; default: linked libcompression (host shared cache).
 * reads/writes files only. prints "enc=<n> dec=<n>" etc to stdout.
 */
#include <compression.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*ssz_fn)(compression_algorithm);

static void *H = NULL;
static enc_fn Fenc = compression_encode_buffer;
static dec_fn Fdec = compression_decode_buffer;

static int bind_lib(const char *path) {
    if (!path) return 0;
    H = dlopen(path, RTLD_NOW);
    if (!H) { fprintf(stderr, "dlopen fail %s: %s\n", path, dlerror()); return 1; }
    Fenc = (enc_fn)dlsym(H, "compression_encode_buffer");
    Fdec = (dec_fn)dlsym(H, "compression_decode_buffer");
    if (!Fenc || !Fdec) { fprintf(stderr, "dlsym fail: %s\n", dlerror()); return 1; }
    return 0;
}

static uint8_t *slurp(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror(p); return NULL; }
    fseek(f, 0, SEEK_END); long L = ftell(f); fseek(f, 0, SEEK_SET);
    if (L < 0) L = 0;
    uint8_t *b = malloc((size_t)L + 16);
    if (L > 0 && fread(b, 1, (size_t)L, f) != (size_t)L) { perror("fread"); fclose(f); free(b); return NULL; }
    fclose(f); *n = (size_t)L; return b;
}

static int dump(const char *p, const uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror(p); return 1; }
    if (n > 0 && fwrite(b, 1, n, f) != n) { perror("fwrite"); fclose(f); return 1; }
    fclose(f); return 0;
}

static uint32_t u32le(const uint8_t *p) { return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint16_t u16le(const uint8_t *p) { return (uint16_t)p[0]|((uint16_t)p[1]<<8); }

/* block walk: sum decoded_size; return 0 ok, total in *tot, blocks in *nb */
static int walk(const uint8_t *s, size_t n, size_t *tot, int *nb) {
    size_t pos = 0, sum = 0; int c = 0;
    if (n < 1) return 1;
    for (;;) {
        if (pos >= n) return 1;
        uint8_t t = s[pos];
        if (t == 0xFF) { if (pos != n - 1) { /* trailing bytes: still report */ } *tot = sum; *nb = c; return 0; }
        else if (t == 0x00) {
            if (pos + 5 > n) return 1;
            uint32_t ds = u32le(s + pos + 1);
            sum += ds; pos += 5 + ds; c++;
        } else if (t == 0x01) {
            if (pos + 9 > n) return 1;
            uint32_t ds = u32le(s + pos + 1);
            uint16_t fo = u16le(s + pos + 7);
            sum += ds; pos += (size_t)fo + 10; c++;
        } else return 1;
        if (c > 100000) return 1;
    }
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: ff2enc enc|dec|scratch|walk ...\n"); return 2; }
    if (!strcmp(argv[1], "enc")) {
        if (argc < 5) { fprintf(stderr, "usage: ff2enc enc <selhex> <in> <out> [dylib]\n"); return 2; }
        unsigned sel = (unsigned)strtoul(argv[2], NULL, 0);
        if (bind_lib(argc >= 6 ? argv[5] : NULL)) return 1;
        size_t inlen = 0; uint8_t *in = slurp(argv[3], &inlen);
        if (!in && inlen) return 1;
        size_t cap = inlen + 1024; if (cap < 1024) cap = 1024;
        /* multi-block overhead unbounded; give headroom */
        cap += inlen / 16 + 64;
        uint8_t *out = malloc(cap + 16);
        size_t e = Fenc(out, cap, in ? in : (uint8_t*)"", inlen, NULL, (compression_algorithm)sel);
        if (e > 0 && dump(argv[4], out, e)) return 1;
        size_t tot = 0; int nb = -1;
        if (e > 0) { if (walk(out, e, &tot, &nb)) { tot = 0; nb = -1; } }
        printf("enc=%zu in=%zu sel=0x%x blocks=%d walktot=%zu\n", e, inlen, sel, nb, tot);
        free(in); free(out); return 0;
    } else if (!strcmp(argv[1], "dec")) {
        if (argc < 4) { fprintf(stderr, "usage: ff2enc dec <in> <out> [dylib]\n"); return 2; }
        if (bind_lib(argc >= 5 ? argv[4] : NULL)) return 1;
        size_t inlen = 0; uint8_t *in = slurp(argv[2], &inlen);
        if (!in) return 1;
        size_t tot = 0; int nb = 0;
        size_t cap;
        if (walk(in, inlen, &tot, &nb) == 0 && tot > 0 && tot < (1u<<31)) cap = tot + 16;
        else cap = 64u<<20;
        uint8_t *out = malloc(cap + 16);
        size_t d = Fdec(out, cap, in, inlen, NULL, (compression_algorithm)0xE05);
        if (d > 0 && d <= cap && dump(argv[3], out, d)) return 1;
        printf("dec=%zu walktot=%zu blocks=%d\n", d, tot, nb);
        free(in); free(out); return 0;
    } else if (!strcmp(argv[1], "scratch")) {
        if (argc < 3) { fprintf(stderr, "usage: ff2enc scratch <selhex> [dylib]\n"); return 2; }
        unsigned sel = (unsigned)strtoul(argv[2], NULL, 0);
        ssz_fn Fds = compression_decode_scratch_buffer_size, Fes = compression_encode_scratch_buffer_size;
        if (argc >= 4) {
            H = dlopen(argv[3], RTLD_NOW);
            if (!H) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return 1; }
            Fds = (ssz_fn)dlsym(H, "compression_decode_scratch_buffer_size");
            Fes = (ssz_fn)dlsym(H, "compression_encode_scratch_buffer_size");
        }
        printf("sel=0x%x dec_scratch=%zu enc_scratch=%zu\n", sel, Fds((compression_algorithm)sel), Fes((compression_algorithm)sel));
        return 0;
    } else if (!strcmp(argv[1], "walk")) {
        if (argc < 3) { fprintf(stderr, "usage: ff2enc walk <in>\n"); return 2; }
        size_t inlen = 0; uint8_t *in = slurp(argv[2], &inlen);
        if (!in) return 1;
        size_t pos = 0; int bi = 0;
        while (pos < inlen) {
            uint8_t t = in[pos];
            if (t == 0xFF) { printf("blk end @%zu\n", pos); break; }
            else if (t == 0x00) {
                if (pos + 5 > inlen) { printf("trunc raw hdr\n"); break; }
                uint32_t ds = u32le(in + pos + 1);
                printf("blk%d raw @%zu ds=%u blen=%u\n", bi, pos, ds, 5 + ds);
                pos += 5 + ds; bi++;
            } else if (t == 0x01) {
                if (pos + 9 > inlen) { printf("trunc comp hdr\n"); break; }
                uint32_t ds = u32le(in + pos + 1);
                uint16_t bo = u16le(in + pos + 5), fo = u16le(in + pos + 7);
                size_t fpos = pos + fo;
                char fb[128] = "?";
                if (fpos + 10 <= inlen)
                    snprintf(fb, sizeof fb, "flags=%04x tok=%u len=%u lit=%u dist=%u",
                        u16le(in + fpos), u16le(in + fpos + 2), u16le(in + fpos + 4),
                        u16le(in + fpos + 6), u16le(in + fpos + 8));
                printf("blk%d comp @%zu ds=%u bo=%u fo=%u blen=%u %s\n", bi, pos, ds, bo, fo, fo + 10, fb);
                pos += (size_t)fo + 10; bi++;
            } else { printf("badtag %02x @%zu\n", t, pos); break; }
            if (bi > 100000) break;
        }
        free(in); return 0;
    }
    fprintf(stderr, "unknown cmd %s\n", argv[1]); return 2;
}
