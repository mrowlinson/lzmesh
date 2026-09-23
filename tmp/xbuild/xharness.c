/* xharness.c — own black-box driver. dlopen()s libcompression by EXPLICIT
 * path only; links libSystem alone. Built for iOSSimulator, run under
 * DYLD_ROOT_PATH=<sim RuntimeRoot> so deps resolve inside that runtime.
 * No Apple header, no host cache, no third-party source involved.
 * Usage:
 *   xharness <dylib> scratch <enc|dec> <algohex>
 *   xharness <dylib> enc <algohex> <infile> <cap> <outfile>
 *   xharness <dylib> dec <algohex> <infile> <cap> <outfile>
 * Prints: RESULT ret=<n> out=<bytes-written> sha=<sha256hex of out> ...
 * Exit 0 always on clean call (even codec ret 0); exit 2 on harness error.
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

/* minimal sha256 (own implementation, public-domain style, written fresh) */
typedef struct {
    uint32_t h[8];
    uint8_t buf[64];
    uint64_t len;
    size_t nbuf;
} sha256_t;
#define RR(x, n) (((x) >> (n)) | ((x) << (32 - (n))))
static const uint32_t K[64] = {
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1,
    0x923f82a4, 0xab1c5ed5, 0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3,
    0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174, 0xe49b69c1, 0xefbe4786,
    0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147,
    0x06ca6351, 0x14292967, 0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13,
    0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85, 0xa2bfe8a1, 0xa81a664b,
    0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a,
    0x5b9cca4f, 0x682e6ff3, 0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208,
    0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2};
static void sha_blk(sha256_t *c, const uint8_t *p) {
    uint32_t w[64];
    for (int i = 0; i < 16; i++)
        w[i] =
            ((uint32_t)p[4 * i] << 24) | (p[4 * i + 1] << 16) |
            (p[4 * i + 2] << 8) | p[4 * i + 3];
    for (int i = 16; i < 64; i++) {
        uint32_t s0 = RR(w[i - 15], 7) ^ RR(w[i - 15], 18) ^ (w[i - 15] >> 3);
        uint32_t s1 = RR(w[i - 2], 17) ^ RR(w[i - 2], 19) ^ (w[i - 2] >> 10);
        w[i] = w[i - 16] + s0 + w[i - 7] + s1;
    }
    uint32_t a = c->h[0], b = c->h[1], cc = c->h[2], d = c->h[3], e = c->h[4],
             f = c->h[5], g = c->h[6], h = c->h[7];
    for (int i = 0; i < 64; i++) {
        uint32_t S1 = RR(e, 6) ^ RR(e, 11) ^ RR(e, 25);
        uint32_t ch = (e & f) ^ (~e & g);
        uint32_t t1 = h + S1 + ch + K[i] + w[i];
        uint32_t S0 = RR(a, 2) ^ RR(a, 13) ^ RR(a, 22);
        uint32_t mj = (a & b) ^ (a & cc) ^ (b & cc);
        uint32_t t2 = S0 + mj;
        h = g;
        g = f;
        f = e;
        e = d + t1;
        d = cc;
        cc = b;
        b = a;
        a = t1 + t2;
    }
    c->h[0] += a;
    c->h[1] += b;
    c->h[2] += cc;
    c->h[3] += d;
    c->h[4] += e;
    c->h[5] += f;
    c->h[6] += g;
    c->h[7] += h;
}
static void sha_init(sha256_t *c) {
    static const uint32_t iv[8] = {0x6a09e667, 0xbb67ae85, 0x3c6ef372,
                                   0xa54ff53a, 0x510e527f, 0x9b05688c,
                                   0x1f83d9ab, 0x5be0cd19};
    memcpy(c->h, iv, sizeof iv);
    c->len = 0;
    c->nbuf = 0;
}
static void sha_upd(sha256_t *c, const uint8_t *p, size_t n) {
    c->len += n;
    while (n) {
        size_t t = 64 - c->nbuf;
        if (t > n)
            t = n;
        memcpy(c->buf + c->nbuf, p, t);
        c->nbuf += t;
        p += t;
        n -= t;
        if (c->nbuf == 64) {
            sha_blk(c, c->buf);
            c->nbuf = 0;
        }
    }
}
static void sha_fin(sha256_t *c, uint8_t out[32]) {
    uint64_t bits = c->len * 8;
    uint8_t one = 0x80;
    sha_upd(c, &one, 1);
    uint8_t z = 0;
    while (c->nbuf != 56)
        sha_upd(c, &z, 1);
    uint8_t lb[8];
    for (int i = 0; i < 8; i++)
        lb[i] = (uint8_t)(bits >> (56 - 8 * i));
    /* feed length without re-counting */
    memcpy(c->buf + 56, lb, 8);
    sha_blk(c, c->buf);
    for (int i = 0; i < 8; i++) {
        out[4 * i] = (uint8_t)(c->h[i] >> 24);
        out[4 * i + 1] = (uint8_t)(c->h[i] >> 16);
        out[4 * i + 2] = (uint8_t)(c->h[i] >> 8);
        out[4 * i + 3] = (uint8_t)c->h[i];
    }
}

static uint8_t *slurp(const char *path, size_t *np) {
    FILE *f = fopen(path, "rb");
    if (!f) {
        fprintf(stderr, "HARNESS-ERR open %s\n", path);
        exit(2);
    }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t *b = malloc(n ? (size_t)n : 1);
    if (n && fread(b, 1, (size_t)n, f) != (size_t)n) {
        fprintf(stderr, "HARNESS-ERR read %s\n", path);
        exit(2);
    }
    fclose(f);
    *np = (size_t)n;
    return b;
}

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "usage: xharness <dylib> <cmd> ...\n");
        return 2;
    }
    const char *dylib = argv[1];
    void *h = dlopen(dylib, RTLD_NOW);
    if (!h) {
        fprintf(stderr, "HARNESS-ERR dlopen %s: %s\n", dylib, dlerror());
        return 2;
    }
    char cmd = argv[2][0];
    if (cmd == 's') { /* scratch enc|dec algo */
        int isenc = argv[3][0] == 'e';
        int algo = (int)strtol(argv[4], NULL, 0);
        sz_fn f = (sz_fn)dlsym(h, isenc ? "compression_encode_scratch_buffer_size"
                                        : "compression_decode_scratch_buffer_size");
        if (!f) {
            fprintf(stderr, "HARNESS-ERR dlsym scratch\n");
            return 2;
        }
        printf("RESULT scratch_%s algo=0x%x size=%zu\n", isenc ? "enc" : "dec",
               algo, f(algo));
        return 0;
    }
    /* enc|dec algo infile cap outfile */
    int algo = (int)strtol(argv[3], NULL, 0);
    size_t inlen, cap = (size_t)strtoull(argv[5], NULL, 0);
    uint8_t *in = slurp(argv[4], &inlen);
    /* poison dst with 0xCC to detect write extent */
    uint8_t *dst = malloc(cap ? cap : 1);
    memset(dst, 0xCC, cap ? cap : 1);
    size_t r;
    if (cmd == 'e') {
        enc_fn f = (enc_fn)dlsym(h, "compression_encode_buffer");
        if (!f) {
            fprintf(stderr, "HARNESS-ERR dlsym enc\n");
            return 2;
        }
        r = f(dst, cap, in, inlen, NULL, algo);
    } else {
        dec_fn f = (dec_fn)dlsym(h, "compression_decode_buffer");
        if (!f) {
            fprintf(stderr, "HARNESS-ERR dlsym dec\n");
            return 2;
        }
        r = f(dst, cap, in, inlen, NULL, algo);
    }
    /* write extent: bytes != 0xCC from front? report trailing poison count */
    size_t extent = 0;
    if (cap) {
        extent = cap;
        while (extent && dst[extent - 1] == (uint8_t)0xCC)
            extent--;
    }
    uint8_t dg[32];
    sha256_t sc;
    sha_init(&sc);
    sha_upd(&sc, dst, r <= cap ? r : cap);
    sha_fin(&sc, dg);
    printf("RESULT ret=%zu cap=%zu extent=%zu sha=", r, cap, extent);
    for (int i = 0; i < 32; i++)
        printf("%02x", dg[i]);
    printf(" inlen=%zu\n", inlen);
    if (r && r <= cap) {
        FILE *f = fopen(argv[6], "wb");
        if (!f) {
            fprintf(stderr, "HARNESS-ERR open out\n");
            return 2;
        }
        fwrite(dst, 1, r, f);
        fclose(f);
    }
    return 0;
}
