#!/usr/bin/env python3
"""R21 BPRIME: build (b'') copy on current (FIX-N) source. Content
anchors (line-shift proof). Usage: r21bprime.py <in.bin> <out.lzm>."""
import subprocess
import sys

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
WORK = ROOT + "/tmp/encbatt/r21work"
INC = ROOT + "/tmp/portrepo/include"
SRC = ROOT + "/tmp/portrepo/src/lzmesh_enc.c"

MAIN = '''
#include <stdio.h>
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
int main(int argc, char **argv) {
    FILE *f; uint8_t *src, *dst; size_t n, got, w; int want;
    if (argc < 3) return 1;
    f = fopen(argv[1], "rb"); if (!f) return 1;
    fseek(f, 0, SEEK_END); n = (size_t)ftell(f); fseek(f, 0, SEEK_SET);
    src = malloc(n ? n : 1); dst = malloc(n + 6000u);
    if (!src || !dst) return 1;
    got = fread(src, 1, n, f); fclose(f);
    if (got != n) return 1;
    want = lzmesh_u35_want(src, n, 1);
    w = lzmesh_u35_emit(dst, n + 6000u, src, n, 1);
    printf("want=%d emit=%zu\\n", want, w);
    if (w) { f = fopen(argv[2], "wb"); fwrite(dst, 1, w, f); fclose(f); }
    return 0;
}
'''

HELPER = '''
/* R21-BTAB exact decline: legacy (L,kk)-listed AND any lane would
 * fire by (lastL,kk). Spurious (L-listed, lastL-clean) cells fire
 * with P=0 (R20 proved force-emit agrees). Listed+firing cells
 * (s58-class) unaffected: they were never legacy-declined. */
static int lzmesh_u35_bprime_decline(const uint8_t *s, size_t n,
                                     const uint8_t *lens,
                                     const unsigned *bitc,
                                     const unsigned *laneb) {
    unsigned k, anyfire = 0u, legacy = 0u;
    if (s == NULL || lens == NULL || bitc == NULL || laneb == NULL)
        return 1;
    for (k = 0u; k < 8u; k++) {
        unsigned c = bitc[k], m = c & 7u, kk = (8u - m) & 7u;
        if (lzmesh_pack1_btab(laneb[k], kk) != 0u)
            legacy = 1u;
        if (kk != 0u && (unsigned)n > k) {
            unsigned li =
                (unsigned)(((n - 1u - k) >> 3) * 8u + k);
            unsigned lastL = lens[s[li]];
            if (lzmesh_pack1_btab(lastL, kk) != 0u)
                anyfire = 1u;
        }
    }
    return (legacy && anyfire) ? 1 : 0;
}
'''

DECL_OLD = """        if (!l0 && lzmesh_pack1_btab(L, kk) != 0u)
            return 0; /* U35-BTAB: listed (lastL,k) declined (L1+);
                       * L0 accepts with P=0 (R4-A3 carve-out) */"""
DECL_NEW = """        /* R21-BTAB: legacy (L,kk) decline REMOVED (spurious vs
         * (lastL,kk); exact decline lives in u35_want/emit_inner). */"""


def build():
    txt = open(SRC).read()
    assert DECL_OLD in txt, "decline anchor"
    txt = txt.replace(DECL_OLD, DECL_NEW, 1)
    anchor = "int lzmesh_u35_want(const uint8_t *src, size_t size, int level) {"
    assert anchor in txt, "want anchor"
    txt = txt.replace(anchor, HELPER + "\n" + anchor, 1)
    wanchor = """    if (!lzmesh_u35_layout(size, bitc, &lenB, &lenC, &modes, &bo, &fo,
                           laneb, idxbuf, (unsigned)sizeof idxbuf, lenb5,
                           &idxsz, 0))
        return 0;
    (void)lenB;
    (void)lenC;
    (void)modes;
    (void)laneb;
    (void)idxbuf;
    (void)lenb5;
    (void)idxsz;"""
    assert wanchor in txt, "want-layout anchor"
    wnew = """    if (!lzmesh_u35_layout(size, bitc, &lenB, &lenC, &modes, &bo, &fo,
                           laneb, idxbuf, (unsigned)sizeof idxbuf, lenb5,
                           &idxsz, 1))
        return 0;
    (void)lenB;
    (void)lenC;
    (void)modes;
    (void)idxbuf;
    (void)lenb5;
    (void)idxsz;
    if (lzmesh_u35_bprime_decline(src, size, lens, bitc, laneb))
        return 0;"""
    txt = txt.replace(wanchor, wnew, 1)
    eanchor = """    if (!lzmesh_u35_layout_inner(size, bitc, &lenB, &lenC, &modes, &bo,
                                 &fo, laneb, idxbuf,
                                 (unsigned)sizeof idxbuf, lenb5, &idxsz,
                                 l0, ncap, later))
        return 0;"""
    assert eanchor in txt, "emit anchor"
    enew = """    if (!lzmesh_u35_layout_inner(size, bitc, &lenB, &lenC, &modes, &bo,
                                 &fo, laneb, idxbuf,
                                 (unsigned)sizeof idxbuf, lenb5, &idxsz,
                                 1, ncap, later))
        return 0;
    if (!l0 && lzmesh_u35_bprime_decline(src, size, lens, bitc, laneb))
        return 0;"""
    txt = txt.replace(eanchor, enew, 1)
    open(WORK + "/enc-bprime21.c", "w").write("#include <stdio.h>\n" + txt + MAIN)
    r = subprocess.run(["cc", "-O1", "-I" + INC, "-o", WORK + "/r21bprime",
                        WORK + "/enc-bprime21.c"], capture_output=True, text=True)
    if r.returncode != 0:
        print("COMPILE FAIL", r.stderr[:1500])
        sys.exit(1)
    print("built r21bprime")


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    build()
    if len(sys.argv) >= 3:
        r = subprocess.run([WORK + "/r21bprime", sys.argv[1], sys.argv[2]],
                           capture_output=True, text=True, timeout=300)
        print(r.stdout.strip())


if __name__ == "__main__":
    main()
