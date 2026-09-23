#!/usr/bin/env python3
"""R20 TRACE: build traced u35 copy (tooling-only, real enc.c untouched).
Tags every return-0 inside u35 cert/lengths/layout/emit ranges. Usage:
r20trace.py <bin1> [bin2 ...] -- level fixed 1."""
import subprocess
import sys

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
EB = ROOT + "/tmp/encbatt"
WORK = EB + "/r20work"
INC = ROOT + "/tmp/portrepo/include"
SRC = ROOT + "/tmp/portrepo/src/lzmesh_enc.c"

RANGES = [(7301, 7307), (7462, 7551), (7561, 7631), (7744, 7860)]
MAIN = '''
#include <stdio.h>
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
int main(int argc, char **argv) {
    FILE *f; uint8_t *src, *dst; size_t n, got; int w, e;
    if (argc < 2) return 1;
    f = fopen(argv[1], "rb"); if (!f) return 1;
    fseek(f, 0, SEEK_END); n = (size_t)ftell(f); fseek(f, 0, SEEK_SET);
    src = malloc(n ? n : 1); dst = malloc(n + 6000u);
    if (!src || !dst) return 1;
    got = fread(src, 1, n, f); fclose(f);
    if (got != n) return 1;
    fprintf(stderr, "== want ==\\n");
    w = lzmesh_u35_want(src, n, 1);
    fprintf(stderr, "== emit ==\\n");
    e = (int)lzmesh_u35_emit(dst, n + 6000u, src, n, 1);
    printf("%s n=%zu want=%d emit=%d\\n", argv[1], n, w, e);
    return 0;
}
'''


def build():
    lines = open(SRC).read().split("\n")
    out = []
    in_comment = False
    for i, ln in enumerate(lines, start=1):
        if in_comment:
            if "*/" in ln:
                in_comment = False
                out.append(ln.split("*/", 1)[1])
            continue
        if ln.strip().startswith("return 0") and any(a <= i <= b for a, b in RANGES):
            indent = ln[:len(ln) - len(ln.lstrip())]
            out.append('%s{ fprintf(stderr, "T %d\\n"); return 0; }'
                       % (indent, i))
            if "/*" in ln and "*/" not in ln:
                in_comment = True
        else:
            out.append(ln)
    # drop nothing; append main (enc.c has no main)
    open(WORK + "/enc-trace.c", "w").write("#include <stdio.h>\n"
                                              + "\n".join(out) + MAIN)
    r = subprocess.run(["cc", "-O1", "-I" + INC, "-o", WORK + "/r20trace",
                        WORK + "/enc-trace.c"], capture_output=True, text=True)
    if r.returncode != 0:
        print("COMPILE FAIL", r.stderr[:2000])
        sys.exit(1)
    print("built r20trace")


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    build()
    for f in sys.argv[1:]:
        r = subprocess.run([WORK + "/r20trace", f], capture_output=True,
                           text=True, timeout=180)
        print(r.stdout.strip())
        print("trace:", " ".join(sorted(set(r.stderr.split()))))


if __name__ == "__main__":
    main()
