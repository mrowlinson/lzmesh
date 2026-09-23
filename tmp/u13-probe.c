/* u13 probe: E-B1 full-only boundary + run-corpus check (throwaway). */
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <stddef.h>
#include "lzmesh.h"

static uint32_t fnv(const uint8_t *p, size_t n) {
    uint32_t h = 2166136261u;
    size_t i;
    for (i = 0; i < n; i++) {
        h ^= p[i];
        h *= 16777619u;
    }
    return h;
}

static int fails = 0;
#define CHECK(cond, ...) do { \
    if (!(cond)) { printf("FAIL "); printf(__VA_ARGS__); printf("\n"); fails++; } \
} while (0)

int main(void) {
    static uint8_t src[8192], dst[16384], dst2[16384];
    static const size_t runs[] = {22, 100, 264, 265, 4096};
    static const int fulls[] = {0xE00, 0xE01, 0xE05, 0xE09};
    static const size_t scratch_want[] = {323468u, 1372044u, 1388428u, 8728460u};
    static const int rejects[] = {0, 1, 5, 9, 0xE02, 0x100, 0x10000,
        0x1E05, 0x100E05, -1, -5, (int)0x80000E05};
    size_t i, j;
    int li;

    /* scratch sizes: full exact, rest 0 */
    for (i = 0; i < 4; i++)
        CHECK(lzmesh_encode_scratch_size(fulls[i]) == scratch_want[i],
            "scratch full 0x%X got %zu want %zu", (unsigned)fulls[i],
            lzmesh_encode_scratch_size(fulls[i]), scratch_want[i]);
    for (i = 0; i < sizeof(rejects)/sizeof(rejects[0]); i++)
        CHECK(lzmesh_encode_scratch_size(rejects[i]) == 0,
            "scratch reject %d got %zu", rejects[i],
            lzmesh_encode_scratch_size(rejects[i]));

    /* n=0: valid -> 1B ff; invalid -> 0 */
    memset(dst, 0xAA, sizeof(dst));
    CHECK(lzmesh_encode(dst, sizeof(dst), src, 0, NULL, 0xE05) == 1 && dst[0] == 0xFF,
        "enc0 valid");
    for (i = 0; i < sizeof(rejects)/sizeof(rejects[0]); i++)
        CHECK(lzmesh_encode(dst, sizeof(dst), src, 0, NULL, rejects[i]) == 0,
            "enc0 invalid %d", rejects[i]);

    /* run corpus: full levels must emit COMP (tag 01), deterministic */
    for (j = 0; j < sizeof(runs)/sizeof(runs[0]); j++) {
        size_t n = runs[j];
        memset(src, 0x41, n);
        for (li = 0; li < 4; li++) {
            size_t w1, w2;
            int lv = fulls[li];
            memset(dst, 0, sizeof(dst));
            memset(dst2, 0, sizeof(dst2));
            w1 = lzmesh_encode(dst, sizeof(dst), src, n, NULL, lv);
            w2 = lzmesh_encode(dst2, sizeof(dst2), src, n, NULL, lv);
            CHECK(w1 != 0, "run n=%zu lv=0x%X emit0", n, (unsigned)lv);
            CHECK(w1 == w2 && memcmp(dst, dst2, w1) == 0,
                "run n=%zu lv=0x%X nondet", n, (unsigned)lv);
            if (w1 != 0) {
                printf("RUN n=%4zu lv=0x%03X len=%3zu hash=%08X tag=%02X tail=%02X\n",
                    n, (unsigned)lv, w1, fnv(dst, w1), dst[0], dst[w1-1]);
                CHECK(dst[0] == 0x01, "run n=%zu lv=0x%X tag %02X", n,
                    (unsigned)lv, dst[0]);
                CHECK(dst[w1-1] == 0xFF, "run n=%zu lv=0x%X tail", n, (unsigned)lv);
            }
        }
    }

    /* bare/wide/neg on runs must reject (post-revert; M1 accepted bare) */
    for (j = 0; j < sizeof(runs)/sizeof(runs[0]); j++) {
        size_t n = runs[j];
        memset(src, 0x41, n);
        for (i = 0; i < sizeof(rejects)/sizeof(rejects[0]); i++) {
            size_t w = lzmesh_encode(dst, sizeof(dst), src, n, NULL, rejects[i]);
            CHECK(w == 0, "run n=%zu lv=%d accepted w=%zu", n, rejects[i], w);
        }
    }

    /* non-run RAW path at full level */
    for (i = 0; i < 100; i++) src[i] = (uint8_t)(i * 7 + 1);
    {
        size_t w = lzmesh_encode(dst, sizeof(dst), src, 100, NULL, 0xE05);
        CHECK(w == 106, "nonrun len %zu", w);
        if (w == 106) CHECK(dst[0] == 0x00 && dst[w-1] == 0xFF, "nonrun frame");
    }

    if (fails == 0) printf("U13-PROBE ALL-PASS\n");
    else printf("U13-PROBE FAILS=%d\n", fails);
    return fails != 0;
}
