#!/usr/bin/env python3
"""R20 BPRIME: build (b'') exact-decline copy: decline iff legacy-
listed(L,kk) AND any-lane-btab(lastL,kk)!=0. Spurious cells fire P0.
Usage: r20bprime.py <in.bin> <out.lzm>; prints want/emit/flags."""
import subprocess
import sys

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
WORK = ROOT + "/tmp/encbatt/r20work"
INC = ROOT + "/tmp/portrepo/include"
SRC = ROOT + "/tmp/portrepo/src/lzmesh_enc.c"

HELPER = '''
/* R20-BTAB exact decline: legacy (L,kk)-listed AND any lane would
 * fire by (lastL,kk). Spurious (L-listed, lastL-clean) cells fire. */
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
            unsigned P = lzmesh_pack1_btab(lastL, kk);
            if (P != 0u)
                anyfire = 1u;
            fprintf(stderr, "LANE k=%u L=%u kk=%u lastL=%u P=%u\\n",
                    k, laneb[k], kk, lastL, P);
        }
    }
    fprintf(stderr, "DECL legacy=%u anyfire=%u\\n", legacy, anyfire);
    return (legacy && anyfire) ? 1 : 0;
}
'''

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


def build():
    lines = open(SRC).read().split("\n")
    out = []
    for i, ln in enumerate(lines, start=1):
        if i == 7609:
            out.append("    /* R20-BTAB: legacy decline moved to want/emit"
                       " (exact, see u35_bprime_decline) */")
            out.append("    if (0 && lzmesh_pack1_btab(L, kk) != 0u)")
            continue
        out.append(ln)
    txt = "\n".join(out)
    # insert helper before u35_want (line 7643 orig)
    anchor = "int lzmesh_u35_want(const uint8_t *src, size_t size, int level) {"
    assert anchor in txt
    txt = txt.replace(anchor, HELPER + "\n" + anchor, 1)
    # want: layout with l0=1 (skip legacy), then exact decline before keep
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
    (void)idxsz;
    return lzmesh_u7_comp_keep((uint32_t)size, fo, (size_t)fo + 10u,
                               size, (uint32_t)size, bo, (uint32_t)size,
                               1);
}

/* === L0 litonly-HUF single-block, level 0 only (owner: u36) === */"""
    assert wanchor in txt, "want anchor"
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
        return 0;
    return lzmesh_u7_comp_keep((uint32_t)size, fo, (size_t)fo + 10u,
                               size, (uint32_t)size, bo, (uint32_t)size,
                               1);
}

/* === L0 litonly-HUF single-block, level 0 only (owner: u36) === */"""
    txt = txt.replace(wanchor, wnew, 1)
    # emit_inner: layout_inner call passes l0 -> force 1, then exact decline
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
    open(WORK + "/enc-bprime.c", "w").write("#include <stdio.h>\n" + txt + MAIN)
    r = subprocess.run(["cc", "-O1", "-I" + INC, "-o", WORK + "/r20bprime",
                        WORK + "/enc-bprime.c"], capture_output=True, text=True)
    if r.returncode != 0:
        print("COMPILE FAIL", r.stderr[:1500])
        sys.exit(1)
    print("built r20bprime")


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    build()
    if len(sys.argv) >= 3:
        r = subprocess.run([WORK + "/r20bprime", sys.argv[1], sys.argv[2]],
                           capture_output=True, text=True, timeout=180)
        print(r.stdout.strip())
        print(r.stderr.strip())


if __name__ == "__main__":
    main()
