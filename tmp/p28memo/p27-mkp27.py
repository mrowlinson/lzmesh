#!/usr/bin/env python3
"""mkp27: P27 delta probe (enc_p26.c + per-slot 1x/value SPAN diet knobs).

Knob (env, default OFF = byte-identical to p26probe):
  LZMESH_P27_SLOT1X=m  skip cls-8 SPAN stores whose (table,slot,value) was
                       already stored by a prior cls-8 SPAN store, firing
                       only on legs in mask m: 1=h3small 2=h2big 4=h1big
                       (7 = global slot1x, matches spanfrag.py sim rule).
  LZMESH_P27_ALLW=1    ever-held counts ALL tagged writers (any cls), not
                       just cls-8 SPAN (matches slotfrag.py slot1xall rule).
Recording is unconditional (all cls-8 SPAN attempts, even skipped), same
as the sim. Precedence under combined knobs: cov > tab > slot1x.
Census line: s27 <x3> <x2> <x1> (slot1x skips per leg h3/h2/h1).
Builds p27probe. Usage: python3 mkp27.py (after ../p26memo/mkp26.py).
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
P26 = os.path.join(HERE, "..", "p26memo")
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
INC = os.path.join(WT, "port", "include")
ENC_IN = os.path.join(P26, "enc_p26.c")
DEC_CP = os.path.join(P26, "dec_p25.c")
CLI_SRC = os.path.join(WT, "port", "src", "port_cli.c")
ENC_OUT = os.path.join(HERE, "enc_p27.c")
PROBE = os.path.join(HERE, "p27probe")

# (unique tag anchor, table t, slot expr, mask bit, leg idx)
LEGS = [
    ("p24_tagS(s, 8u, p26_v)", 0, "s", 1, 0),    # h3 small
    ("p24_tagB(s, 8u, p26_v)", 1, "s", 2, 1),    # h2 big
    ("p24_tagB(s1, 8u, p26_v)", 1, "s1", 4, 2),  # h1 big
]


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, f"{tag}: anchor x{n}, want 1"
    return src.replace(old, new, 1)


def main():
    enc = open(ENC_IN).read()

    enc = rep1(enc,
               "static unsigned long long p26_gpincls[16] = {0};",
               "static unsigned long long p26_gpincls[16] = {0};\n"
               "static unsigned p27_slot1x = 0u;\n"
               "static int p27_allw = 0;\n"
               "#define P27_NSLOT (1u << 22)\n"
               "static unsigned long long p27_seen[P27_NSLOT];\n"
               "static unsigned long long p27_xskip[3] = {0, 0, 0};\n"
               "static int p27_slotseen(unsigned t, unsigned s, unsigned v) {\n"
               "    unsigned long long k =\n"
               "        (((unsigned long long)(t & 1u)) << 53) |\n"
               "        (((unsigned long long)(s & 0x1FFFFFu)) << 32) |\n"
               "        (unsigned long long)v;\n"
               "    unsigned long long h =\n"
               "        (k * 0x9E3779B97F4A7C15ULL) >> (64u - 22u);\n"
               "    for (;;) {\n"
               "        unsigned long long e = p27_seen[h];\n"
               "        if (e == k + 1u) return 1;\n"
               "        if (e == 0u) { p27_seen[h] = k + 1u; return 0; }\n"
               "        h = (h + 1u) & (P27_NSLOT - 1u);\n"
               "    }\n"
               "}",
               "p27-decl")

    enc = rep1(enc,
               '    { const char *e = getenv("LZMESH_P25_WONLY");',
               '    { const char *e = getenv("LZMESH_P27_SLOT1X");\n'
               '      p27_slot1x = (e != NULL && *e != \'\\0\')\n'
               '          ? (unsigned)atoi(e) : 0u; }\n'
               '    { const char *e = getenv("LZMESH_P27_ALLW");\n'
               '      p27_allw = (e != NULL && *e != \'\\0\'\n'
               '                   && atoi(e) != 0) ? 1 : 0; }\n'
               '    { const char *e = getenv("LZMESH_P25_WONLY");',
               "p27-env")

    enc = rep1(enc,
               '      for (u = 0; u < 16u; u++) fprintf(f, "\\t%llu", p26_gpincls[u]);\n'
               '      fprintf(f, "\\n"); }',
               '      for (u = 0; u < 16u; u++) fprintf(f, "\\t%llu", p26_gpincls[u]);\n'
               '      fprintf(f, "\\n"); }\n'
               '    fprintf(f, "s27\\t%llu\\t%llu\\t%llu\\n",\n'
               '            p27_xskip[0], p27_xskip[1], p27_xskip[2]);',
               "p27-emit")

    # ---------- ALLW recording at tag choke points ----------
    enc = rep1(enc,
               'fprintf(p24_logf, "S 1 %u %u %u\\n", s, cls, ins); }',
               'fprintf(p24_logf, "S 1 %u %u %u\\n", s, cls, ins);\n'
               '    if (p27_allw) p27_slotseen(1u, s, ins); }',
               "p27-allw-b")
    enc = rep1(enc,
               'fprintf(p24_logf, "S 0 %u %u %u\\n", s, cls, ins); }',
               'fprintf(p24_logf, "S 0 %u %u %u\\n", s, cls, ins);\n'
               '    if (p27_allw) p27_slotseen(0u, s, ins); }',
               "p27-allw-s")

    lines = enc.split("\n")
    for anchor, t, slot, bit, leg in LEGS:
        hits = [i for i, ln in enumerate(lines) if anchor in ln]
        assert len(hits) == 1, f"p27-leg{leg}: anchor x{len(hits)}"
        ci = hits[0]
        assert "if (!p26_c && !p26_t)" in lines[ci], f"p27-leg{leg}: C shape"
        bi = ci - 1
        assert "int p26_t = " in lines[bi], f"p27-leg{leg}: B shape"
        di = ci + 1
        assert "else p26_tabskip++;" in lines[di], f"p27-leg{leg}: D shape"
        ind = lines[bi][:len(lines[bi]) - len(lines[bi].lstrip())]
        lines[bi] = (lines[bi] + "\n" + ind +
                     f"int p27_m = p27_slotseen({t}u, (unsigned){slot}, p26_v);\n" +
                     ind +
                     f"int p27_x = ((p27_slot1x & {bit}u) != 0u) && p27_m;")
        lines[ci] = lines[ci].replace("if (!p26_c && !p26_t)",
                                      "if (!p26_c && !p26_t && !p27_x)")
        lines[di] = lines[di].replace(
            "else p26_tabskip++;",
            f"else if (p27_x) p27_xskip[{leg}]++; else p26_tabskip++;")
    enc = "\n".join(lines)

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
