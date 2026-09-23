#!/usr/bin/env python3
"""R21 S63: rung-pin experiment (ARCH-S63 leg). Builds two copies with
u35_lengths rung forced to L-1 (A) / L (B) + choice debug. Usage:
r21s63.py <in.bin>; prints base/A/B want+emit and choice params."""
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

CHOICE = """            down = (rdata[0] <= rdata[1])
                || (n2 > 0u && rdata[0] <= rdata[1] + 2u);
            win = down ? 0u : 1u;"""


def build(tag, winline):
    txt = open(SRC).read()
    assert CHOICE in txt, "choice anchor"
    new = ("""            down = (rdata[0] <= rdata[1])
                || (n2 > 0u && rdata[0] <= rdata[1] + 2u);
            fprintf(stderr, "Q L=%u ok0=%d ok1=%d rdata0=%llu rdata1=%llu n2=%u down=%d\\n",
                    L, ok0, ok1, (unsigned long long)rdata[0],
                    (unsigned long long)rdata[1], n2, down);
            win = """ + winline + ";")
    txt = txt.replace(CHOICE, new, 1)
    open(WORK + "/enc-s63%s.c" % tag, "w").write("#include <stdio.h>\n" + txt + MAIN)
    r = subprocess.run(["cc", "-O1", "-I" + INC, "-o", WORK + "/r21s63" + tag,
                        WORK + "/enc-s63%s.c" % tag],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("COMPILE FAIL", tag, r.stderr[:800])
        sys.exit(1)
    print("built r21s63" + tag)


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    for tag, win in (("A", "0u"), ("B", "1u"), ("N", "down ? 0u : 1u")):
        build(tag, win)
    if len(sys.argv) >= 2:
        for tag in ("A", "B", "N"):
            r = subprocess.run([WORK + "/r21s63" + tag, sys.argv[1],
                                WORK + "/s63%s.lzm" % tag],
                               capture_output=True, text=True, timeout=300)
            print(tag, r.stdout.strip(), r.stderr.strip())


if __name__ == "__main__":
    main()
