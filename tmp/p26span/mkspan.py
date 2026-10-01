#!/usr/bin/env python3
"""p26-span independent SPAN-coverage pin-sweep probe builder.

Independent of memo's mkp25.py: built from base port sources with minimal
env-gated trim knobs at the i5_span store sites + flood-guard site.
port/ untouched (copies only).

Knobs (env):
  LZMESH_P26S_NOSPAN=1   skip ALL SPAN stores (h3+h2+h1)
  LZMESH_P26S_NOH3=1     skip SPAN h3 (small) stores only
  LZMESH_P26S_NOH2=1     skip SPAN h2 (big) stores only
  LZMESH_P26S_NOH1=1     skip SPAN h1-mirror (big) stores only
  (combinations compose: H3ONLY=NOH2+NOH1, H2ONLY=NOH3+NOH1, H1ONLY=NOH3+NOH2)
  LZMESH_P26S_FLOODNOGUARD=1  flood ignores pinned-pos0 guard (unconditional;
                             tests guard load-bearing; predict DIV on s13/s16)
  LZMESH_P26S_NOFLOOD=1      skip ALL FLOOD stores (guard semantics bypassed)
  LZMESH_P26S_NOFH3=1        skip FLOOD h3 (small) stores only
  LZMESH_P26S_NOFH2=1        skip FLOOD h2 (big) stores only
  LZMESH_P26S_NOFH1=1        skip FLOOD h1-mirror (big) stores only
Knob-off must be byte-identical to base build (neutrality gate).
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
ENC_CP = os.path.join(HERE, "enc_span.c")
BASE_CLI = os.path.join(HERE, "span_base_cli")
SPAN_CLI = os.path.join(HERE, "span_cli")


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, f"{tag}: anchor x{n}, want 1"
    return src.replace(old, new, 1)


def repN(src, old, new, want, tag):
    n = src.count(old)
    assert n == want, f"{tag}: anchor x{n}, want {want}"
    return src.replace(old, new)


def spanof(src, start_anchor, end_anchor, tag):
    a = src.index(start_anchor)
    b = src.index(end_anchor, a + len(start_anchor))
    return a, b, src[a:b]


def main():
    enc = open(ENC_SRC).read()

    # 1. Globals + constructor after stdlib include.
    enc = rep1(
        enc,
        "#include <stdlib.h>",
        "#include <stdlib.h>\n"
        "/* P26S-SPAN: independent coverage-trim knobs (span-lane owned). */\n"
        "static int p26s_nospan = 0;\n"
        "static int p26s_noh3 = 0;\n"
        "static int p26s_noh2 = 0;\n"
        "static int p26s_noh1 = 0;\n"
        "static int p26s_floodnoguard = 0;\n"
        "static int p26s_noflood = 0;\n"
        "static int p26s_nofh3 = 0;\n"
        "static int p26s_nofh2 = 0;\n"
        "static int p26s_nofh1 = 0;\n"
        "__attribute__((constructor)) static void p26s_open(void) {\n"
        "    const char *a = getenv(\"LZMESH_P26S_NOSPAN\");\n"
        "    const char *b = getenv(\"LZMESH_P26S_NOH3\");\n"
        "    const char *c = getenv(\"LZMESH_P26S_NOH2\");\n"
        "    const char *d = getenv(\"LZMESH_P26S_NOH1\");\n"
        "    const char *e = getenv(\"LZMESH_P26S_FLOODNOGUARD\");\n"
        "    p26s_nospan = (a != NULL && *a != '\\0' && atoi(a) != 0);\n"
        "    p26s_noh3 = (b != NULL && *b != '\\0' && atoi(b) != 0);\n"
        "    p26s_noh2 = (c != NULL && *c != '\\0' && atoi(c) != 0);\n"
        "    p26s_noh1 = (d != NULL && *d != '\\0' && atoi(d) != 0);\n"
        "    p26s_floodnoguard = (e != NULL && *e != '\\0' && atoi(e) != 0);\n"
        "    { const char *f = getenv(\"LZMESH_P26S_NOFLOOD\");\n"
        "      p26s_noflood = (f != NULL && *f != '\\0' && atoi(f) != 0); }\n"
        "    { const char *g = getenv(\"LZMESH_P26S_NOFH3\");\n"
        "      p26s_nofh3 = (g != NULL && *g != '\\0' && atoi(g) != 0); }\n"
        "    { const char *h = getenv(\"LZMESH_P26S_NOFH2\");\n"
        "      p26s_nofh2 = (h != NULL && *h != '\\0' && atoi(h) != 0); }\n"
        "    { const char *k = getenv(\"LZMESH_P26S_NOFH1\");\n"
        "      p26s_nofh1 = (k != NULL && *k != '\\0' && atoi(k) != 0); }\n"
        "}\n",
        "span-globals",
    )

    # 2. Gate the three SPAN store sites (scope to i5_span fn).
    a, b, ssp = spanof(enc, "static void lzmesh_i5_span",
                       "/* I5 flood (L9)", "sspan")
    ssp = rep1(ssp, "            small[s] = (uint32_t)i;",
               "            if (!(p26s_nospan || p26s_noh3)) small[s] = (uint32_t)i;",
               "span-s3")
    ssp = rep1(ssp, "            big[s] = (uint32_t)i;",
               "            if (!(p26s_nospan || p26s_noh2)) big[s] = (uint32_t)i;",
               "span-s2")
    ssp = rep1(ssp, "                big[s1] = (uint32_t)i;",
               "                if (!(p26s_nospan || p26s_noh1)) big[s1] = (uint32_t)i;",
               "span-s1")
    enc = enc[:a] + ssp + enc[b:]

    # 3. Flood guard knob (scope to i5_flood fn): unconditional when armed.
    a, b, fsp = spanof(enc, "static size_t lzmesh_i5_flood",
                       "/* I5 walk-skip backfill", "fspan")
    fsp = rep1(fsp, "            if (cur != 0u) {",
               "            if (cur != 0u || p26s_floodnoguard) {",
               "flood-g3")
    fsp = repN(fsp, "            if (big[s] != 0u) {",
               "            if (big[s] != 0u || p26s_floodnoguard) {",
               2, "flood-g2g1")
    fsp = rep1(fsp, '"flood3");\n                small[s] = (uint32_t)i;',
               '"flood3");\n                if (!(p26s_noflood || p26s_nofh3)) small[s] = (uint32_t)i;',
               "flood-s3")
    fsp = rep1(fsp, '"flood2");\n                big[s] = (uint32_t)i;',
               '"flood2");\n                if (!(p26s_noflood || p26s_nofh2)) big[s] = (uint32_t)i;',
               "flood-s2")
    fsp = rep1(fsp, '"flood1");\n                big[s] = (uint32_t)i;',
               '"flood1");\n                if (!(p26s_noflood || p26s_nofh1)) big[s] = (uint32_t)i;',
               "flood-s1")
    enc = enc[:a] + fsp + enc[b:]

    open(ENC_CP, "w").write(enc)

    cc = os.environ.get("CC", "cc")
    base_cmd = [cc, "-O2", "-std=c11", "-Wall", "-Wextra", "-I", INC, "-o",
                BASE_CLI, ENC_SRC, DEC_SRC, CLI_SRC]
    print("CC span_base_cli", flush=True)
    p = subprocess.run(base_cmd, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE)
    if p.returncode != 0:
        sys.exit("BASE BUILD FAIL:\n" + p.stderr.decode()[-3000:])
    if p.stderr:
        print("base warnings:\n" + p.stderr.decode()[-1000:], flush=True)
    diet_cmd = [cc, "-O2", "-std=c11", "-Wall", "-Wextra", "-I", INC, "-o",
                SPAN_CLI, ENC_CP, DEC_SRC, CLI_SRC]
    print("CC span_cli", flush=True)
    p = subprocess.run(diet_cmd, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE)
    if p.returncode != 0:
        sys.exit("SPAN BUILD FAIL:\n" + p.stderr.decode()[-3000:])
    if p.stderr:
        print("span warnings:\n" + p.stderr.decode()[-1000:], flush=True)
    print("BUILT span_base_cli + span_cli", flush=True)


if __name__ == "__main__":
    sys.exit(main())
