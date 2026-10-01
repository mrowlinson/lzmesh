#!/usr/bin/env python3
"""q2bmk: guard-hook probe (enc_p25.c + i5_flood !=0 guard census, read-only).

Adds p24_g{tot,pin,peek,pinpeek} counters at the 3 flood guard sites +
`g` COUNT line. Builds q2bprobe. Usage: python3 q2bmk.py (after mkp25.py).
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
INC = os.path.join(WT, "port", "include")
ENC_IN = os.path.join(HERE, "enc_p25.c")
DEC_CP = os.path.join(HERE, "dec_p25.c")
CLI_SRC = os.path.join(WT, "port", "src", "port_cli.c")
ENC_OUT = os.path.join(HERE, "enc_q2b.c")
PROBE = os.path.join(HERE, "q2bprobe")


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, f"{tag}: anchor x{n}, want 1"
    return src.replace(old, new, 1)


def main():
    enc = open(ENC_IN).read()
    enc = rep1(enc,
               "static unsigned long long p24_skipped = 0;",
               "static unsigned long long p24_skipped = 0;\n"
               "static unsigned long long p24_gtot = 0, p24_gpin = 0;\n"
               "static unsigned long long p24_gpeek = 0, p24_gpinpeek = 0;",
               "g-decl")
    enc = rep1(enc,
               '    fprintf(f, "tc\\t%llu\\t%llu\\t%llu\\n", p24_tceval,\n'
               '            p24_tcskip, p24_tcfire);',
               '    fprintf(f, "tc\\t%llu\\t%llu\\t%llu\\n", p24_tceval,\n'
               '            p24_tcskip, p24_tcfire);\n'
               '    fprintf(f, "g\\t%llu\\t%llu\\t%llu\\t%llu\\n", p24_gtot,\n'
               '            p24_gpin, p24_gpeek, p24_gpinpeek);',
               "g-emit")
    # h3 guard: value cur, tag p24_ts[s]
    enc = rep1(enc,
               "            uint32_t cur = small[s];\n"
               "            /* P23-MIRROR V5c: flood3 keeps pinned pos0 guard, drops",
               "            uint32_t cur = small[s];\n"
               "            { p24_gtot++; if (cur == 0u) p24_gpin++;\n"
               "              if (p24_ts[s] == 4u) p24_gpeek++;\n"
               "              if (cur == 0u && p24_ts[s] == 4u) p24_gpinpeek++; }\n"
               "            /* P23-MIRROR V5c: flood3 keeps pinned pos0 guard, drops",
               "g-h3")
    # h2 guard (flood2 trace disambiguates)
    enc = rep1(enc,
               '            if (big[s] != 0u) {\n'
               '                if (md->ho_trh)\n'
               '                    lzmesh_i5_tr(s, i, "flood2");',
               "            { unsigned p24_gv = big[s]; p24_gtot++;\n"
               "              if (p24_gv == 0u) p24_gpin++;\n"
               "              if (p24_tb[s] == 4u) p24_gpeek++;\n"
               "              if (p24_gv == 0u && p24_tb[s] == 4u) p24_gpinpeek++; }\n"
               '            if (big[s] != 0u) {\n'
               '                if (md->ho_trh)\n'
               '                    lzmesh_i5_tr(s, i, "flood2");',
               "g-h2")
    # h1 guard (flood1 trace disambiguates)
    enc = rep1(enc,
               '            if (big[s] != 0u) {\n'
               '                if (md->ho_trh)\n'
               '                    lzmesh_i5_tr(s, i, "flood1");',
               "            { unsigned p24_gv = big[s]; p24_gtot++;\n"
               "              if (p24_gv == 0u) p24_gpin++;\n"
               "              if (p24_tb[s] == 4u) p24_gpeek++;\n"
               "              if (p24_gv == 0u && p24_tb[s] == 4u) p24_gpinpeek++; }\n"
               '            if (big[s] != 0u) {\n'
               '                if (md->ho_trh)\n'
               '                    lzmesh_i5_tr(s, i, "flood1");',
               "g-h1")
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
