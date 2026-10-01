#!/usr/bin/env python3
"""mkp30prize: P30 g6big/skipback PRIZE counter probe (chaindel src + counters).

Counts (stderr P30PRIZE line at exit via destructor):
  g6 / g6@T2int / big / big@T2int / sb / sb@T2int
T2int = dist-1 run interior with full runlen>=2 (memo p29_skip shape).
Builds p30prize. Usage: python3 mkp30prize.py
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
ENC_OUT = os.path.join(HERE, "enc_p30prize.c")
PROBE = os.path.join(HERE, "p30prize")

DECL = """static long p30_T = -2L;
static unsigned long p30_c_g6 = 0u, p30_c_g6_int = 0u;
static unsigned long p30_c_big = 0u, p30_c_big_int = 0u;
static unsigned long p30_c_sb = 0u, p30_c_sb_int = 0u;
static int p30_skip(const uint8_t *src, size_t size, size_t i) {
    if (p30_T == -2L) {
        const char *e = getenv("LZMESH_P30_T");
        p30_T = (e != NULL && e[0] != '\\0') ? atol(e) : 2L;
    }
    if (p30_T <= 0L || i == 0u || i >= size)
        return 0;
    if (src[i] != src[i - 1u])
        return 0;
    {
        size_t n = 1u, T = (size_t)p30_T, j;
        for (j = i; j > 0u && src[j - 1u] == src[i]; j--) {
            if (++n >= T)
                return 1;
        }
        for (j = i + 1u; j < size && src[j] == src[i]; j++) {
            if (++n >= T)
                return 1;
        }
    }
    return 0;
}
__attribute__((destructor)) static void p30_dump(void) {
    fprintf(stderr, "P30PRIZE g6=%lu g6int=%lu big=%lu bigint=%lu sb=%lu sbint=%lu\\n",
            p30_c_g6, p30_c_g6_int, p30_c_big, p30_c_big_int, p30_c_sb,
            p30_c_sb_int);
}
static void lzmesh_u37_g6_store(uint32_t *big, uint32_t *small,"""


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, "%s: anchor x%d, want 1" % (tag, n)
    return src.replace(old, new, 1)


def main():
    enc = open(ENC_SRC).read()
    enc = rep1(enc,
               "static void lzmesh_u37_g6_store(uint32_t *big, uint32_t *small,",
               DECL, "p30-decl")
    enc = rep1(enc,
               ("                                unsigned hb) {\n"
                "    /* P11-WINS: one u64 load feeds all three tiers (LE low bytes equal\n"),
               ("                                unsigned hb) {\n"
                "    p30_c_g6++;\n"
                "    if (p30_skip(src, size, ins))\n"
                "        p30_c_g6_int++;\n"
                "    /* P11-WINS: one u64 load feeds all three tiers (LE low bytes equal\n"),
               "p30-g6")
    enc = rep1(enc,
               ("                                    unsigned hb) {\n"
                "    /* P11-WINS: fused u64 (see g6_store). */"),
               ("                                    unsigned hb) {\n"
                "    p30_c_big++;\n"
                "    if (p30_skip(src, size, ins))\n"
                "        p30_c_big_int++;\n"
                "    /* P11-WINS: fused u64 (see g6_store). */"),
               "p30-big")
    enc = rep1(enc,
               "    for (i = lo; i < hi; i++) {\n        if (i + 5u <= size) {",
               ("    for (i = lo; i < hi; i++) {\n"
                "        p30_c_sb++;\n"
                "        if (p30_skip(src, size, i))\n"
                "            p30_c_sb_int++;\n"
                "        if (i + 5u <= size) {"),
               "p30-sb")
    open(ENC_OUT, "w").write(enc)
    cmd = ["cc", "-O2", "-std=c11", "-Wall", "-I", INC, "-o", PROBE,
           ENC_OUT, DEC_SRC, CLI_SRC]
    print("CC " + PROBE, flush=True)
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(p.stderr.decode()[-2000:], flush=True)
    if p.returncode != 0:
        sys.exit("COMPILE FAIL rc=%d" % p.returncode)
    print("BUILT " + PROBE, flush=True)


if __name__ == "__main__":
    main()
