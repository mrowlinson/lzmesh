/* len_probe.c — own black-box probe for scratch-lengths isolation.
 * Build: xcrun clang -g -O0 -o len_probe len_probe.c -lcompression
 * Usage: ./len_probe alpha2|alpha4|alpha16|text
 * Method (re-derived from 03 S7.3/S7.6): 64KiB input per corpus, encode via
 * COMPRESSION_LZMESH, decode with explicit 64KiB scratch pre-poisoned 0xA5.
 * lldb drives pre/post dumps off x4 (scratch) at decode entry / first output.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

#define IN_SIZE (64u * 1024u)
#define ENC_SIZE (IN_SIZE + 4096u)

static uint8_t g_in[IN_SIZE];
static uint8_t g_enc[ENC_SIZE];
static uint8_t g_dec[IN_SIZE];
static uint8_t g_scratch[65536];

static uint32_t g_state;

static uint32_t next_rand(void) {
    /* LCG, own deterministic PRNG */
    g_state = g_state * 1103515245u + 12345u;
    return (g_state >> 16) & 0x7FFFu;
}

static void gen_alpha(int bits, uint8_t base) {
    unsigned i;
    for (i = 0; i < IN_SIZE; i++)
        g_in[i] = (uint8_t)(base + (next_rand() & ((1u << bits) - 1u)));
}

static const char kText[] =
    "The quick brown fox jumps over the lazy dog. Pack my box with five dozen "
    "liquor jugs! How vexingly quick daft zebras jump. Bright vixens jump; dozy "
    "fowl quack. Jackdaws love my big sphinx of quartz. The five boxing wizards "
    "jump quickly. Sphinx of black quartz, judge my vow. Amazingly few discotheques "
    "provide jukeboxes. Heavy boxes perform quick waltzes and jigs. Weave a circle "
    "round him thrice and close your eyes with holy dread. ";

static void gen_text(void) {
    size_t tl = strlen(kText);
    size_t i;
    for (i = 0; i < IN_SIZE; i++)
        g_in[i] = (uint8_t)kText[i % tl];
}

int main(int argc, char **argv) {
    const char *corpus;
    size_t e, d;
    int i, distinct = 0;
    int seen[256];

    if (argc != 2) {
        fprintf(stderr, "usage: %s alpha2|alpha4|alpha16|text\n", argv[0]);
        return 2;
    }
    corpus = argv[1];
    g_state = 0x12345678u;
    if (!strcmp(corpus, "alpha2")) {
        gen_alpha(1, 0x41);
    } else if (!strcmp(corpus, "alpha4")) {
        gen_alpha(2, 0x41);
    } else if (!strcmp(corpus, "alpha16")) {
        gen_alpha(4, 0x40);
    } else if (!strcmp(corpus, "text")) {
        gen_text();
    } else {
        fprintf(stderr, "unknown corpus %s\n", corpus);
        return 2;
    }

    memset(seen, 0, sizeof seen);
    for (i = 0; i < (int)IN_SIZE; i++)
        seen[g_in[i]] = 1;
    for (i = 0; i < 256; i++)
        distinct += seen[i] ? 1 : 0;

    e = compression_encode_buffer(g_enc, sizeof g_enc, g_in, sizeof g_in,
                                  NULL, COMPRESSION_LZMESH);
    if (e == 0) {
        fprintf(stderr, "%s: encode failed\n", corpus);
        return 1;
    }

    memset(g_scratch, 0xA5, sizeof g_scratch);
    memset(g_dec, 0, sizeof g_dec);
    d = compression_decode_buffer(g_dec, sizeof g_dec, g_enc, e,
                                  g_scratch, COMPRESSION_LZMESH);

    fprintf(stderr,
            "corpus=%s in=%zu enc=%zu dec=%zu match=%d distinct=%d "
            "dec_scratch=%zu enc_scratch=%zu\n",
            corpus, sizeof g_in, e, d,
            (d == sizeof g_in && memcmp(g_in, g_dec, sizeof g_in) == 0),
            distinct,
            compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
            compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    return 0;
}
