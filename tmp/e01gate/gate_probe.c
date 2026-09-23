/* gate_probe.c — e01gate black-box cell probe (own code).
 * dlopen /usr/lib/libcompression.dylib, run one cell: corpus n level.
 * usage: gate_probe <z|r> <n> <level> [id]
 * prints: CELL line + WALK line + HEX line (small only) + MOK.
 * build: xcrun clang -g -O0 -o gate_probe gate_probe.c -ldl
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*sz_fn)(int);

static uint64_t xs = 0x9E3779B97F4A7C15ULL;
static uint64_t xstep(void) {
    xs ^= xs >> 12; xs ^= xs << 25; xs ^= xs >> 27;
    return xs * 0x2545F4914F6CDD1DULL;
}

static uint32_t u32le(uint8_t *p) { return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint32_t u16le(uint8_t *p) { return (uint32_t)p[0]|((uint32_t)p[1]<<8); }
static void gate_ready(void) { /* lldb stop: lib loaded, about to encode */ }

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s <z|r> <n> <level> [id]\n", argv[0]); return 2; }
    char corp = argv[1][0];
    long n = atol(argv[2]);
    int level = atoi(argv[3]);
    const char *id = argc > 4 ? argv[4] : "?";
    if (n < 0 || n > 300000) { fprintf(stderr, "bad n\n"); return 2; }
    int alg = 0xE00 | (level & 0xFF);

    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail: %s\n", dlerror()); return 3; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
    if (!enc || !dec) { fprintf(stderr, "dlsym fail\n"); return 3; }
    gate_ready();

    uint8_t *in = malloc(n > 0 ? (size_t)n : 1);
    size_t encsz = (size_t)n + 1024;
    size_t decsz = (size_t)n + 16;
    uint8_t *eb = malloc(encsz), *db = malloc(decsz > 0 ? decsz : 1);
    if (!in || !eb || !db) { fprintf(stderr, "oom\n"); return 3; }

    if (corp == 'z') memset(in, 0x41, (size_t)n);
    else if (corp == 'r') { xs = 0x9E3779B97F4A7C15ULL; for (long i = 0; i < n; i++) in[i] = (uint8_t)(xstep() & 0xFF); }
    else { fprintf(stderr, "bad corpus\n"); return 2; }

    size_t e = enc(eb, encsz, in, (size_t)n, NULL, alg);
    /* walk */
    char walk[4096]; walk[0] = 0; size_t off = 0;
    long sumD = 0; int nblk = 0; int walkok = 1; int termok = 0;
    if (e > 0) {
        size_t pos = 0;
        while (pos < e) {
            uint8_t tag = eb[pos];
            if (tag == 0xFF) {
                char t[64]; snprintf(t, sizeof t, "[END@%zu]", pos);
                strncat(walk, t, sizeof(walk)-strlen(walk)-1);
                termok = (pos == e - 1);
                pos = e; break;
            } else if (tag == 0x00) {
                if (pos + 5 > e) { walkok = 0; break; }
                uint32_t D = u32le(eb+pos+1);
                char t[128]; snprintf(t, sizeof t, "[R D=%u]", D);
                strncat(walk, t, sizeof(walk)-strlen(walk)-1);
                sumD += D; nblk++; pos += 5 + D;
            } else if (tag == 0x01) {
                if (pos + 9 > e) { walkok = 0; break; }
                uint32_t D = u32le(eb+pos+1);
                uint32_t bo = u16le(eb+pos+5), fo = u16le(eb+pos+7);
                char t[256];
                if (pos + fo + 10 > e) {
                    snprintf(t, sizeof t, "[C D=%u bo=%u fo=%u TRUNC]", D, bo, fo);
                    strncat(walk, t, sizeof(walk)-strlen(walk)-1);
                    walkok = 0; break;
                }
                uint32_t fl = u16le(eb+pos+fo), tc = u16le(eb+pos+fo+2),
                         lc = u16le(eb+pos+fo+4), lic = u16le(eb+pos+fo+6),
                         dc = u16le(eb+pos+fo+8);
                snprintf(t, sizeof t, "[C D=%u bo=%u fo=%u fl=%04x t=%u l=%u li=%u d=%u]", D, bo, fo, fl, tc, lc, lic, dc);
                strncat(walk, t, sizeof(walk)-strlen(walk)-1);
                sumD += D; nblk++; pos += fo + 10;
            } else {
                char t[64]; snprintf(t, sizeof t, "[BADTAG %02x@%zu]", tag, pos);
                strncat(walk, t, sizeof(walk)-strlen(walk)-1);
                walkok = 0; break;
            }
            if (nblk > 64) { walkok = 0; break; }
        }
        if (pos != e) walkok = 0;
    }

    size_t d = 0; int mok = -1;
    if (e > 0) {
        d = dec(db, decsz, eb, e, NULL, alg);
        mok = (d == (size_t)n && (n == 0 || memcmp(in, db, (size_t)n) == 0)) ? 1 : 0;
    }
    printf("CELL id=%s corp=%c n=%ld lvl=%d alg=0x%X enc=%zu dec=%zu mok=%d nblk=%d sumD=%ld walkok=%d termok=%d\n",
           id, corp, n, level, alg, e, d, mok, nblk, sumD, walkok, termok);
    printf("WALK id=%s %s\n", id, e > 0 ? walk : "(no output)");
    if (e > 0 && e <= 80) {
        printf("HEX id=%s ", id);
        for (size_t i = 0; i < e; i++) printf("%02x%s", eb[i], i+1<e?" ":"");
        printf("\n");
    }
    free(in); free(eb); free(db);
    return 0;
}
