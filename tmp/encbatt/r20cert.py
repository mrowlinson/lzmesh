#!/usr/bin/env python3
"""R20 CERT: build u35-cert-fix copy (fresh triple->ml6, rep untouched).
Usage: r20cert.py <in.bin> <out.lzm>; prints want/emit."""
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

NEWFUNC = '''/* No fresh (dist>=2) match with ml>=6 anywhere (L1 fresh floor 6,
 * R19-probed: ml6-10 take, ml3-5 skip; superset of oracle takes which
 * additionally need P-VIS+S-VIS). Replaces no-triple (ml<=2), which
 * spuriously vetoed floor lawful litonly inputs (R20: 26 O35 cells
 * with max fresh ml 3-5, oracle tok=1). O(n^2 x 6); n<=NCAP. */
static int lzmesh_u35_no_fresh6(const uint8_t *s, size_t n) {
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
    txt = open(SRC).read()
    assert OLDFUNC in txt, "oldfunc anchor"
    txt = txt.replace(OLDFUNC, NEWFUNC, 1)
    oldcall = "    if (!lzmesh_u35_no_triple(s, n))\n        return 0;"
    assert oldcall in txt, "call anchor"
    txt = txt.replace(oldcall,
                      "    if (!lzmesh_u35_no_fresh6(s, n))\n        return 0;", 1)
    open(WORK + "/enc-cert.c", "w").write("#include <stdio.h>\n" + txt + MAIN)
    r = subprocess.run(["cc", "-O1", "-I" + INC, "-o", WORK + "/r20cert",
                        WORK + "/enc-cert.c"], capture_output=True, text=True)
    if r.returncode != 0:
        print("COMPILE FAIL", r.stderr[:1500])
        sys.exit(1)
    print("built r20cert")


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    build()
    if len(sys.argv) >= 3:
        r = subprocess.run([WORK + "/r20cert", sys.argv[1], sys.argv[2]],
                           capture_output=True, text=True, timeout=300)
        print(r.stdout.strip())


if __name__ == "__main__":
    main()
