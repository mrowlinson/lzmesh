/* levels selector probe — own harness, black-box vs live host codec.
 * Probes 0xE00-0xE0F encode acceptance + scratch sizes + decode acceptance.
 * Build: xcrun clang -O2 -o probe_selectors probe_selectors.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint8_t in[65536], enc[131072], dec[65536];

static void fill_text(uint8_t *b, size_t n) {
    /* deterministic English-ish text */
    static const char *words[] = {
        "the ","quick ","brown ","fox ","jumps ","over ","lazy ","dog ",
        "and ","then ","runs ","through ","forest ","with ","pack ","of ",
        "wolves ","under ","moonlight ","while ","owls ","hoot ","softly ",
        "near ","river ","bank ","where ","fish ","swim ","deep ","below ",
    };
    size_t nw = sizeof(words)/sizeof(words[0]);
    size_t pos = 0, wi = 0;
    while (pos < n) {
        const char *w = words[wi % nw];
        size_t wl = strlen(w);
        /* vary: every 7th word uppercase first letter, every 11th add number */
        for (size_t i = 0; i < wl && pos < n; i++, pos++) {
            char c = w[i];
            if (i == 0 && (wi % 7) == 3 && c >= 'a' && c <= 'z') c -= 32;
            b[pos] = (uint8_t)c;
        }
        if ((wi % 11) == 5 && pos + 3 < n) {
            b[pos++] = '0' + (wi % 10);
            b[pos++] = ' ';
        }
        wi++;
    }
}

int main(void) {
    fill_text(in, sizeof in);
    printf("selector,enc_bytes,enc_nz,dec_scratch,enc_scratch,dec_self_ok,dec_as_e05_ok\n");
    for (int sel = 0xE00; sel <= 0xE0F; sel++) {
        compression_algorithm alg = (compression_algorithm)sel;
        size_t es = 0, ds = 0;
        /* scratch sizes: guard — some selectors may return 0 */
        es = compression_encode_scratch_buffer_size(alg);
        ds = compression_decode_scratch_buffer_size(alg);
        memset(enc, 0xAA, sizeof enc);
        size_t e = compression_encode_buffer(enc, sizeof enc, in, sizeof in, NULL, alg);
        int dec_self_ok = 0, dec_e05_ok = 0;
        size_t d1 = 0, d2 = 0;
        if (e > 0 && e <= sizeof enc) {
            memset(dec, 0, sizeof dec);
            d1 = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, alg);
            dec_self_ok = (d1 == sizeof in && memcmp(dec, in, sizeof in) == 0);
            memset(dec, 0, sizeof dec);
            d2 = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, (compression_algorithm)0xE05);
            dec_e05_ok = (d2 == sizeof in && memcmp(dec, in, sizeof in) == 0);
        }
        printf("0x%03X,%zu,%d,%zu,%zu,%d,%d\n", sel, e, e>0?1:0, ds, es, dec_self_ok, dec_e05_ok);
    }
    /* extra: empty input + tiny input acceptance per selector */
    printf("---empty-input---\n");
    printf("selector,empty_enc\n");
    for (int sel = 0xE00; sel <= 0xE0F; sel++) {
        compression_algorithm alg = (compression_algorithm)sel;
        uint8_t tiny_enc[64];
        memset(tiny_enc, 0xAA, sizeof tiny_enc);
        size_t e = compression_encode_buffer(tiny_enc, sizeof tiny_enc, in, 0, NULL, alg);
        printf("0x%03X,%zu\n", sel, e);
        if (e > 0 && e <= sizeof tiny_enc) {
            printf("  bytes:");
            for (size_t i = 0; i < e; i++) printf(" %02x", tiny_enc[i]);
            printf("\n");
        }
    }
    /* extra: 1-byte input */
    printf("---one-byte-input---\n");
    printf("selector,one_enc\n");
    for (int sel = 0xE00; sel <= 0xE0F; sel++) {
        compression_algorithm alg = (compression_algorithm)sel;
        uint8_t tiny_enc[64];
        memset(tiny_enc, 0xAA, sizeof tiny_enc);
        uint8_t one = 'A';
        size_t e = compression_encode_buffer(tiny_enc, sizeof tiny_enc, &one, 1, NULL, alg);
        printf("0x%03X,%zu\n", sel, e);
        if (e > 0 && e <= sizeof tiny_enc) {
            printf("  bytes:");
            for (size_t i = 0; i < e; i++) printf(" %02x", tiny_enc[i]);
            printf("\n");
        }
    }
    return 0;
}
