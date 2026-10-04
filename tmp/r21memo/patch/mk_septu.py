#!/usr/bin/env python3
"""mk_septu.py — R21 memo bed: separate-TU T2 alloc-cache (V2).

Surgery on a tip port/ tree copy (NEVER the lane tree; bed-only):
 1. insert decls + malloc/free defines into src/lzmesh_enc.c at the exact
    R20-T2 anchor (same coverage as same-TU T2 e4940491).
 2. emit src/lzmesh_t2.c with cache + t2_malloc/t2_free (non-static,
    noinline; real libc malloc/free inside).

Usage: mk_septu.py <portdir>
Verifies: anchor unique; t2.c written; enc.c md5 printed (expect != tip).
"""
import hashlib
import sys

ANCHOR = ("#define LZMESH_U35M6_NMAX 0x100000u\n"
          "extern void *malloc(size_t n);\n"
          "extern void free(void *p);\n"
          "typedef struct {")

INSERT = ("extern void free(void *p);\n"
          "/* === R21-SEPTU: T2 alloc-cache lives in lzmesh_t2.c ===\n"
          " * Same coverage as R20 same-TU T2 (e4940491): every malloc/free\n"
          " * below this point routes to t2_malloc/t2_free. Bodies + cache\n"
          " * out-of-TU so enc.o codegen stays tip-identical except bl\n"
          " * targets at call sites (layout-pure PGO test). */\n"
          "extern void *t2_malloc(size_t n);\n"
          "extern void t2_free(void *p);\n"
          "#define malloc t2_malloc\n"
          "#define free t2_free\n")

T2_C = """/* R21-SEPTU: T2 alloc-cache, separate TU (bed prototype).
 * Verbatim logic of R20 same-TU T2 (e4940491), de-staticized.
 * __thread best-fit 64-slot free-list, malloc/free only. */
#include <stddef.h>
#include <stdlib.h>
#ifdef __APPLE__
#include <malloc/malloc.h>
#define LZMESH_T2_USABLE(p) malloc_size(p)
#else
#include <malloc.h>
#define LZMESH_T2_USABLE(p) malloc_usable_size(p)
#endif
#define LZMESH_T2_NCACHE 64
#define LZMESH_T2_MAXCACHE (16u << 20)
#define LZMESH_T2_MAXTOTAL (64u << 20)

__thread void *t2_ptr[LZMESH_T2_NCACHE];
__thread size_t t2_usz[LZMESH_T2_NCACHE];
__thread size_t t2_retained;

__attribute__((noinline)) void *t2_malloc(size_t n) {
    int i, bi = -1;
    if (n != 0u) {
        for (i = 0; i < LZMESH_T2_NCACHE; i++) {
            if (t2_ptr[i] != NULL && t2_usz[i] >= n
                && (bi < 0 || t2_usz[i] < t2_usz[bi])) {
                bi = i;
                if (t2_usz[i] == n)
                    break;
            }
        }
        if (bi >= 0) {
            void *p = t2_ptr[bi];
            t2_retained -= t2_usz[bi];
            t2_ptr[bi] = NULL;
            t2_usz[bi] = 0u;
            return p;
        }
    }
    return malloc(n);
}

__attribute__((noinline)) void t2_free(void *p) {
    int i;
    size_t u;
    if (p == NULL)
        return;
    u = LZMESH_T2_USABLE(p);
    if (u > LZMESH_T2_MAXCACHE || t2_retained + u > LZMESH_T2_MAXTOTAL) {
        free(p);
        return;
    }
    for (i = 0; i < LZMESH_T2_NCACHE; i++) {
        if (t2_ptr[i] == NULL) {
            t2_ptr[i] = p;
            t2_usz[i] = u;
            t2_retained += u;
            return;
        }
    }
    free(p);
}
"""


def main(portdir):
    enc_path = portdir + "/src/lzmesh_enc.c"
    with open(enc_path, "r", encoding="utf-8") as f:
        src = f.read()
    n = src.count(ANCHOR)
    if n != 1:
        print("ANCHOR-COUNT=%d (need 1) HALT" % n)
        return 1
    head = ("#define LZMESH_U35M6_NMAX 0x100000u\n"
            "extern void *malloc(size_t n);\n")
    patched = src.replace(ANCHOR, head + INSERT + "typedef struct {", 1)
    with open(enc_path, "w", encoding="utf-8") as f:
        f.write(patched)
    with open(portdir + "/src/lzmesh_t2.c", "w", encoding="utf-8") as f:
        f.write(T2_C)
    md5 = hashlib.md5(patched.encode("utf-8")).hexdigest()
    print("SEPTU-OK enc-md5=%s" % md5)
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: mk_septu.py <portdir>")
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
