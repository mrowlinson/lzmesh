#!/usr/bin/env python3
"""mkp29: P29 run-interior-skip probe (port/src + RUNSKIP knob).

Knob (env, default OFF = byte-identical to port_cli):
  LZMESH_P29_RUNSKIP=T  skip ALL hash/insert stores at pos i when i is a
                        dist-1 run interior (src[i]==src[i-1]) AND the full
                        run length containing i is >= T. Gates 6 insert
                        paths: L9 i5_direct/span/flood/skipback + L5/L9
                        g6_store/g6_store_big. L1 S2/MX untouched.
Builds p29bprobe. Usage: python3 mkp29.py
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
ENC_OUT = os.path.join(HERE, "enc_p29b.c")
PROBE = os.path.join(HERE, "p29bprobe")

DECL = """static long p29_T = -2L;
static long p29_M = -1L;
static int p29_pathon(int bit) {
    if (p29_M == -1L) {
        const char *e = getenv("LZMESH_P29_MASK");
        p29_M = (e != NULL && e[0] != '\\0') ? atol(e) : 63L;
    }
    return (p29_M & bit) != 0L;
}
static int p29_skip(const uint8_t *src, size_t size, size_t i, int bit) {
    if (p29_T == -2L) {
        const char *e = getenv("LZMESH_P29_RUNSKIP");
        p29_T = (e != NULL && e[0] != '\\0') ? atol(e) : 0L;
    }
    if (p29_T <= 0L || !p29_pathon(bit) || i == 0u || i >= size)
        return 0;
    if (src[i] != src[i - 1u])
        return 0;
    {
        size_t n = 1u, T = (size_t)p29_T, j;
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
static void lzmesh_u37_g6_store(uint32_t *big, uint32_t *small,"""


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, "%s: anchor x%d, want 1" % (tag, n)
    return src.replace(old, new, 1)


def main():
    enc = open(ENC_SRC).read()
    enc = rep1(enc,
               "static void lzmesh_u37_g6_store(uint32_t *big, uint32_t *small,",
               DECL, "p29-decl")
    # G6 full store (L5/L9): skip at run interior
    enc = rep1(enc,
               ("                                const uint8_t *src, size_t size, size_t ins,\n"
                "                                unsigned hb) {\n"
                "    /* P11-WINS: one u64 load feeds all three tiers (LE low bytes equal\n"),
               ("                                const uint8_t *src, size_t size, size_t ins,\n"
                "                                unsigned hb) {\n"
                "    if (p29_skip(src, size, ins, 16))\n"
                "        return;\n"
                "    /* P11-WINS: one u64 load feeds all three tiers (LE low bytes equal\n"),
               "p29-g6")
    # G6 big-only store
    enc = rep1(enc,
               ("                                    const uint8_t *src, size_t size, size_t ins,\n"
                "                                    unsigned hb) {\n"
                "    /* P11-WINS: fused u64 (see g6_store). */"),
               ("                                    const uint8_t *src, size_t size, size_t ins,\n"
                "                                    unsigned hb) {\n"
                "    if (p29_skip(src, size, ins, 32))\n"
                "        return;\n"
                "    /* P11-WINS: fused u64 (see g6_store). */"),
               "p29-g6big")
    # I5 direct
    enc = rep1(enc,
               ("    (void)le;\n"
                "    (void)i5m;\n"
                "    (void)i5ts;\n"
                "    if (pos + 3u <= size) {"),
               ("    (void)le;\n"
                "    (void)i5m;\n"
                "    (void)i5ts;\n"
                "    if (p29_skip(src, size, pos, 1))\n"
                "        return;\n"
                "    if (pos + 3u <= size) {"),
               "p29-direct")
    # I5 span loop (disambiguated by the in-tree run gate below it)
    enc = rep1(enc,
               ("    for (i = span_lo; i < end; i++) {\n"
                "        if (((md->run) & 2) && lzmesh_i5_isrun(src, size, i))\n"
                "            continue;"),
               ("    for (i = span_lo; i < end; i++) {\n"
                "        if (((md->run) & 2) && lzmesh_i5_isrun(src, size, i))\n"
                "            continue;\n"
                "        if (p29_skip(src, size, i, 2))\n"
                "            continue;"),
               "p29-span")
    # I5 flood loop
    enc = rep1(enc,
               "    for (i = fup; i < ins; i++) {\n        if (i + 3u <= size) {",
               ("    for (i = fup; i < ins; i++) {\n"
                "        if (p29_skip(src, size, i, 4))\n"
                "            continue;\n"
                "        if (i + 3u <= size) {"),
               "p29-flood")
    # I5 skipback loop
    enc = rep1(enc,
               "    for (i = lo; i < hi; i++) {\n        if (i + 5u <= size) {",
               ("    for (i = lo; i < hi; i++) {\n"
                "        if (p29_skip(src, size, i, 8))\n"
                "            continue;\n"
                "        if (i + 5u <= size) {"),
               "p29-skipback")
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
