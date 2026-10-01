#!/usr/bin/env python3
# mksb.py -- skipback-interior skip probe for QUESTION-p30chain-2(a).
# Ports the P29 RUNSKIP skipback leg (mask bit 8, T2) to base 401b06b2:
# skip i5_skipback h1+h2 stores at dist-1 run interiors (src[i]==src[i-1],
# runlen>=T). Copy-only; port/ untouched.
import subprocess, sys

SRC = "port/src/lzmesh_enc.c"
DST = "tmp/r2memo/enc_sb.c"
PROBE = "tmp/r2memo/sbprobe"

DECL = '''static long r2sb_T = -2L;
static int r2sb_skip(const uint8_t *src, size_t size, size_t i) {
    if (r2sb_T == -2L) {
        const char *e = getenv("LZMESH_R2_SBINT");
        r2sb_T = (e != NULL && e[0] != '\\0') ? atol(e) : 0L;
    }
    if (r2sb_T <= 0L || i == 0u || i >= size)
        return 0;
    if (src[i] != src[i - 1u])
        return 0;
    {
        size_t n = 1u, T = (size_t)r2sb_T, j;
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
static void lzmesh_u37_g6_store(uint32_t *big, uint32_t *small,'''

LOOP_OLD = """    for (i = lo; i < hi; i++) {
        if (i + 5u <= size) {"""
LOOP_NEW = """    for (i = lo; i < hi; i++) {
        if (r2sb_skip(src, size, i))
            continue;
        if (i + 5u <= size) {"""

def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, "%s: anchor x%d, want 1" % (tag, n)
    return src.replace(old, new, 1)

def main():
    enc = open(SRC).read()
    enc = rep1(enc,
               "static void lzmesh_u37_g6_store(uint32_t *big, uint32_t *small,",
               DECL, "sb-decl")
    enc = rep1(enc, LOOP_OLD, LOOP_NEW, "sb-loop")
    open(DST, "w").write(enc)
    cmd = ["cc", "-O2", "-std=c11", "-Wall", "-Wextra", "-I", "port/include",
           "-o", PROBE, DST, "port/src/lzmesh_dec.c", "port/src/port_cli.c"]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(p.stdout.decode()[-300:])
    print(p.stderr.decode()[-2000:])
    if p.returncode != 0:
        sys.exit("COMPILE FAIL rc=%d" % p.returncode)
    print("BUILT " + PROBE)

if __name__ == "__main__":
    main()
