#!/usr/bin/env python3
"""R21 OVERV: build u21-tighten copy V2 (ARCH-OVERMAP leg). Single-spike
(head<=H & tail<=8; H=19 L1 / 23 L5/L9) + L1-n25-pos[6,21] veto.
Usage: r21overv.py <in.bin> <level>; prints wants + want_comp."""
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
    FILE *f; uint8_t *src; size_t n, got; int level;
    if (argc != 3) return 1;
    level = atoi(argv[2]);
    f = fopen(argv[1], "rb"); if (!f) return 1;
    fseek(f, 0, SEEK_END); n = (size_t)ftell(f); fseek(f, 0, SEEK_SET);
    src = malloc(n ? n : 1);
    if (!src) return 1;
    got = fread(src, 1, n, f); fclose(f);
    if (got != n) return 1;
    printf("u21=%d want_comp=%d\\n",
        lzmesh_u21_want(src, n, level),
        lzmesh_u4_want_comp(src, n, level, NULL));
    free(src);
    return 0;
}
'''

HELPER = '''
/* R21-OVER keep veto: single-spike zero-bg inputs with head<=H(level)
 * and tail<=8 are oracle-RAW (R21 overmap 5082 cells: exact; L1 holes
 * carved by head bound). H=19 L1 / 23 L5/L9. Plus L1-n25-pos[6,21]
 * (minimum-n margin collapse; map-exact, no CC inside). */
static int lzmesh_u21_over_veto(const uint8_t *s, size_t n, int level) {
    size_t i, nz = 0u, pos = 0u;
    unsigned H;
    if (s == NULL)
        return 0;
    if (level == 1)
        H = 19u;
    else if (level == 5 || level == 9)
        H = 23u;
    else
        return 0;
    for (i = 0u; i < n; i++) {
        if (s[i] != 0u) {
            nz++;
            pos = i;
            if (nz > 1u)
                return 0;
        }
    }
    if (nz != 1u)
        return 0;
    if (n - 1u - pos <= 8u && pos <= (size_t)H)
        return 1;
    if (level == 1 && n == 25u && pos >= 6u && pos <= 21u)
        return 1;
    return 0;
}
'''

CALL = """    if (!lzmesh_u3_take_floor_ok(level, 1, mnL - 1u))
        return 0; /* rep floor on shortest long take */
    return lzmesh_u7_comp_keep((uint32_t)size, fo, (size_t)fo + 10u,
                               size, (uint32_t)size, bo, litc, 1);"""
CALLNEW = """    if (!lzmesh_u3_take_floor_ok(level, 1, mnL - 1u))
        return 0; /* rep floor on shortest long take */
    if (lzmesh_u21_over_veto(src, size, level))
        return 0; /* R21-OVER: oracle-RAW zone */
    return lzmesh_u7_comp_keep((uint32_t)size, fo, (size_t)fo + 10u,
                               size, (uint32_t)size, bo, litc, 1);"""


def build():
    txt = open(SRC).read()
    anchor = "int lzmesh_u21_want(const uint8_t *src, size_t size, int level) {"
    assert anchor in txt, "u21 anchor"
    txt = txt.replace(anchor, HELPER + "\n" + anchor, 1)
    assert CALL in txt, "call anchor"
    txt = txt.replace(CALL, CALLNEW, 1)
    open(WORK + "/enc-overv.c", "w").write("#include <stdio.h>\n" + txt + MAIN)
    r = subprocess.run(["cc", "-O1", "-I" + INC, "-o", WORK + "/r21overv",
                        WORK + "/enc-overv.c"], capture_output=True, text=True)
    if r.returncode != 0:
        print("COMPILE FAIL", r.stderr[:1500])
        sys.exit(1)
    print("built r21overv")


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    build()
    if len(sys.argv) >= 3:
        r = subprocess.run([WORK + "/r21overv", sys.argv[1], sys.argv[2]],
                           capture_output=True, text=True, timeout=120)
        print(r.stdout.strip())


if __name__ == "__main__":
    main()
