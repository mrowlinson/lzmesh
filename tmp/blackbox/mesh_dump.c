/* mesh_dump.c — full-hex dumps for key vectors + selector byte-compare.
 * build: xcrun clang -g -O0 -o /Users/mrowlinson/Projects/LZMESH/tmp/re/blackbox/mesh_dump /Users/mrowlinson/Projects/LZMESH/tmp/re/blackbox/mesh_dump.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint8_t in[1 << 16], enc[1 << 18], dec[1 << 16];
static uint8_t sE00[1 << 18], sE01[1 << 18], sE05[1 << 18], sE09[1 << 18];
static void hexfull(const uint8_t *b, size_t n) {
    for (size_t i = 0; i < n; i++) printf("%02x%s", b[i], i + 1 < n ? " " : "");
    printf("\n");
}
static void dump_A(size_t n) {
    memset(in, 'A', n);
    size_t e = compression_encode_buffer(enc, sizeof enc, in, n, NULL, COMPRESSION_LZMESH);
    size_t d = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH);
    int m = (d == n && (n == 0 || memcmp(dec, in, n) == 0));
    printf("A*n=%zu enc=%zu dec=%zu match=%d\n  hex: ", n, e, d, m);
    hexfull(enc, e);
}
int main(void) {
    printf("== full hex degenerate ==\n");
    dump_A(0); dump_A(1); dump_A(2); dump_A(21); dump_A(22); dump_A(23); dump_A(64);
    /* 1-byte 0x00 full */
    { uint8_t b[1] = {0}; size_t e = compression_encode_buffer(enc, sizeof enc, b, 1, NULL, COMPRESSION_LZMESH);
      printf("1x00 enc=%zu hex: ", e); hexfull(enc, e); }
    { uint8_t b[2] = {0x41,0x42}; size_t e = compression_encode_buffer(enc, sizeof enc, b, 2, NULL, COMPRESSION_LZMESH);
      printf("AB enc=%zu hex: ", e); hexfull(enc, e); }
    /* A64k full (27 bytes) */
    { memset(in, 'A', sizeof in);
      size_t e = compression_encode_buffer(enc, sizeof enc, in, sizeof in, NULL, COMPRESSION_LZMESH);
      printf("A64k enc=%zu hex: ", e); hexfull(enc, e); }
    printf("== selector byte-compare pat4k + A4k ==\n");
    {
        static uint8_t inA[4096], inB[4096];
        memset(inA, 'A', sizeof inA);
        for (size_t i = 0; i < sizeof inB; i++) inB[i] = (uint8_t)("ABCDEFGH"[i % 8]);
        size_t e00 = compression_encode_buffer(sE00, sizeof sE00, inB, sizeof inB, NULL, (compression_algorithm)0xE00);
        size_t e01 = compression_encode_buffer(sE01, sizeof sE01, inB, sizeof inB, NULL, (compression_algorithm)0xE01);
        size_t e05 = compression_encode_buffer(sE05, sizeof sE05, inB, sizeof inB, NULL, (compression_algorithm)0xE05);
        size_t e09 = compression_encode_buffer(sE09, sizeof sE09, inB, sizeof inB, NULL, (compression_algorithm)0xE09);
        printf("pat4k e00=%zu e01=%zu e05=%zu e09=%zu\n", e00, e01, e05, e09);
        printf("e01==e05: %d e01==e09: %d e05==e09: %d e00==e01: %d\n",
            (e01==e05 && memcmp(sE01,sE05,e01)==0), (e01==e09 && memcmp(sE01,sE09,e01)==0),
            (e05==e09 && memcmp(sE05,sE09,e05)==0), (e00==e01 && memcmp(sE00,sE01,e00)==0));
        printf("e00 head: "); hexfull(sE00, e00 < 48 ? e00 : 48);
        printf("e01 full(%zu): ", e01); hexfull(sE01, e01);
        printf("e05 full(%zu): ", e05); hexfull(sE05, e05);
        printf("e09 full(%zu): ", e09); hexfull(sE09, e09);
        /* cross-decode matrix: each stream under each live selector */
        int sels[4] = {0xE00,0xE01,0xE05,0xE09};
        uint8_t *bufs[4] = {sE00,sE01,sE05,sE09};
        size_t es[4] = {e00,e01,e05,e09};
        for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) {
            memset(dec, 0xDD, sizeof dec);
            size_t d = compression_decode_buffer(dec, sizeof dec, bufs[i], es[i], NULL, (compression_algorithm)sels[j]);
            int m = (d == sizeof inB && memcmp(dec, inB, d) == 0);
            printf("stream 0x%03X under dec 0x%03X: dec=%zu match=%d\n", sels[i], sels[j], d, m);
        }
        /* A4k byte-compare */
        e00 = compression_encode_buffer(sE00, sizeof sE00, inA, sizeof inA, NULL, (compression_algorithm)0xE00);
        e01 = compression_encode_buffer(sE01, sizeof sE01, inA, sizeof inA, NULL, (compression_algorithm)0xE01);
        e05 = compression_encode_buffer(sE05, sizeof sE05, inA, sizeof inA, NULL, (compression_algorithm)0xE05);
        e09 = compression_encode_buffer(sE09, sizeof sE09, inA, sizeof inA, NULL, (compression_algorithm)0xE09);
        printf("A4k e00=%zu e01=%zu e05=%zu e09=%zu e00==e01==e05==e09: %d\n", e00, e01, e05, e09,
            (e00==e01&&e01==e05&&e05==e09&&memcmp(sE00,sE01,e00)==0&&memcmp(sE00,sE05,e00)==0&&memcmp(sE00,sE09,e00)==0));
        printf("A4k e00 full: "); hexfull(sE00, e00);
        printf("A4k e05 full: "); hexfull(sE05, e05);
    }
    /* dead selectors decode attempt: garbage under dead selector */
    printf("== dead-selector decode ==\n");
    { memset(in, 'A', 100);
      size_t e = compression_encode_buffer(enc, sizeof enc, in, 100, NULL, COMPRESSION_LZMESH);
      for (int sel = 0xE00; sel <= 0xE0F; sel++) {
          memset(dec, 0xDD, sizeof dec);
          size_t d = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, (compression_algorithm)sel);
          printf("E05-stream-100B under dec 0x%03X: dec=%zu\n", sel, d);
      }
    }
    return 0;
}
