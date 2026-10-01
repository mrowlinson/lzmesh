#!/usr/bin/env python3
"""p25-diet independent NOPEEK re-derivation probe builder.

Independent of memo's mkp25.py: built from base port sources with a minimal
env-gated trim knob at the T4 peek-store site. port/ untouched (copies only).

Knobs (env):
  LZMESH_P25D_NOPEEK=1    skip ALL T4 peek direct-stores (full NOPEEK)
  LZMESH_P25D_NC=1        skip peek stores on cur-win (!chal_win) only
  LZMESH_P25D_CW=1        skip peek stores on chal-win (chal_win) only
  LZMESH_P25D_TCEXT=1     extend stock TC skip to near-rep (chal_win &&
                          cis_rep at any cdist, not just cdist>19)
Semantics match the memo sweep shapes (full/nc/cw) for cross-check; TCEXT
tests the "TC-residual is trimmable" hypothesis (predict: DIVs).
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
ENC_SRC = os.path.join(WT, "port", "src", "lzmesh_enc.c")
DEC_SRC = os.path.join(WT, "port", "src", "lzmesh_dec.c")
CLI_SRC = os.path.join(WT, "port", "src", "port_cli.c")
INC = os.path.join(WT, "port", "include")
ENC_CP = os.path.join(HERE, "enc_diet.c")
BASE_CLI = os.path.join(HERE, "diet_base_cli")
DIET_CLI = os.path.join(HERE, "diet_cli")


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, f"{tag}: anchor x{n}, want 1"
    return src.replace(old, new, 1)


def main():
    enc = open(ENC_SRC).read()

    # 1. Globals + constructor after stdlib include.
    enc = rep1(
        enc,
        "#include <stdlib.h>",
        "#include <stdlib.h>\n"
        "/* P25D-DIET: independent NOPEEK trim knob (diet-lane owned). */\n"
        "static int p25d_nopeek = 0;\n"
        "static int p25d_nc = 0;\n"
        "static int p25d_cw = 0;\n"
        "static int p25d_tcext = 0;\n"
        "__attribute__((constructor)) static void p25d_open(void) {\n"
        "    const char *a = getenv(\"LZMESH_P25D_NOPEEK\");\n"
        "    const char *b = getenv(\"LZMESH_P25D_NC\");\n"
        "    const char *c = getenv(\"LZMESH_P25D_CW\");\n"
        "    const char *d = getenv(\"LZMESH_P25D_TCEXT\");\n"
        "    p25d_nopeek = (a != NULL && *a != '\\0' && atoi(a) != 0);\n"
        "    p25d_nc = (b != NULL && *b != '\\0' && atoi(b) != 0);\n"
        "    p25d_cw = (c != NULL && *c != '\\0' && atoi(c) != 0);\n"
        "    p25d_tcext = (d != NULL && *d != '\\0' && atoi(d) != 0);\n"
        "}\n"
        "static int p25d_skip_peek(int chal_win, int cis_rep,\n"
        "                          unsigned cdist) {\n"
        "    (void)cdist;\n"
        "    if (p25d_nopeek)\n"
        "        return 1;\n"
        "    if (p25d_nc && !chal_win)\n"
        "        return 1;\n"
        "    if (p25d_cw && chal_win)\n"
        "        return 1;\n"
        "    if (p25d_tcext && chal_win && cis_rep)\n"
        "        return 1;\n"
        "    return 0;\n"
        "}",
        "diet-globals",
    )

    # 2. Gate the T4 peek-store block. Anchor: the TC comment tail + if head.
    old_if = (
        "            if (level == 9 && lzmesh_t4_peek_on() && pos != f3_pp + 1u\n"
        "                && !(lzmesh_tc_peekrep_on() && chal_win && cis_rep\n"
        "                     && cdist > 19u)) {\n"
    )
    new_if = (
        "            if (level == 9 && lzmesh_t4_peek_on() && pos != f3_pp + 1u\n"
        "                && !(lzmesh_tc_peekrep_on() && chal_win && cis_rep\n"
        "                     && cdist > 19u)\n"
        "                && !p25d_skip_peek(chal_win, cis_rep, cdist)) {\n"
    )
    enc = rep1(enc, old_if, new_if, "diet-peek-gate")

    open(ENC_CP, "w").write(enc)

    cc = os.environ.get("CC", "cc")
    base_cmd = [cc, "-O2", "-std=c11", "-Wall", "-Wextra", "-I", INC, "-o",
                BASE_CLI, ENC_SRC, DEC_SRC, CLI_SRC]
    print("CC diet_base_cli", flush=True)
    p = subprocess.run(base_cmd, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE)
    if p.returncode != 0:
        sys.exit("BASE BUILD FAIL:\n" + p.stderr.decode()[-3000:])
    diet_cmd = [cc, "-O2", "-std=c11", "-Wall", "-Wextra", "-I", INC, "-o",
                DIET_CLI, ENC_CP, DEC_SRC, CLI_SRC]
    print("CC diet_cli", flush=True)
    p = subprocess.run(diet_cmd, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE)
    if p.returncode != 0:
        sys.exit("DIET BUILD FAIL:\n" + p.stderr.decode()[-3000:])
    print("BUILT diet_base_cli + diet_cli", flush=True)


if __name__ == "__main__":
    sys.exit(main())
