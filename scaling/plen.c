/* plen.c — census-subset plen+hash dumper (scaling lane, scratch harness).
 * For each file arg x levels {0xE00,0xE01,0xE05,0xE09}: encode with
 * lzmesh_encode_ex(NULL scratch), print TSV: file level plen sha256(out).
 * Mode (ST/MT, knobs) comes from process env; caller labels runs.
 * Build: cc -O2 -std=c11 -I<port/include> -o plen plen.c liblzmesh.a
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <CommonCrypto/CommonDigest.h>
#include "lzmesh.h"

static uint8_t *read_all(const char *path, size_t *len_out)
{
    FILE *f = fopen(path, "rb");
    uint8_t *buf;
    size_t cap = 1u << 16, len = 0, n;
    if (!f) return NULL;
    buf = malloc(cap);
    if (!buf) { fclose(f); return NULL; }
    for (;;) {
        if (len == cap) {
            uint8_t *nb = realloc(buf, cap * 2);
            if (!nb) { free(buf); fclose(f); return NULL; }
            buf = nb; cap *= 2;
        }
        n = fread(buf + len, 1, cap - len, f);
        len += n;
        if (n == 0) break;
    }
    fclose(f);
    *len_out = len;
    return buf;
}

int main(int argc, char **argv)
{
    static const int LEVELS[4] = { 0xE00, 0xE01, 0xE05, 0xE09 };
    int i, li, fails = 0;
    if (argc < 2) { fprintf(stderr, "usage: %s file...\n", argv[0]); return 2; }
    for (i = 1; i < argc; i++) {
        const char *label = strrchr(argv[i], '/');
        size_t n = 0, cap;
        uint8_t *src = read_all(argv[i], &n);
        uint8_t *dst;
        label = label ? label + 1 : argv[i];
        if (!src) { fprintf(stderr, "plen: cannot read %s\n", argv[i]); return 2; }
        cap = n + n / 8 + 4096;
        dst = malloc(cap ? cap : 1);
        if (!dst) { fprintf(stderr, "plen: oom\n"); free(src); return 2; }
        for (li = 0; li < 4; li++) {
            size_t w = lzmesh_encode_ex(dst, cap, src, n, LEVELS[li], NULL, 0, 0);
            unsigned char dig[CC_SHA256_DIGEST_LENGTH];
            char hex[65];
            int k;
            if (w == 0 && n != 0) {
                printf("%s\te%02d\tFAIL0\t-\n", label, LEVELS[li] & 0xFF);
                fails++;
                continue;
            }
            CC_SHA256(dst, (CC_LONG)w, dig);
            for (k = 0; k < 32; k++) sprintf(hex + 2 * k, "%02x", dig[k]);
            printf("%s\te%02d\t%lu\t%s\n", label, LEVELS[li] & 0xFF,
                   (unsigned long)w, hex);
        }
        free(dst);
        free(src);
    }
    return fails ? 1 : 0;
}
