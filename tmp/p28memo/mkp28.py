#!/usr/bin/env python3
"""mkp28: P28 delta probe (enc_p27.c + LAZYPRE per-slot 1x/value diet knob).

Knob (env, default OFF = byte-identical to p27probe):
  LZMESH_P28_LZSLOT1X=m  skip cls-2 (D_LAZYPRE) i5_direct stores whose
                         (table,slot,value) was already stored by a prior
                         cls-2 store, firing only on legs in mask m:
                         1=h3small 2=h2big 4=h1big (7 = global lazypre
                         slot1x, matches lzfrag.py slot1x rule at CLS=2).
Recording is unconditional (all cls-2 attempts, even skipped), same
as the sim. Non-cls-2 i5_direct calls (pos0/n2lit/peek/skip/takem/
drainpm) unaffected. Census line: s28 <x3> <x2> <x1> (skips/leg).
Builds p28probe. Usage: python3 mkp28.py (after ../p27memo/mkp27.py).
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
P27 = os.path.join(HERE, "..", "p27memo")
P26 = os.path.join(HERE, "..", "p26memo")
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
INC = os.path.join(WT, "port", "include")
ENC_IN = os.path.join(P27, "enc_p27.c")
DEC_CP = os.path.join(P26, "dec_p25.c")
CLI_SRC = os.path.join(WT, "port", "src", "port_cli.c")
ENC_OUT = os.path.join(HERE, "enc_p28.c")
PROBE = os.path.join(HERE, "p28probe")

# (store stmt, tag call, table t, mask bit, leg idx)
LEGS = [
    ("small[s3] = (uint32_t)pos;",
     "p24_tagS(s3, p24_wcls, (unsigned)pos);", 0, 1, 0),  # h3 small
    ("big[s] = (uint32_t)pos;",
     "p24_tagB(s, p24_wcls, (unsigned)pos);", 1, 2, 1),   # h2 big
    ("big[s1] = (uint32_t)pos;",
     "p24_tagB(s1, p24_wcls, (unsigned)pos);", 1, 4, 2),  # h1 big
]


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, f"{tag}: anchor x{n}, want 1"
    return src.replace(old, new, 1)


def main():
    enc = open(ENC_IN).read()

    enc = rep1(enc,
               "static unsigned long long p27_xskip[3] = {0, 0, 0};",
               "static unsigned long long p27_xskip[3] = {0, 0, 0};\n"
               "static unsigned p28_lzslot1x = 0u;\n"
               "#define P28_NSLOT (1u << 22)\n"
               "static unsigned long long p28_seen[P28_NSLOT];\n"
               "static unsigned long long p28_xskip[3] = {0, 0, 0};\n"
               "static int p28_slotseen(unsigned t, unsigned s, unsigned v) {\n"
               "    unsigned long long k =\n"
               "        (((unsigned long long)(t & 1u)) << 53) |\n"
               "        (((unsigned long long)(s & 0x1FFFFFu)) << 32) |\n"
               "        (unsigned long long)v;\n"
               "    unsigned long long h =\n"
               "        (k * 0x9E3779B97F4A7C15ULL) >> (64u - 22u);\n"
               "    for (;;) {\n"
               "        unsigned long long e = p28_seen[h];\n"
               "        if (e == k + 1u) return 1;\n"
               "        if (e == 0u) { p28_seen[h] = k + 1u; return 0; }\n"
               "        h = (h + 1u) & (P28_NSLOT - 1u);\n"
               "    }\n"
               "}",
               "p28-decl")

    enc = rep1(enc,
               '    { const char *e = getenv("LZMESH_P27_ALLW");',
               '    { const char *e = getenv("LZMESH_P28_LZSLOT1X");\n'
               '      p28_lzslot1x = (e != NULL && *e != \'\\0\')\n'
               '          ? (unsigned)atoi(e) : 0u; }\n'
               '    { const char *e = getenv("LZMESH_P27_ALLW");',
               "p28-env")

    enc = rep1(enc,
               '    fprintf(f, "s27\\t%llu\\t%llu\\t%llu\\n",\n'
               '            p27_xskip[0], p27_xskip[1], p27_xskip[2]);',
               '    fprintf(f, "s27\\t%llu\\t%llu\\t%llu\\n",\n'
               '            p27_xskip[0], p27_xskip[1], p27_xskip[2]);\n'
               '    fprintf(f, "s28\\t%llu\\t%llu\\t%llu\\n",\n'
               '            p28_xskip[0], p28_xskip[1], p28_xskip[2]);',
               "p28-emit")

    for store, tag, t, bit, leg in LEGS:
        old = "{ " + store + " " + tag + " }"
        # slot var: s3 / s / s1 per leg
        svar = tag.split("(")[1].split(",")[0]
        new = ("{ int p28_m = (p24_wcls == 2u) ? p28_slotseen(%uu, %s, "
               "(unsigned)pos) : 0; int p28_x = ((p28_lzslot1x & %uu) "
               "!= 0u) && p28_m; if (!p28_x) { %s %s } else p28_xskip[%d]++; }"
               % (t, svar, bit, store, tag, leg))
        enc = rep1(enc, old, new, f"p28-leg{leg}")

    open(ENC_OUT, "w").write(enc)
    cmd = ["cc", "-O2", "-std=c11", "-Wall", "-I", INC, "-o", PROBE,
           ENC_OUT, DEC_CP, CLI_SRC]
    print("CC " + PROBE, flush=True)
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(p.stdout.decode()[-1000:], flush=True)
    print(p.stderr.decode()[-2000:], flush=True)
    if p.returncode != 0:
        sys.exit(f"COMPILE FAIL rc={p.returncode}")
    print("BUILT " + PROBE, flush=True)


if __name__ == "__main__":
    main()
