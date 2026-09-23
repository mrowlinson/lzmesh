#!/usr/bin/env python3
"""R20 FORCE: build force-emit u35 copy (decline removed, per-lane pad
debug). Usage: r20force.py <in.bin> <out.lzm>; prints want/emit/pads."""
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


def build():
    lines = open(SRC).read().split("\n")
    out = []
    for i, ln in enumerate(lines, start=1):
        if i == 7609:
            # drop the U35-BTAB decline line (keep comment as note)
            out.append("    /* R20-FORCE: decline removed (experiment) */")
            out.append("    if (0 && lzmesh_pack1_btab(L, kk) != 0u)")
            continue
        out.append(ln)
    # pad debug: after P computation, print k/lastL/kk/P (line ~7844 orig)
    txt = "\n".join(out)
    anchor = "                unsigned P = lzmesh_pack1_btab(lastL, kk);"
    assert anchor in txt
    txt = txt.replace(anchor, anchor + '\n                { fprintf(stderr, "PAD k=%u m=%u kk=%u li=%u lastL=%u P=%u\\n", k, m, kk, li, lastL, P); }', 1)
    open(WORK + "/enc-force.c", "w").write("#include <stdio.h>\n" + txt + MAIN)
    r = subprocess.run(["cc", "-O1", "-I" + INC, "-o", WORK + "/r20force",
                        WORK + "/enc-force.c"], capture_output=True, text=True)
    if r.returncode != 0:
        print("COMPILE FAIL", r.stderr[:1500])
        sys.exit(1)
    print("built r20force")


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    build()
    if len(sys.argv) >= 3:
        r = subprocess.run([WORK + "/r20force", sys.argv[1], sys.argv[2]],
                           capture_output=True, text=True, timeout=180)
        print(r.stdout.strip())
        print(r.stderr.strip())


if __name__ == "__main__":
    main()
