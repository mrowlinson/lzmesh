#!/usr/bin/env python3
# mkdec11eq2.py -- EQ-leg liveness bed for the OUTLINED v2 patch.
# Helper is 4sp-dedented before replay; call site returns its rc.
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(ROOT, "port", "src", "lzmesh_dec.c")
DST = os.path.join(HERE, "dec_eq112.c")
MAIN = os.path.join(HERE, "eq112_cli.c")
BIN = os.path.join(HERE, "eq112_cli")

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

PATCHES = [
    ('#include "lzmesh.h"',
     '#include "lzmesh.h"\n' + HDR, 1),
    # call site
    ('        return lz_u3_replay_eq(dst, w_tot, room, ds, ss, lanes,',
     '        Q_ENTER++;\n        return lz_u3_replay_eq(dst, w_tot, room, ds, ss, lanes,', 1),
    # helper tokens (4sp for + bare uint8_t t: unique to helper)
    ('    for (ti = 0; ti < ss[0].n; ti++) {\n        uint8_t t;',
     '    for (ti = 0; ti < ss[0].n; ti++) {\n        Q_TOK++;\n        uint8_t t;', 1),
    # helper cap (comment-free return distinguishes from generic legs)
    ('        if (wblk >= room) {\n            *out_n = room;\n            *cap_hit = 1;\n            return LZ_U3_OK;\n        }',
     '        Q_CAP += (wblk >= room) ? 1 : 0;\n        if (wblk >= room) {\n            *out_n = room;\n            *cap_hit = 1;\n            return LZ_U3_OK;\n        }', 1),
    # helper end checks
    ('    /* End checks (replay tail verbatim; counters local). */',
     '    Q_END_EQ++;\n    /* End checks (replay tail verbatim; counters local). */', 1),
    # fast entry (8sp for now unique again)
    ('        for (ti = 0; ti < ss[0].n; ti++) {\n            uint8_t t;',
     '        Q_FAST_ENTER++;\n        Q_PATH = 0;\n        for (ti = 0; ti < ss[0].n; ti++) {\n            uint8_t t;', 1),
    # generic entry
    ('    } else {\n    for (ti = 0; ti < ss[0].n; ti++) {',
     '    } else {\n    Q_GEN_ENTER++;\n    Q_PATH = 2;\n    for (ti = 0; ti < ss[0].n; ti++) {', 1),
    # shared end checks (fast/generic only now)
    ('    /* End checks C17..C21 in numeric order after full replay. */',
     '    if (Q_PATH == 0) { Q_END_F++; } else { Q_END_G++; }\n'
     '    /* End checks C17..C21 in numeric order after full replay. */', 1),
]


def main():
    with open(SRC, "r") as f:
        src = f.read()
    for anchor, repl, want in PATCHES:
        got = src.count(anchor)
        if got != want:
            print("ANCHOR %r: want %d got %d" % (anchor[:60], want, got))
            return 1
        src = src.replace(anchor, repl)
    with open(DST, "w") as f:
        f.write(src)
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
