#!/usr/bin/env python3
# mkdec11eq.py -- EQ-leg liveness bed: instrumented COPY of NEW dec.c.
# Split-based patching (fast head | EQ+generic tail) to disambiguate the
# duplicated loop bodies. Expects: text/mixed EQ_ENTER=1 GEN_ENTER=0 (except
# zeros REPEAT -> generic), EQ_TOK == census GEQ, EQ_CAP=1, END_EQ=0.
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(ROOT, "port", "src", "lzmesh_dec.c")
DST = os.path.join(HERE, "dec_eq11.c")
MAIN = os.path.join(HERE, "eq11_cli.c")
BIN = os.path.join(HERE, "eq11_cli")
SPLIT = "    } else if (tok_mode != (uint32_t)1 && tok_p != NULL &&"

HDR = '''#include <stdio.h>
static unsigned long long Q_ENTER = 0, Q_TOK = 0, Q_CAP = 0;
static unsigned long long Q_FAST_ENTER = 0, Q_GEN_ENTER = 0;
static unsigned long long Q_END_F = 0, Q_END_EQ = 0, Q_END_G = 0;
static int Q_PATH = -1;
void q_dump(void) {
    fprintf(stderr, "EQ_ENTER=%llu EQ_TOK=%llu EQ_CAP=%llu FAST_ENTER=%llu GEN_ENTER=%llu END_F=%llu END_EQ=%llu END_G=%llu\\n",
        Q_ENTER, Q_TOK, Q_CAP, Q_FAST_ENTER, Q_GEN_ENTER, Q_END_F, Q_END_EQ, Q_END_G);
}
'''

MAIN_SRC = '''#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include "lzmesh.h"
void q_dump(void);
int main(int argc, char **argv) {
    FILE *f;
    uint8_t *blob = NULL, *dst = NULL;
    size_t cap = 0, n = 0, got = 0, w = 0;
    if (argc != 4) { return 2; }
    cap = (size_t)strtoull(argv[2], NULL, 10);
    f = fopen(argv[1], "rb");
    if (f == NULL) { return 2; }
    fseek(f, 0, SEEK_END);
    n = (size_t)ftell(f);
    fseek(f, 0, SEEK_SET);
    blob = (uint8_t *)malloc(n > 0 ? n : 1);
    dst = (uint8_t *)malloc(cap > 0 ? cap : 1);
    if (blob == NULL || dst == NULL) { return 2; }
    got = fread(blob, 1, n, f);
    fclose(f);
    if (got != n) { return 2; }
    w = lzmesh_decode(dst, cap, blob, n, NULL);
    f = fopen(argv[3], "wb");
    if (f == NULL) { return 2; }
    if (w > 0) {
        if (fwrite(dst, 1, w, f) != w) { fclose(f); return 2; }
    }
    fclose(f);
    fprintf(stderr, "WROTE=%lu\\n", (unsigned long)w);
    q_dump();
    return 0;
}
'''


def patch1(seg, anchor, repl, want=1, name=""):
    got = seg.count(anchor)
    if got != want:
        print("ANCHOR %s %r: want %d got %d" % (name, anchor[:50], want, got))
        sys.exit(1)
    return seg.replace(anchor, repl)


def main():
    with open(SRC, "r") as f:
        src = f.read()
    assert src.count(SPLIT) == 1, "EQ guard split"
    assert src.count('#include "lzmesh.h"') == 1
    src = src.replace('#include "lzmesh.h"', '#include "lzmesh.h"\n' + HDR)
    head, tail = src.split(SPLIT)
    # head: fast entry
    head = patch1(head,
                  "        for (ti = 0; ti < ss[0].n; ti++) {\n            uint8_t t;",
                  "        Q_FAST_ENTER++;\n        Q_PATH = 0;\n        for (ti = 0; ti < ss[0].n; ti++) {\n            uint8_t t;",
                  name="fast-enter")
    # tail: EQ entry (inside leg, after header comment), EQ tokens, EQ cap
    tail = patch1(tail,
                  "         * here. Fast guard/body above and generic below are untouched. */",
                  "         * here. Fast guard/body above and generic below are untouched. */\n        Q_ENTER++;\n        Q_PATH = 1;",
                  name="eq-enter")
    tail = patch1(tail,
                  "        for (ti = 0; ti < ss[0].n; ti++) {\n            uint8_t t;",
                  "        for (ti = 0; ti < ss[0].n; ti++) {\n            Q_TOK++;\n            uint8_t t;",
                  name="eq-tok")
    tail = patch1(tail,
                  "            if (wblk >= room) {\n                *out_n = room;",
                  "            Q_CAP += (wblk >= room) ? 1 : 0;\n            if (wblk >= room) {\n                *out_n = room;",
                  name="eq-cap")
    # tail: generic entry
    tail = patch1(tail,
                  "    } else {\n    for (ti = 0; ti < ss[0].n; ti++) {",
                  "    } else {\n    Q_GEN_ENTER++;\n    Q_PATH = 2;\n    for (ti = 0; ti < ss[0].n; ti++) {",
                  name="gen-enter")
    # shared end checks (in tail, after generic): attribute by path
    tail = patch1(tail,
                  "    /* End checks C17..C21 in numeric order after full replay. */",
                  "    if (Q_PATH == 0) { Q_END_F++; } else if (Q_PATH == 1) { Q_END_EQ++; } else { Q_END_G++; }\n"
                  "    /* End checks C17..C21 in numeric order after full replay. */",
                  name="endreach")
    with open(DST, "w") as f:
        f.write(head + SPLIT + tail)
    with open(MAIN, "w") as f:
        f.write(MAIN_SRC)
    cc = os.environ.get("CC", "cc")
    inc = os.path.join(ROOT, "port", "include")
    enc = os.path.join(ROOT, "port", "src", "lzmesh_enc.c")
    r = subprocess.run([cc, "-O2", "-std=c11", "-Wall", "-Wextra", "-I" + inc,
                        "-o", BIN, DST, MAIN, enc])
    if r.returncode != 0:
        return r.returncode
    print("built %s" % BIN)
    return 0


if __name__ == "__main__":
    sys.exit(main())
