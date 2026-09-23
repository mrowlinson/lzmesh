/* mesh_ext.c — black-box degenerate/threshold/determinism/selector sweep.
 * build: xcrun clang -g -O0 -o /Users/mrowlinson/Projects/LZMESH/tmp/re/blackbox/mesh_ext /Users/mrowlinson/Projects/LZMESH/tmp/re/blackbox/mesh_ext.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static void hex(const uint8_t *b, size_t n, size_t max) {
    size_t m = n < max ? n : max;
    for (size_t i = 0; i < m; i++) printf("%02x%s", b[i], i + 1 < m ? " " : "");
    if (n > max) printf(" ...(+%zu)", n - max);
}

static uint8_t in[1 << 16], enc[1 << 18], dec[1 << 16], enc2[1 << 18];

int main(void) {
    printf("== scratch sizes ==\n");
    printf("dec_scratch(E05)=%zu enc_scratch(E05)=%zu\n",
        compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
        compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));

    /* 1. degenerate: 0,1,2 byte inputs */
    printf("== degenerate ==\n");
    struct { const char *label; uint8_t bytes[4]; size_t n; } cases[] = {
        {"empty", {0}, 0},
        {"1x00", {0x00}, 1},
        {"1x41", {0x41}, 1},
        {"1xFF", {0xFF}, 1},
        {"2x00", {0x00,0x00}, 2},
        {"2x41", {0x41,0x41}, 2},
        {"2xAB", {0x41,0x42}, 2},
        {"3x41", {0x41,0x41,0x41}, 3},
    };
    for (size_t i = 0; i < sizeof cases / sizeof cases[0]; i++) {
        memset(enc, 0xCC, sizeof enc); memset(dec, 0xDD, sizeof dec);
        size_t e = compression_encode_buffer(enc, sizeof enc, cases[i].bytes, cases[i].n, NULL, COMPRESSION_LZMESH);
        size_t d = 0; int match = -1;
        if (e > 0) {
            d = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH);
            match = (d == cases[i].n && (d == 0 || memcmp(dec, cases[i].bytes, d) == 0)) ? 1 : 0;
        }
        printf("in=%s n=%zu enc=%zu dec=%zu match=%d out=", cases[i].label, cases[i].n, e, d, match);
        hex(enc, e, 32); printf("\n");
    }

    /* 2. stored/compressed threshold A*n */
    printf("== threshold A*n n=0..40 ==\n");
    for (size_t n = 0; n <= 40; n++) {
        memset(in, 'A', n);
        memset(enc, 0xCC, sizeof enc);
        size_t e = compression_encode_buffer(enc, sizeof enc, in, n, NULL, COMPRESSION_LZMESH);
        size_t d = 0; int match = -1;
        if (e > 0) { d = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH); match = (d == n && memcmp(dec, in, n) == 0); }
        printf("n=%zu enc=%zu dec=%zu match=%d tag=%02x out=", n, e, d, match, e ? enc[0] : 0x100 & 0);
        hex(enc, e, 16); printf("\n");
    }
    /* wider sweep for block splits */
    printf("== threshold wide ==\n");
    size_t wide[] = {21,22,23,64,255,256,1000,4096,65536};
    for (size_t i = 0; i < sizeof wide / sizeof wide[0]; i++) {
        size_t n = wide[i];
        memset(in, 'A', n > sizeof in ? sizeof in : n);
        size_t nn = n <= sizeof in ? n : sizeof in;
        size_t e = compression_encode_buffer(enc, sizeof enc, in, nn, NULL, COMPRESSION_LZMESH);
        size_t d = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH);
        printf("n=%zu enc=%zu dec=%zu match=%d tag=%02x out=", nn, e, d, (d==nn && memcmp(dec,in,nn)==0), e?enc[0]:0);
        hex(enc, e, 16); printf("\n");
    }

    /* 3. determinism: same input 10x + NULL vs explicit scratch */
    printf("== determinism ==\n");
    {
        /* pseudo-random deterministic pattern */
        uint32_t s = 0x12345678;
        for (size_t i = 0; i < sizeof in; i++) { s = s * 1103515245 + 12345; in[i] = (uint8_t)(s >> 16); }
        size_t e0 = compression_encode_buffer(enc, sizeof enc, in, sizeof in, NULL, COMPRESSION_LZMESH);
        int all_eq = 1;
        for (int k = 1; k < 10; k++) {
            size_t e = compression_encode_buffer(enc2, sizeof enc2, in, sizeof in, NULL, COMPRESSION_LZMESH);
            if (e != e0 || memcmp(enc, enc2, e0) != 0) { all_eq = 0; printf("iter %d MISMATCH e=%zu e0=%zu\n", k, e, e0); }
        }
        printf("rand64k 10x enc=%zu all_equal=%d\n", e0, all_eq);
        /* NULL vs explicit scratch */
        size_t ssz = compression_encode_scratch_buffer_size(COMPRESSION_LZMESH);
        uint8_t *scr = malloc(ssz ? ssz : 1);
        size_t eN = compression_encode_buffer(enc, sizeof enc, in, 4096, NULL, COMPRESSION_LZMESH);
        size_t eS = compression_encode_buffer(enc2, sizeof enc2, in, 4096, scr, COMPRESSION_LZMESH);
        printf("scratch NULL_vs_explicit n=4096 eN=%zu eS=%zu equal=%d ssz=%zu\n",
            eN, eS, (eN == eS && memcmp(enc, enc2, eN) == 0), ssz);
        /* also highly-compressible input determinism */
        memset(in, 'A', sizeof in);
        e0 = compression_encode_buffer(enc, sizeof enc, in, sizeof in, NULL, COMPRESSION_LZMESH);
        all_eq = 1;
        for (int k = 1; k < 10; k++) {
            size_t e = compression_encode_buffer(enc2, sizeof enc2, in, sizeof in, NULL, COMPRESSION_LZMESH);
            if (e != e0 || memcmp(enc, enc2, e0) != 0) all_eq = 0;
        }
        printf("A64k 10x enc=%zu all_equal=%d\n", e0, all_eq);
        free(scr);
    }

    /* 4. R3.38 selector sweep 0xE00-0xE0F */
    printf("== selector sweep 0xE00-0xE0F ==\n");
    {
        /* input A: compressible; input B: mixed pattern */
        static uint8_t inA[4096], inB[4096];
        memset(inA, 'A', sizeof inA);
        for (size_t i = 0; i < sizeof inB; i++) inB[i] = (uint8_t)("ABCDEFGH"[i % 8]);
        const struct { const char *nm; uint8_t *p; size_t n; } ins[] = {
            {"A4k", inA, sizeof inA}, {"pat4k", inB, sizeof inB},
        };
        for (size_t j = 0; j < 2; j++) {
            printf("-- input %s n=%zu --\n", ins[j].nm, ins[j].n);
            for (int sel = 0xE00; sel <= 0xE0F; sel++) {
                memset(enc, 0xCC, sizeof enc); memset(dec, 0xDD, sizeof dec);
                size_t e = compression_encode_buffer(enc, sizeof enc, ins[j].p, ins[j].n, NULL, (compression_algorithm)sel);
                size_t d_same = 0, d_e05 = 0; int m_same = -1, m_e05 = -1;
                if (e > 0) {
                    memset(dec, 0xDD, sizeof dec);
                    d_same = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, (compression_algorithm)sel);
                    m_same = (d_same == ins[j].n && memcmp(dec, ins[j].p, ins[j].n) == 0);
                    memset(dec, 0xDD, sizeof dec);
                    d_e05 = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH);
                    m_e05 = (d_e05 == ins[j].n && memcmp(dec, ins[j].p, ins[j].n) == 0);
                }
                printf("sel=0x%03X enc=%zu dec_same=%zu match_same=%d dec_e05=%zu match_e05=%d",
                    sel, e, d_same, m_same, d_e05, m_e05);
                if (e > 0 && e < 24) { printf(" out="); hex(enc, e, 24); }
                else if (e > 0) { printf(" tag=%02x", enc[0]); }
                printf("\n");
            }
        }
        /* decode-scratch per selector */
        printf("-- scratch per selector --\n");
        for (int sel = 0xE00; sel <= 0xE0F; sel++) {
            printf("sel=0x%03X dec_scratch=%zu enc_scratch=%zu\n", sel,
                compression_decode_scratch_buffer_size((compression_algorithm)sel),
                compression_encode_scratch_buffer_size((compression_algorithm)sel));
        }
    }
    return 0;
}
