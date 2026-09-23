/* g34 — gaph34 forge/decode driver. Apple codec via dlopen ONLY. No -lcompression. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);

static void *h;
static enc_fn E;
static dec_fn D;

static int open_lib(const char *path) {
    h = dlopen(path, RTLD_NOW);
    if (!h) return -1;
    E = (enc_fn)dlsym(h, "compression_encode_buffer");
    D = (dec_fn)dlsym(h, "compression_decode_buffer");
    if (!D || !E) return -2;
    return 0;
}

static uint8_t *readfile(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END);
    long s = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (s < 0) { fclose(f); return NULL; }
    uint8_t *b = malloc((size_t)s + 64);
    if (!b) { fclose(f); return NULL; }
    size_t r = fread(b, 1, (size_t)s, f);
    fclose(f);
    *n = r;
    return b;
}

/* usage: g34 enc <lib> <alghex> <srcfile> <dstfile> */
static int do_enc(char **a) {
    const char *lib = a[0];
    int alg = (int)strtol(a[1], NULL, 0);
    size_t sn = 0, dn = 0;
    uint8_t *s = readfile(a[2], &sn);
    if (!s) { fprintf(stderr, "ERR read src\n"); return 3; }
    size_t cap = sn + 1024 + sn / 100;
    if (cap < 1024) cap = 1024;
    uint8_t *d = malloc(cap + 64);
    if (open_lib(lib) != 0) { fprintf(stderr, "ERR dlopen %s %s\n", lib, dlerror()); return 4; }
    size_t r = E(d, cap, s, sn, NULL, alg);
    FILE *f = fopen(a[3], "wb");
    if (f && r) fwrite(d, 1, r, f);
    if (f) fclose(f);
    printf("enc alg=0x%x src=%zu cap=%zu ret=%zu\n", alg, sn, cap, r);
    /* dump first 32 out bytes hex for log */
    printf("outhex:");
    for (size_t i = 0; i < r && i < 32; i++) printf(" %02x", d[i]);
    printf("\n");
    free(s); free(d);
    return 0;
}

/* usage: g34 dec <lib> <alghex> <dstcap> <srcfile> <dstfile> <scratch:null|aligned|offN> [srcoff] [dstoff] */
static int do_dec(char **a) {
    const char *lib = a[0];
    int alg = (int)strtol(a[1], NULL, 0);
    size_t cap = (size_t)strtoull(a[2], NULL, 0);
    size_t sn = 0;
    uint8_t *s0 = readfile(a[3], &sn);
    if (!s0) { fprintf(stderr, "ERR read src\n"); return 3; }
    long srcoff = a[6] ? strtol(a[6], NULL, 0) : 0;
    long dstoff = a[7] ? strtol(a[7], NULL, 0) : 0;
    uint8_t *sbuf = malloc(sn + 256);
    memset(sbuf, 0, sn + 256);
    long so = srcoff < 0 ? 0 : srcoff;
    memcpy(sbuf + 64 + so, s0, sn);
    const uint8_t *s = sbuf + 64 + srcoff;
    uint8_t *d0 = malloc(cap + 256);
    memset(d0, 0xA5, cap + 256);
    uint8_t *d = d0 + 64 + dstoff;
    size_t effcap = cap; /* caller capacity as passed */
    void *scratch = NULL;
    uint8_t *sc0 = NULL;
    if (strcmp(a[5], "null") == 0) {
        scratch = NULL;
    } else if (strcmp(a[5], "aligned") == 0) {
        sc0 = malloc(65536 + 128);
        memset(sc0, 0x5A, 65536 + 128);
        /* 16-align base+64? just use malloc (16-aligned) */
        scratch = sc0 + 64;
        /* force 16 alignment */
        uintptr_t u = (uintptr_t)scratch;
        u = (u + 15) & ~(uintptr_t)15;
        scratch = (void *)u;
    } else if (strncmp(a[5], "off", 3) == 0) {
        long off = strtol(a[5] + 3, NULL, 0);
        sc0 = malloc(65536 + 256);
        memset(sc0, 0x5A, 65536 + 256);
        uint8_t *base = sc0 + 64;
        uintptr_t u = ((uintptr_t)base + 15) & ~(uintptr_t)15;
        scratch = (void *)(u + off);
    } else { fprintf(stderr, "ERR scratch mode\n"); return 5; }
    if (open_lib(lib) != 0) { fprintf(stderr, "ERR dlopen %s %s\n", lib, dlerror()); return 4; }
    /* poison check values */
    size_t r = D(d, effcap, s, sn, scratch, alg);
    FILE *f = fopen(a[4], "wb");
    size_t w = r <= effcap ? r : effcap;
    if (f && w) fwrite(d, 1, w, f);
    if (f) fclose(f);
    /* fnv1a of returned bytes */
    uint64_t fnv = 1469598103934665603ULL;
    for (size_t i = 0; i < w; i++) { fnv ^= d[i]; fnv *= 1099511628211ULL; }
    printf("dec alg=0x%x src=%zu cap=%zu scratch=%s srcoff=%ld dstoff=%ld ret=%zu fnv=%016llx\n",
           alg, sn, effcap, a[5], srcoff, dstoff, r, (unsigned long long)fnv);
    printf("srchex:");
    for (size_t i = 0; i < sn && i < 48; i++) printf(" %02x", s0[i]);
    if (sn > 48) printf(" ...(+%zu)", sn - 48);
    printf("\n");
    free(s0); free(sbuf); free(d0); free(sc0);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: g34 enc|dec ...\n"); return 1; }
    if (strcmp(argv[1], "enc") == 0) {
        if (argc != 6) { fprintf(stderr, "usage: g34 enc <lib> <alghex> <src> <dst>\n"); return 1; }
        return do_enc(argv + 2);
    }
    if (strcmp(argv[1], "dec") == 0) {
        if (argc < 7) { fprintf(stderr, "usage: g34 dec <lib> <alghex> <cap> <src> <dst> <scratch> [srcoff] [dstoff]\n"); return 1; }
        return do_dec(argv + 2);
    }
    fprintf(stderr, "ERR mode\n");
    return 1;
}
