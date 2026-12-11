/* SPDX-License-Identifier: 0BSD */
/* test_api_contract.c — public API contract checks.
 *
 * Moved from tests/test_api_contract.c (cctests T3 consolidation;
 * port suite is now the single C gate) and converted to the shared
 * test_harness.h dialect. Written from scratch from
 * port/include/lzmesh.h prose only. Exits nonzero on any FAIL.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "lzmesh.h"
#include "test_harness.h"

/* CHECK(cond, fmt, ...) -> harness t_pass/t_fail under __func__. */
#define CHECK(cond, ...) do { \
    if (cond) { t_pass(__func__); } \
    else { char d_[256]; snprintf(d_, sizeof d_, __VA_ARGS__); \
           t_fail(__func__, d_); } \
} while (0)

static const uint8_t hello[] = "hello lzmesh api contract";
static const int full_levels[] = { 0xE00, 0xE01, 0xE05, 0xE09 };
static const int bare_levels[] = { 0, 1, 5, 9 };
static const int bad_levels[] = { 0xE02, 0xE0A, 0xFFFF, -1, 0x100 };

static void t_scratch_sizes(void) {
    CHECK(lzmesh_decode_scratch_size() > 0, "decode_scratch==0");
    for (size_t i = 0; i < sizeof full_levels / sizeof full_levels[0]; i++)
        CHECK(lzmesh_encode_scratch_size(full_levels[i]) > 0,
              "enc_scratch(0x%X)==0", (unsigned)full_levels[i]);
    for (size_t i = 0; i < sizeof bare_levels / sizeof bare_levels[0]; i++)
        CHECK(lzmesh_encode_scratch_size(bare_levels[i]) == 0,
              "enc_scratch(bare %d)!=0", bare_levels[i]);
    for (size_t i = 0; i < sizeof bad_levels / sizeof bad_levels[0]; i++)
        CHECK(lzmesh_encode_scratch_size(bad_levels[i]) == 0,
              "enc_scratch(0x%X)!=0", (unsigned)bad_levels[i]);
}

static void t_encode_rejects(void) {
    uint8_t dst[1024];
    for (size_t i = 0; i < sizeof bad_levels / sizeof bad_levels[0]; i++) {
        size_t n = lzmesh_encode(dst, sizeof dst, hello, sizeof hello - 1,
                                 NULL, bad_levels[i]);
        CHECK(n == 0, "enc level 0x%X returned %zu", (unsigned)bad_levels[i], n);
    }
    for (size_t i = 0; i < sizeof bare_levels / sizeof bare_levels[0]; i++) {
        size_t n = lzmesh_encode(dst, sizeof dst, hello, sizeof hello - 1,
                                 NULL, bare_levels[i]);
        CHECK(n == 0, "enc bare %d returned %zu", bare_levels[i], n);
    }
    /* undersized destination cannot hold framing -> 0, no crash */
    CHECK(lzmesh_encode(dst, 1, hello, sizeof hello - 1, NULL, 0xE00) == 0,
          "enc tiny-dst nonzero");
}

static void t_framing_walker(void) {
    uint8_t scratchpad[64];
    uint8_t one_ff = 0xFF;
    uint8_t junk[4] = { 0x01, 0x02, 0x03, 0x04 };
    /* empty input: no blocks, no end marker -> 0 */
    CHECK(lzmesh_decoded_size(scratchpad, 0) == 0, "dsz(len0)!=0");
    /* lone end marker / garbage: invalid framing -> 0, decode -> 0 */
    CHECK(lzmesh_decoded_size(&one_ff, 1) == 0, "dsz(1xFF)!=0");
    CHECK(lzmesh_decode(scratchpad, sizeof scratchpad, &one_ff, 1, NULL) == 0,
          "dec(1xFF)!=0");
    CHECK(lzmesh_decoded_size(junk, sizeof junk) == 0, "dsz(junk)!=0");
    CHECK(lzmesh_decode(scratchpad, sizeof scratchpad, junk, sizeof junk, NULL) == 0,
          "dec(junk)!=0");
}

static void t_empty_roundtrip(void) {
    uint8_t enc[64], dec[64];
    uint8_t one = 0;
    for (size_t i = 0; i < sizeof full_levels / sizeof full_levels[0]; i++) {
        int lv = full_levels[i];
        size_t n = lzmesh_encode(enc, sizeof enc, &one, 0, NULL, lv);
        CHECK(n > 0 && n < sizeof enc, "enc empty lv=0x%X n=%zu", (unsigned)lv, n);
        if (!n) continue;
        CHECK(lzmesh_decoded_size(enc, n) == 0, "dsz(empty,0x%X)!=0", (unsigned)lv);
        CHECK(lzmesh_decode(dec, sizeof dec, enc, n, NULL) == 0,
              "dec(empty,0x%X)!=0", (unsigned)lv);
    }
}

int main(void) {
    t_scratch_sizes();
    t_encode_rejects();
    t_framing_walker();
    t_empty_roundtrip();
    printf("api_contract: %d pass %d fail\n", g_pass, g_fail);
    return g_fail ? 1 : 0;
}
