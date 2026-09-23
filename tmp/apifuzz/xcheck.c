/* xcheck.c — validate Apple oracle candidate ids vs port (black-box).
 * Links port liblzmesh.a + dlopen Apple libcompression (public API only).
 * Compares encode bytes + cross-decode both directions. */
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <stddef.h>
#include "lzmesh.h"

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t,
                         void *, int);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t,
                         void *, int);
typedef size_t (*ssz_fn)(int);

static enc_fn AE;
static dec_fn AD;
static ssz_fn AEE, ADD;

static uint64_t rng_state = 0x123456789abcdefULL;
static uint8_t rnd(void) {
    rng_state = rng_state * 6364136223846793005ULL + 1442695040888963407ULL;
    return (uint8_t)(rng_state >> 33);
}

static void fill_pat(uint8_t *b, size_t n, int kind) {
    if (kind == 0)
        for (size_t i = 0; i < n; i++) b[i] = (uint8_t)(0x41 + (i % 26));
    else if (kind == 1)
        for (size_t i = 0; i < n; i++) b[i] = rnd();
    else
        memset(b, 0, n);
}

static int bytes_eq(const uint8_t *a, const uint8_t *b, size_t n) {
    return memcmp(a, b, n) == 0;
}

int main(void) {
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) {
        fprintf(stderr, "no apple lib\n");
        return 1;
    }
    AE = (enc_fn)dlsym(h, "compression_encode_buffer");
    AD = (dec_fn)dlsym(h, "compression_decode_buffer");
    AEE = (ssz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    ADD = (ssz_fn)dlsym(h, "compression_decode_scratch_buffer_size");

    static const int levels[4] = {0, 1, 5, 9};
    static const int algs[4] = {0xe00, 0xe01, 0xe05, 0xe09};
    static uint8_t src[70000], pdst[90000], adst[90000];
    static uint8_t pback[90000], aback[90000];
    static uint8_t psc[16 << 20], asc[16 << 20], pds[1 << 20], ads[1 << 20];

    printf("port dec_scratch=%zu (expect 65536)\n",
           lzmesh_decode_scratch_size());
    for (int li = 0; li < 4; li++)
        printf("level %d: port enc_scratch=%zu apple enc_scratch=%zu %s\n",
               levels[li], lzmesh_encode_scratch_size(levels[li]),
               AEE(algs[li]),
               lzmesh_encode_scratch_size(levels[li]) == AEE(algs[li])
                   ? "MATCH"
                   : "DIFF");

    static const size_t lens[6] = {0, 1, 7, 32, 1024, 65536};
    int enc_match = 0, enc_diff = 0, cross_ok = 0, cross_fail = 0;
    for (int li = 0; li < 4; li++) {
        for (int k = 0; k < 3; k++) {
            for (size_t t = 0; t < 6; t++) {
                size_t n = lens[t];
                fill_pat(src, n, k);
                size_t pn = lzmesh_encode(pdst, sizeof pdst, src, n,
                                          psc, levels[li]);
                size_t an = AE(adst, sizeof adst, src, n, asc, algs[li]);
                int same = (pn == an) && (pn == 0 || bytes_eq(pdst, adst, pn));
                if (same)
                    enc_match++;
                else {
                    enc_diff++;
                    printf("ENC-DIFF lvl=%d kind=%d len=%zu port=%zu apple=%zu\n",
                           levels[li], k, n, pn, an);
                }
                /* cross: port decodes apple stream */
                if (an) {
                    size_t m1 = lzmesh_decode(pback, sizeof pback, adst, an, pds);
                    size_t w1 = lzmesh_decoded_size(adst, an);
                    if (m1 == n && w1 == n && bytes_eq(pback, src, n))
                        cross_ok++;
                    else {
                        cross_fail++;
                        printf("P-DEC-A lvl=%d kind=%d len=%zu got=%zu walker=%zu\n",
                               levels[li], k, n, m1, w1);
                    }
                    size_t m2 = AD(aback, sizeof aback, pdst, pn, ads, algs[li]);
                    if (m2 == n && bytes_eq(aback, src, n))
                        cross_ok++;
                    else {
                        cross_fail++;
                        printf("A-DEC-P lvl=%d kind=%d len=%zu got=%zu (pn=%zu)\n",
                               levels[li], k, n, m2, pn);
                    }
                }
            }
        }
    }
    printf("enc_match=%d enc_diff=%d cross_ok=%d cross_fail=%d\n", enc_match,
           enc_diff, cross_ok, cross_fail);
    return 0;
}
