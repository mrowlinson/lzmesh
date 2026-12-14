/* SPDX-License-Identifier: 0BSD */
/*
 * test_capfail_guard.c — parity2 B5 pin (failure side): encoding with
 * dst_capacity == plen-1 (one byte below our own bound-capacity
 * length) into a guard-page-backed dst must never write at or past
 * dst_capacity (PROT_NONE page immediately after the dst range; a
 * single past-cap byte crashes the child path visibly), must return
 * either 0 or a decodable stream of length <= plen-1, and must leave
 * the sentinel bytes in [ret, cap) untouched on success. On failure
 * the header contract governs dst contents (do not read); measured
 * real-cell behaviour is in the parity2 REPORT.
 * Exit 0 iff zero FAILs.
 */
#define _XOPEN_SOURCE 700
#define _DARWIN_C_SOURCE 1
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

#include "lzmesh.h"
#include "test_harness.h"

static const int LEVELS[] = { 0xE00, 0xE01, 0xE05, 0xE09 };

static void capfail_one(const uint8_t *src, size_t n, const char *tag) {
    char name[160], detail[192];
    size_t bound = n + n / 8u + 4096u;
    uint8_t *plain = malloc(bound);
    long ps = sysconf(_SC_PAGESIZE);
    int li;
    if (!plain || ps <= 0) {
        t_fail("capfail oom", tag);
        free(plain);
        return;
    }
    for (li = 0; li < 4; li++) {
        size_t plen = lzmesh_encode(plain, bound, src, n, NULL, LEVELS[li]);
        size_t cap, pages, total;
        uint8_t *base, *dst;
        snprintf(name, sizeof name, "capfail L%x %s n=%lu",
                 LEVELS[li], tag, (unsigned long)n);
        if (plen == 0u) {
            t_fail(name, "bound encode returned 0");
            continue;
        }
        cap = plen - 1u;
        pages = (cap + (size_t)ps - 1u) / (size_t)ps;
        total = (pages + 1u) * (size_t)ps;
        base = mmap(NULL, total, PROT_READ | PROT_WRITE,
                    MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
        if (base == MAP_FAILED) {
            t_fail(name, "mmap failed");
            continue;
        }
        if (mprotect(base + pages * (size_t)ps, (size_t)ps, PROT_NONE) != 0) {
            t_fail(name, "mprotect failed");
            munmap(base, total);
            continue;
        }
        dst = base + pages * (size_t)ps - cap;
        memset(dst, 0xA5, cap);
        {
            size_t r = lzmesh_encode(dst, cap, src, n, NULL, LEVELS[li]);
            size_t i;
            int ok = 1;
            const char *why = "";
            if (r != 0u) {
                uint8_t *dec = malloc(n ? n : 1);
                /* sentinel past returned length must be intact */
                for (i = r; i < cap; i++) {
                    if (dst[i] != 0xA5u) {
                        ok = 0;
                        why = "sentinel clobbered past ret";
                        break;
                    }
                }
                if (ok && (r > cap
                           || lzmesh_decode(dec, n, dst, r, NULL) != n
                           || memcmp(dec, src, n) != 0)) {
                    ok = 0;
                    why = "success does not decode to src";
                }
                free(dec);
            }
            if (ok) {
                t_pass(name);
            } else {
                snprintf(detail, sizeof detail, "%s (ret=%lu cap=%lu)",
                         why, (unsigned long)r, (unsigned long)cap);
                t_fail(name, detail);
            }
        }
        munmap(base, total);
    }
    free(plain);
}

int main(void) {
    uint8_t *buf;
    size_t n, i;
    uint32_t s = 0x9e3779b9u;

    n = 1u << 20;
    buf = calloc(n, 1);
    capfail_one(buf, n, "zeros1m");
    free(buf);

    n = 1u << 20;
    buf = malloc(n);
    for (i = 0; i < n; i++) {
        s ^= s << 13; s ^= s >> 17; s ^= s << 5;
        buf[i] = (uint8_t)(s >> 24);
    }
    capfail_one(buf, n, "rand1m");
    free(buf);

    n = 1u << 20;
    buf = malloc(n);
    for (i = 0; i < n; i++)
        buf[i] = (uint8_t)((i / 331u) ^ (i & 0xffu));
    capfail_one(buf, n, "ramp1m");
    free(buf);

    printf("---\ncapfail: pass=%d fail=%d xfail=%d\n",
           g_pass, g_fail, g_xfail);
    return g_fail ? 1 : 0;
}
