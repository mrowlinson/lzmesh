#!/usr/bin/env python3
"""R20 COMBO: build cert-fix + bprime copy (preview; R20 lands cert only).
Usage: r20combo.py <in.bin> <out.lzm>; prints want/emit."""
import subprocess
import sys

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
WORK = ROOT + "/tmp/encbatt/r20work"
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

NEWFUNC = '''static int lzmesh_u35_no_fresh6(const uint8_t *s, size_t n) {
    size_t i, j;
    if (s == NULL || n > LZMESH_U35_NCAP)
        return 0;
    if (n < 7u)
        return 1;
    for (j = 2u; j < n; j++) {
        for (i = 0u; i + 2u <= j; i++) {
            size_t ml = 0u;
            while (ml < 6u && j + ml < n && s[i + ml] == s[j + ml])
                ml++;
            if (ml >= 6u)
                return 0;
        }
    }
    return 1;
}
'''

OLDFUNC = '''/* No repeated triple anywhere (max ml<=2). O(n^2); n<=NCAP. */
static int lzmesh_u35_no_triple(const uint8_t *s, size_t n) {
    size_t i, j;
    if (s == NULL || n > LZMESH_U35_NCAP)
        return 0;
    if (n < 3u)
        return 1;
    for (i = 0u; i + 2u < n; i++) {
        for (j = 0u; j < i; j++) {
            if (s[j] == s[i] && s[j + 1u] == s[i + 1u]
                && s[j + 2u] == s[i + 2u])
                return 0;
        }
    }
    return 1;
}
'''


def build():
    lines = open(SRC).read().split("\n")
    out = []
    for i, ln in enumerate(lines, start=1):
        if i == 7609:
            out.append("    if (0 && lzmesh_pack1_btab(L, kk) != 0u)")
            continue
        out.append(ln)
    txt = "\n".join(out)
    assert OLDFUNC in txt
    txt = txt.replace(OLDFUNC, NEWFUNC, 1)
    oldcall = "    if (!lzmesh_u35_no_triple(s, n))\n        return 0;"
    assert oldcall in txt
    txt = txt.replace(oldcall,
                      "    if (!lzmesh_u35_no_fresh6(s, n))\n        return 0;", 1)
    anchor = "int lzmesh_u35_want(const uint8_t *src, size_t size, int level) {"
    assert anchor in txt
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
    (void)idxsz;
    return lzmesh_u7_comp_keep((uint32_t)size, fo, (size_t)fo + 10u,
                               size, (uint32_t)size, bo, (uint32_t)size,
                               1);
}

/* === L0 litonly-HUF single-block, level 0 only (owner: u36) === */"""
    assert wanchor in txt, "want anchor"
    wnew = wanchor.replace("&idxsz, 0))", "&idxsz, 1))", 1).replace(
        "    (void)laneb;\n", "    if (lzmesh_u35_bprime_decline(src, size, lens, bitc, laneb))\n        return 0;\n", 1)
    txt = txt.replace(wanchor, wnew, 1)
    eanchor = """    if (!lzmesh_u35_layout_inner(size, bitc, &lenB, &lenC, &modes, &bo,
                                 &fo, laneb, idxbuf,
                                 (unsigned)sizeof idxbuf, lenb5, &idxsz,
                                 l0, ncap, later))
        return 0;"""
    assert eanchor in txt, "emit anchor"
    enew = eanchor.replace("l0, ncap, later))", "1, ncap, later))", 1) + """
    if (!l0 && lzmesh_u35_bprime_decline(src, size, lens, bitc, laneb))
        return 0;"""
    txt = txt.replace(eanchor, enew, 1)
    open(WORK + "/enc-combo.c", "w").write("#include <stdio.h>\n" + txt + MAIN)
    r = subprocess.run(["cc", "-O1", "-I" + INC, "-o", WORK + "/r20combo",
                        WORK + "/enc-combo.c"], capture_output=True, text=True)
    if r.returncode != 0:
        print("COMPILE FAIL", r.stderr[:1500])
        sys.exit(1)
    print("built r20combo")


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    build()
    if len(sys.argv) >= 3:
        r = subprocess.run([WORK + "/r20combo", sys.argv[1], sys.argv[2]],
                           capture_output=True, text=True, timeout=300)
        print(r.stdout.strip())


if __name__ == "__main__":
    main()
