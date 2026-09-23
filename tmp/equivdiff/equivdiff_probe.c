/* equivdiff_probe.c — own harness, host macOS, no Apple-derived code.
 * Tests: scratch sizes, selectors, round-trip edges, unaligned, exact-bytes vectors.
 * Build: xcrun clang -g -O0 -o equivdiff_probe equivdiff_probe.c -lcompression
 * Provenance: MEASURED (own runs), APPLE-DOC (compression.h 0xE05, buffer API only).
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static int failures = 0;
static int passes = 0;
#define CHECK(cond, fmt, ...) do { \
    if (cond) { passes++; } else { failures++; \
        printf("FAIL: " fmt "\n", ##__VA_ARGS__); } } while (0)

/* scalar byte-forward copy: reference semantics per 02 S4.4.a (allowed spec lines) */
static void scalar_copy_forward(uint8_t *dst, size_t dist, size_t len) {
    for (size_t i = 0; i < len; i++) dst[i] = dst[i - dist];
}

/* scalar rbit-ctz extra: count of equal low bytes in two 8B LE words */
static int scalar_rbit_extra(uint64_t a, uint64_t b) {
    uint64_t x = a ^ b;
    if (x == 0) return 8; /* equal words: full 8, caller loops */
    int tz = __builtin_ctzll(x);
    return tz >> 3; /* 0..7 */
}

/* round-trip one buffer through live host codec. Returns 1 on exact match. */
static int roundtrip(const uint8_t *in, size_t n, int selector,
                     uint8_t *enc, size_t enc_cap, uint8_t *dec, size_t dec_cap,
                     size_t *out_e, size_t *out_d) {
    size_t e = compression_encode_buffer(enc, enc_cap, in, n, NULL,
                                         (compression_algorithm)selector);
    if (n == 0) {
        /* empty input: expect 1 byte ff per 02 S2.7 */
        if (out_e) *out_e = e;
        if (e != 1) return 0;
        size_t d = compression_decode_buffer(dec, dec_cap, enc, e, NULL,
                                             (compression_algorithm)selector);
        if (out_d) *out_d = d;
        return d == 0;
    }
    if (e == 0) return 0;
    size_t d = compression_decode_buffer(dec, dec_cap, enc, e, NULL,
                                         (compression_algorithm)selector);
    if (out_e) *out_e = e;
    if (out_d) *out_d = d;
    if (d != n) return 0;
    return memcmp(in, dec, n) == 0;
}

int main(void) {
    printf("scratch_dec=%zu scratch_enc=%zu\n",
        compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
        compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    CHECK(compression_decode_scratch_buffer_size(COMPRESSION_LZMESH) == 65536,
          "dec_scratch!=65536");
    CHECK(compression_encode_scratch_buffer_size(COMPRESSION_LZMESH) == 1388428,
          "enc_scratch!=1388428");

    /* selectors 0xE00..0xE0F: which accepted by encode */
    {
        uint8_t in[64], enc[1024], dec[64];
        memset(in, 'A', sizeof in);
        printf("selectors:");
        for (int s = 0xE00; s <= 0xE0F; s++) {
            size_t e = compression_encode_buffer(enc, sizeof enc, in, sizeof in,
                                                 NULL, (compression_algorithm)s);
            if (e) printf(" 0x%X(e=%zu)", s, e);
        }
        printf("\n");
    }

    /* degenerate exact bytes per 02 S2.7 */
    {
        uint8_t enc[64], dec[64];
        size_t e, d;
        { static uint8_t empty_src[1] = {0};
        e = compression_encode_buffer(enc, sizeof enc, empty_src, 0, NULL, COMPRESSION_LZMESH);
        CHECK(e == 1 && enc[0] == 0xFF, "empty->ff got e=%zu b=%02x", e, e?enc[0]:0); }
        const uint8_t a1[] = {'A'};
        e = compression_encode_buffer(enc, sizeof enc, a1, 1, NULL, COMPRESSION_LZMESH);
        CHECK(e == 7 && memcmp(enc, "\x00\x01\x00\x00\x00\x41\xff", 7) == 0,
              "A->7bytes got e=%zu", e);
        d = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH);
        CHECK(d == 1 && dec[0] == 'A', "decode A got d=%zu", d);
        const uint8_t a2[] = {'A','B'};
        e = compression_encode_buffer(enc, sizeof enc, a2, 2, NULL, COMPRESSION_LZMESH);
        CHECK(e == 8 && memcmp(enc, "\x00\x02\x00\x00\x00\x41\x42\xff", 8) == 0,
              "AB->8bytes got e=%zu", e);
    }

    /* worked example S3.13: 'A' x 16777216 -> 27 bytes exact */
    {
        static const uint8_t expect[27] = {
            0x01,0x00,0x00,0x00,0x01,0x10,0x00,0x10,0x00,0x41,0x07,0xff,0xf6,0xff,
            0xff,0x00,0x09,0x00,0x01,0x00,0x05,0x00,0x01,0x00,0x00,0x00,0xff };
        size_t n = 16777216;
        uint8_t *in = malloc(n);
        uint8_t enc[128], *dec = malloc(n);
        if (in && dec) {
            memset(in, 'A', n);
            size_t e = compression_encode_buffer(enc, sizeof enc, in, n, NULL, COMPRESSION_LZMESH);
            CHECK(e == 27 && memcmp(enc, expect, 27) == 0,
                  "run27 got e=%zu match=%d", e, e==27?memcmp(enc,expect,27)==0:-1);
            if (e == 27) {
                size_t d = compression_decode_buffer(dec, n, enc, e, NULL, COMPRESSION_LZMESH);
                CHECK(d == n && memcmp(in, dec, n) == 0, "run27 decode d=%zu", d);
            }
        } else CHECK(0, "run27 malloc fail");
        free(in); free(dec);
    }

    /* scalar rbit model self-test: 64 single-bit diffs */
    {
        for (int k = 0; k < 64; k++) {
            uint64_t a = 0, b = 1ULL << k;
            int ex = scalar_rbit_extra(a, b);
            CHECK(ex == (k >> 3), "rbit k=%d ex=%d want=%d", k, ex, k>>3);
        }
        CHECK(scalar_rbit_extra(0x1122334455667788ULL, 0x1122334455667788ULL) == 8,
              "rbit equal->8");
        /* LE byte-boundary: differ in byte j only -> extra=j */
        for (int j = 0; j < 8; j++) {
            uint64_t a = 0x0102030405060708ULL, b = a ^ (0xFFULL << (j*8));
            CHECK(scalar_rbit_extra(a, b) == j, "rbit byte%d ex", j);
        }
    }

    /* scalar forward-copy self-test vs memmove on overlap */
    {
        for (size_t dist = 1; dist <= 16; dist++) {
            for (size_t len = 1; len <= 48; len++) {
                uint8_t ref[128], tst[128];
                for (int i = 0; i < 32; i++) { ref[i] = tst[i] = (uint8_t)(0x30 + (i % 10)); }
                /* memmove from -dist is overlap-correct forward for dist>0? use manual ref */
                for (size_t i = 0; i < len; i++) ref[32+i] = ref[32+i-dist];
                /* tst: seed same prefix then scalar */
                for (size_t i = 0; i < len; i++) tst[32+i] = 0;
                /* copy prefix */
                memmove(tst, ref, 32);
                scalar_copy_forward(tst+32, dist, len);
                if (memcmp(ref, tst, 32+len) != 0) {
                    CHECK(0, "scalar fwd dist=%zu len=%zu", dist, len);
                    goto done_fwd;
                }
            }
        }
        passes++;
done_fwd:;
    }

    printf("SELFTEST passes=%d failures=%d\n", passes, failures);

    /* edge corpus round-trips (selector 0xE05) */
    {
        const size_t CAP = 4 << 20;
        uint8_t *in = malloc(CAP), *enc = malloc(CAP + 65536), *dec = malloc(CAP + 64);
        size_t e, d;
        int rt_pass = 0, rt_fail = 0;
#define RT(label, buf, len) do { \
    int ok = roundtrip((buf), (len), 0xE05, enc, CAP+65536, dec, CAP+64, &e, &d); \
    if (ok) rt_pass++; else { rt_fail++; printf("RT-FAIL %s len=%zu e=%zu d=%zu\n", label, (size_t)(len), e, d); } \
} while (0)
        /* pure runs */
        for (size_t n = 1; n <= 64; n++) { memset(in, 'A', n); RT("runA", in, n); }
        for (size_t n = 100; n <= 100000; n *= 10) { memset(in, 'B', n); RT("runB", in, n); }
        /* periods 2,3,4,8,16,64 */
        const int periods[] = {2,3,4,8,16,64};
        for (int pi = 0; pi < 6; pi++) {
            int p = periods[pi];
            for (size_t n = 1; n <= 5000; n = n*3+1) {
                for (size_t i = 0; i < n; i++) in[i] = (uint8_t)('a' + (i % p));
                char lb[32]; snprintf(lb, sizeof lb, "per%d", p); RT(lb, in, n);
            }
        }
        /* overlap distances 1..32 x lens */
        for (size_t dist = 1; dist <= 32; dist++) {
            for (size_t len = 2; len <= 128; len += 1) {
                size_t n = dist + len;
                if (n > CAP) continue;
                for (size_t i = 0; i < dist; i++) in[i] = (uint8_t)(0xC0 + (i & 0x3F));
                /* suffix = forward copy from dist (forces match dist,len) */
                for (size_t i = 0; i < len; i++) in[dist+i] = in[i];
                /* sprinkle to avoid collapsing to smaller dist: flip first byte of each 16 after dist? no, keep pure */
                char lb[40]; snprintf(lb, sizeof lb, "ovlp-d%zu-l%zu", dist, len);
                RT(lb, in, n);
                if ((dist + len) % 37 == 0) { /* also with tail byte differing to force tail path */
                    in[n-1] ^= 0x5A;
                    snprintf(lb, sizeof lb, "ovlpT-d%zu-l%zu", dist, len);
                    RT(lb, in, n);
                }
            }
        }
        /* literal-run tails 0..40: distinct bytes then match */
        for (size_t lit = 0; lit <= 40; lit++) {
            for (size_t mlen = 2; mlen <= 40; mlen++) {
                size_t n = lit + 16 + mlen;
                for (size_t i = 0; i < lit + 16; i++) in[i] = (uint8_t)((i * 2654435761u >> 24) | 1);
                for (size_t i = 0; i < mlen; i++) in[lit+16+i] = in[lit+i];
                char lb[48]; snprintf(lb, sizeof lb, "lit%zu-m%zu", lit, mlen);
                RT(lb, in, n);
            }
        }
        /* reversal/bit-edge: 8B words differing at each bit */
        for (int k = 0; k < 64; k++) {
            size_t n = 64;
            memset(in, 0x55, n);
            uint64_t base = 0x0123456789ABCDEFULL;
            memcpy(in+8, &base, 8);
            uint64_t mod = base ^ (1ULL << k);
            memcpy(in+24, &mod, 8);
            /* repeat to force match extension across the differing word */
            memcpy(in+40, in+8, 16);
            char lb[32]; snprintf(lb, sizeof lb, "rbit-k%d", k); RT(lb, in, n);
        }
        /* random alphabets */
        srand(0xE05);
        const int alphas[] = {2,4,8,16,32,64,128,256};
        for (int ai = 0; ai < 8; ai++) {
            for (size_t n = 16; n <= 200000; n *= 7) {
                for (size_t i = 0; i < n; i++) in[i] = (uint8_t)(rand() % alphas[ai]);
                char lb[32]; snprintf(lb, sizeof lb, "rnd-a%d", alphas[ai]); RT(lb, in, n);
            }
        }
        /* small sizes incl threshold region */
        for (size_t n = 0; n <= 40; n++) {
            memset(in, 'Q', n); char lb[32]; snprintf(lb, sizeof lb, "small%zu", n);
            RT(lb, in, n);
        }
        printf("ROUNDTRIP pass=%d fail=%d\n", rt_pass, rt_fail);
        if (rt_fail) failures += rt_fail;
        passes += rt_pass;
        free(in); free(enc); free(dec);
#undef RT
    }

    /* unaligned dst/src edges */
    {
        const size_t N = 131072;
        uint8_t *in0 = malloc(N+64), *enc0 = malloc(N+65536+64), *dec0 = malloc(N+64);
        memset(in0+1, 'x', N);
        for (size_t i = 0; i < N; i += 97) in0[1+i] = (uint8_t)(i & 0xFF);
        int ua_pass = 0, ua_fail = 0;
        const int offs[] = {0,1,2,3,4,5,6,7,8,9,12,15,16,17,24,31,32};
        for (int si = 0; si < 17; si++) for (int di = 0; di < 17; di++) {
            int so = offs[si], eo = offs[(si+di)%17], dob = offs[di];
            /* encode src=in0+so len N-so? keep len fixed 65536 */
            size_t len = 65536;
            uint8_t *src = in0 + so, *enc = enc0 + eo, *dec = dec0 + dob;
            /* fill src deterministically */
            for (size_t i = 0; i < len; i++) src[i] = (uint8_t)((i * 31 + so) & 0xFF);
            /* make compressible: every 512B copy from 128 back */
            for (size_t i = 512; i < len; i += 512)
                for (size_t j = 0; j < 256 && i+j < len; j++) src[i+j] = src[i+j-128];
            size_t e = compression_encode_buffer(enc, N+65536, src, len, NULL, COMPRESSION_LZMESH);
            size_t d = e ? compression_decode_buffer(dec, len+8, enc, e, NULL, COMPRESSION_LZMESH) : 0;
            if (e && d == len && memcmp(src, dec, len) == 0) ua_pass++;
            else { ua_fail++; printf("UNALIGN-FAIL so=%d eo=%d do=%d e=%zu d=%zu\n", so, eo, dob, e, d); }
        }
        printf("UNALIGNED pass=%d fail=%d\n", ua_pass, ua_fail);
        if (ua_fail) failures += ua_fail;
        passes += ua_pass;
        free(in0); free(enc0); free(dec0);
    }

    printf("TOTAL passes=%d failures=%d\n", passes, failures);
    return failures ? 1 : 0;
}
