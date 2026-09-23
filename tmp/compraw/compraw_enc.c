/* compraw_enc.c — black-box LZMESH encode + block-walk probe.
 * Build: xcrun clang -g -O0 -o compraw_enc compraw_enc.c -ldl
 * Usage: ./compraw_enc <sel: e00|e01|e05|e09|0|1|5|9> <infile> <outfile>
 * Resolves compression_encode_buffer ONLY via dlopen(TARGET_DYLIB)+dlsym.
 * TARGET_DYLIB env override; else tries install-name then basename (dyld cache).
 * Prints: dylib, scratch sizes, enc/dec sizes, block walk.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);

static uint32_t u32le(const uint8_t *p) { return (uint32_t)p[0] | ((uint32_t)p[1]<<8) | ((uint32_t)p[2]<<16) | ((uint32_t)p[3]<<24); }
static uint16_t u16le(const uint8_t *p) { return (uint16_t)p[0] | ((uint16_t)p[1]<<8); }

static int parse_sel(const char *s, compression_algorithm *out) {
    unsigned v = 0;
    if (!strcmp(s,"0")) v = 0xE00;
    else if (!strcmp(s,"1")) v = 0xE01;
    else if (!strcmp(s,"5")) v = 0xE05;
    else if (!strcmp(s,"9")) v = 0xE09;
    else if (sscanf(s, "%x", &v) == 1) { /* hex like e05 */ }
    else return -1;
    *out = (compression_algorithm)v;
    return 0;
}

static uint8_t *read_file(const char *path, size_t *len_out) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror("fopen in"); return NULL; }
    fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t *b = malloc((size_t)n > 0 ? (size_t)n : 1);
    if (!b) { fclose(f); return NULL; }
    size_t r = n ? fread(b, 1, (size_t)n, f) : 0;
    fclose(f);
    *len_out = r;
    return b;
}

int main(int argc, char **argv) {
    if (argc != 4) { fprintf(stderr, "usage: %s <sel> <in> <out>\n", argv[0]); return 2; }
    compression_algorithm algo;
    if (parse_sel(argv[1], &algo) != 0) { fprintf(stderr, "bad sel %s\n", argv[1]); return 2; }

    const char *env = getenv("TARGET_DYLIB");
    const char *cands[4]; int nc = 0;
    if (env && env[0]) cands[nc++] = env;
    cands[nc++] = "/usr/lib/libcompression.dylib";
    cands[nc++] = "libcompression.dylib";
    cands[nc++] = NULL; /* dlopen(NULL) = self namespace fallback */

    void *h = NULL; const char *used = NULL;
    char selfname[] = "(self/RTLD_DEFAULT)";
    for (int i = 0; i < nc; i++) {
        h = dlopen(cands[i], RTLD_LAZY);
        if (h) { used = cands[i] ? cands[i] : selfname; break; }
    }
    if (!h) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return 3; }

    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    sz_fn dec_sz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    sz_fn enc_sz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    if (!enc || !dec) { fprintf(stderr, "dlsym fail enc=%p dec=%p: %s\n", (void*)enc, (void*)dec, dlerror()); return 3; }

    size_t in_len = 0;
    uint8_t *in = read_file(argv[2], &in_len);
    if (!in) return 3;
    size_t cap = in_len + 65536 + 64;
    uint8_t *encb = malloc(cap);
    uint8_t *decb = malloc(in_len > 0 ? in_len : 1);
    if (!encb || !decb) { fprintf(stderr, "oom\n"); return 3; }

    size_t e = enc(encb, cap, in, in_len, NULL, algo);
    printf("dylib=%s sel=0x%x in=%zu enc=%zu", used, algo, in_len, e);
    if (dec_sz) printf(" dec_scratch=%zu", dec_sz(algo));
    if (enc_sz) printf(" enc_scratch=%zu", enc_sz(algo));
    printf("\n");
    if (e == 0) { printf("ENCODE_ZERO\n"); return 0; }

    FILE *fo = fopen(argv[3], "wb");
    if (fo) { fwrite(encb, 1, e, fo); fclose(fo); }
    else perror("fopen out");

    /* decode verify */
    size_t d = 0;
    if (in_len > 0) d = dec(decb, in_len, encb, e, NULL, algo);
    else d = dec(decb, 0, encb, e, NULL, algo);
    int match = (d == in_len) && (in_len == 0 || memcmp(in, decb, in_len) == 0);
    printf("dec=%zu match=%d\n", d, match);

    /* block walk per container grammar: 00->5+u32, 01->fo+10, FF end */
    size_t pos = 0; int bi = 0; size_t sum_ds = 0;
    char tags[1024]; int ti = 0;
    while (pos < e && bi < 1000) {
        uint8_t tag = encb[pos];
        if (tag == 0xFF) {
            printf("blk%d off=%zu tag=ff END trailing=%zu\n", bi, pos, e - pos - 1);
            if (ti < (int)sizeof(tags)-4) tags[ti++] = 'E';
            pos++; bi++; break;
        } else if (tag == 0x00) {
            if (pos + 5 > e) { printf("blk%d off=%zu tag=00 TRUNC-hdr\n", bi, pos); break; }
            uint32_t ds = u32le(encb + pos + 1);
            printf("blk%d off=%zu tag=00 raw ds=%u blen=%u\n", bi, pos, ds, ds + 5);
            if (ti < (int)sizeof(tags)-4) tags[ti++] = 'R';
            sum_ds += ds;
            pos += 5 + ds; bi++;
        } else if (tag == 0x01) {
            if (pos + 9 > e) { printf("blk%d off=%zu tag=01 TRUNC-hdr\n", bi, pos); break; }
            uint32_t ds = u32le(encb + pos + 1);
            uint16_t bo = u16le(encb + pos + 5);
            uint16_t fo = u16le(encb + pos + 7);
            printf("blk%d off=%zu tag=01 comp ds=%u bo=%u fo=%u blen=%u\n", bi, pos, ds, bo, fo, fo + 10);
            if (ti < (int)sizeof(tags)-4) tags[ti++] = 'C';
            sum_ds += ds;
            /* footer peek if in range */
            if (pos + fo + 10 <= e) {
                const uint8_t *f = encb + pos + fo;
                printf("  footer flags=0x%04x tok=%u len=%u lit=%u dist=%u\n",
                    u16le(f), u16le(f+2), u16le(f+4), u16le(f+6), u16le(f+8));
            }
            pos += fo + 10; bi++;
        } else {
            printf("blk%d off=%zu tag=%02x BADTAG\n", bi, pos, tag);
            break;
        }
    }
    tags[ti] = 0;
    printf("walk blocks=%d tags=%s sum_ds=%zu in=%zu exact=%d endpos=%zu enclen=%zu\n",
        bi, tags, sum_ds, in_len, (sum_ds == in_len && pos == e) ? 1 : 0, pos, e);
    free(in); free(encb); free(decb);
    return 0;
}
