#!/usr/bin/env python3
"""mkp29c: P29 L9-n1-peek tier-mask probe (port/src + PEEKT knob).

Knob (env, default OFF = byte-identical to port_cli):
  LZMESH_P29_PEEKT=k  L9-only: after the n1 hash peek (slot_best @ pos+1),
                      keep the challenger only if its i4_tier is allowed:
                      bit1=7B bit2=5B bit4=3B. k=8 forces hhave=0 (hash
                      challenger fully off). Uses in-tree lzmesh_i4_tier
                      (same classifier as I4 FIX-A). L1/L5 untouched.
Builds p29cprobe. Usage: python3 mkp29c.py
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
INC = os.path.join(WT, "port", "include")
ENC_SRC = os.path.join(WT, "port", "src", "lzmesh_enc.c")
DEC_SRC = os.path.join(WT, "port", "src", "lzmesh_dec.c")
CLI_SRC = os.path.join(WT, "port", "src", "port_cli.c")
ENC_OUT = os.path.join(HERE, "enc_p29c.c")
PROBE = os.path.join(HERE, "p29cprobe")

HOOK = """            /* I4 FIX-A: L5 n1 peek is 7B-only (beds 12/12). */
            if (level == 5 && hhave
                && lzmesh_i4_tier(src, size, pos + 1u, big, small, hb)
                    != 7)
                hhave = 0;
            /* P29-PEEKT: L9 n1 peek tier mask (bedding only). */
            if (level == 9 && hhave) {
                static long p29_pk = -2L;
                if (p29_pk == -2L) {
                    const char *e = getenv("LZMESH_P29_PEEKT");
                    p29_pk = (e != NULL && e[0] != '\\0') ? atol(e) : -1L;
                }
                if (p29_pk == 8L)
                    hhave = 0;
                else if (p29_pk >= 0L) {
                    int p29_t = lzmesh_i4_tier(src, size, pos + 1u, big,
                                               small, hb);
                    int p29_b = (p29_t == 7) ? 1 : (p29_t == 5) ? 2 :
                                (p29_t == 3) ? 4 : 0;
                    if ((p29_pk & p29_b) == 0L)
                        hhave = 0;
                }
            }"""


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, "%s: anchor x%d, want 1" % (tag, n)
    return src.replace(old, new, 1)


def main():
    enc = open(ENC_SRC).read()
    old = """            /* I4 FIX-A: L5 n1 peek is 7B-only (beds 12/12). */
            if (level == 5 && hhave
                && lzmesh_i4_tier(src, size, pos + 1u, big, small, hb)
                    != 7)
                hhave = 0;"""
    enc = rep1(enc, old, HOOK, "p29c-hook")
    open(ENC_OUT, "w").write(enc)
    cmd = ["cc", "-O2", "-std=c11", "-Wall", "-I", INC, "-o", PROBE,
           ENC_OUT, DEC_SRC, CLI_SRC]
    print("CC " + PROBE, flush=True)
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(p.stdout.decode()[-500:], flush=True)
    print(p.stderr.decode()[-2000:], flush=True)
    if p.returncode != 0:
        sys.exit("COMPILE FAIL rc=%d" % p.returncode)
    print("BUILT " + PROBE, flush=True)


if __name__ == "__main__":
    main()
