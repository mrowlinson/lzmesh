#!/usr/bin/env python3
"""mkp26: P26 delta probe (enc_p25.c + SPAN diet knobs + guard census).

Knobs (env, default OFF = byte-identical to p25probe):
  LZMESH_P26_SPANCOV=1  skip SPAN stores whose value was already stored
                        (global 1x/value coverage; q2c cov definition)
  LZMESH_P26_SPANTAB=m  skip SPAN stores by leg mask: 1=h3small 2=h2big
                        4=h1big (e.g. 6 = h3-only keep, 7 = NOSPAN)
  LZMESH_P26_FLOODTAB=m skip FLOOD stores by leg mask (same bits; 7 = NOFLOOD)
  LZMESH_P26_NOGUARD=1  flood guards forced open (always overwrite)
Read-only census (always on, COUNT lines):
  cov  <covskip> <tabskip>          skipped SPAN stores by cause
  fld  <fldskip> <nogpin>           skipped FLOOD stores + unblocked pins
  g26  <gtot> <gcls0..15> <gpincls0..15>
Builds p26probe. Usage: python3 mkp26.py (after mkp25.py).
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
ENC_OUT = os.path.join(HERE, "enc_p26.c")
PROBE = os.path.join(HERE, "p26probe")


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, f"{tag}: anchor x{n}, want 1"
    return src.replace(old, new, 1)


def main():
    enc = open(ENC_IN).read()

    # ---------- globals + env ----------
    enc = rep1(enc,
               "static unsigned long long p24_skipped = 0;",
               "static unsigned long long p24_skipped = 0;\n"
               "static int p26_spancov = 0;\n"
               "static unsigned p26_spantab = 0u;\n"
               "static unsigned char p26_seen[(size_t)1 << 21];\n"
               "static unsigned long long p26_covskip = 0;\n"
               "static unsigned long long p26_tabskip = 0;\n"
               "static unsigned p26_floodtab = 0u;\n"
               "static int p26_noguard = 0;\n"
               "static unsigned long long p26_fldskip = 0;\n"
               "static unsigned long long p26_nogpin = 0;\n"
               "static unsigned long long p26_gtot = 0;\n"
               "static unsigned long long p26_gcls[16] = {0};\n"
               "static unsigned long long p26_gpincls[16] = {0};",
               "p26-decl")
    enc = rep1(enc,
               '    { const char *e = getenv("LZMESH_P25_WONLY");',
               '    { const char *e = getenv("LZMESH_P26_SPANCOV");\n'
               '      p26_spancov = (e != NULL && *e != \'\\0\'\n'
               '                     && atoi(e) != 0) ? 1 : 0; }\n'
               '    { const char *e = getenv("LZMESH_P26_SPANTAB");\n'
               '      p26_spantab = (e != NULL && *e != \'\\0\')\n'
               '          ? (unsigned)atoi(e) : 0u; }\n'
               '    { const char *e = getenv("LZMESH_P26_FLOODTAB");\n'
               '      p26_floodtab = (e != NULL && *e != \'\\0\')\n'
               '          ? (unsigned)atoi(e) : 0u; }\n'
               '    { const char *e = getenv("LZMESH_P26_NOGUARD");\n'
               '      p26_noguard = (e != NULL && *e != \'\\0\'\n'
               '                     && atoi(e) != 0) ? 1 : 0; }\n'
               '    { const char *e = getenv("LZMESH_P25_WONLY");',
               "p26-env")
    enc = rep1(enc,
               '    fprintf(f, "tc\\t%llu\\t%llu\\t%llu\\n", p24_tceval,\n'
               '            p24_tcskip, p24_tcfire);',
               '    fprintf(f, "tc\\t%llu\\t%llu\\t%llu\\n", p24_tceval,\n'
               '            p24_tcskip, p24_tcfire);\n'
               '    fprintf(f, "cov\\t%llu\\t%llu\\n", p26_covskip, p26_tabskip);\n'
               '    fprintf(f, "fld\\t%llu\\t%llu\\n", p26_fldskip, p26_nogpin);\n'
               '    { unsigned u; fprintf(f, "g26\\t%llu", p26_gtot);\n'
               '      for (u = 0; u < 16u; u++) fprintf(f, "\\t%llu", p26_gcls[u]);\n'
               '      for (u = 0; u < 16u; u++) fprintf(f, "\\t%llu", p26_gpincls[u]);\n'
               '      fprintf(f, "\\n"); }',
               "p26-emit")

    # ---------- SPAN store wraps (cls 8 only) ----------
    # h3 small (mask bit 1)
    enc = rep1(enc,
               "{ small[s] = (uint32_t)i; p24_tagS(s, 8u, (unsigned)i); }",
               "{ unsigned p26_v = (unsigned)i; int p26_c = p26_spancov && p26_seen[p26_v];\n"
               "              int p26_t = (p26_spantab & 1u) != 0u;\n"
               "              if (!p26_c && !p26_t) { small[s] = (uint32_t)i; p24_tagS(s, 8u, p26_v); }\n"
               "              else if (p26_c) p26_covskip++; else p26_tabskip++;\n"
               "              if (p26_spancov) p26_seen[p26_v] = 1; }",
               "p26-span-s")
    # h2 big (mask bit 2)
    enc = rep1(enc,
               "{ big[s] = (uint32_t)i; p24_tagB(s, 8u, (unsigned)i); }",
               "{ unsigned p26_v = (unsigned)i; int p26_c = p26_spancov && p26_seen[p26_v];\n"
               "            int p26_t = (p26_spantab & 2u) != 0u;\n"
               "            if (!p26_c && !p26_t) { big[s] = (uint32_t)i; p24_tagB(s, 8u, p26_v); }\n"
               "            else if (p26_c) p26_covskip++; else p26_tabskip++;\n"
               "            if (p26_spancov) p26_seen[p26_v] = 1; }",
               "p26-span-b")
    # h1 big (mask bit 4)
    enc = rep1(enc,
               "{ big[s1] = (uint32_t)i; p24_tagB(s1, 8u, (unsigned)i); }",
               "{ unsigned p26_v = (unsigned)i; int p26_c = p26_spancov && p26_seen[p26_v];\n"
               "                int p26_t = (p26_spantab & 4u) != 0u;\n"
               "                if (!p26_c && !p26_t) { big[s1] = (uint32_t)i; p24_tagB(s1, 8u, p26_v); }\n"
               "                else if (p26_c) p26_covskip++; else p26_tabskip++;\n"
               "                if (p26_spancov) p26_seen[p26_v] = 1; }",
               "p26-span-b1")

    # ---------- FLOOD store wraps (cls 9, table-skip only) ----------
    enc = rep1(enc,
               "{ small[s] = (uint32_t)i; p24_tagS(s, 9u, (unsigned)i); }",
               "{ if (!(p26_floodtab & 1u)) { small[s] = (uint32_t)i;"
               " p24_tagS(s, 9u, (unsigned)i); } else p26_fldskip++; }",
               "p26-flood-s")
    enc = rep1(enc,
               'lzmesh_i5_tr(s, i, "flood2");\n'
               "                { big[s] = (uint32_t)i;"
               " p24_tagB(s, 9u, (unsigned)i); }",
               'lzmesh_i5_tr(s, i, "flood2");\n'
               "                { if (!(p26_floodtab & 2u)) { big[s] = (uint32_t)i;"
               " p24_tagB(s, 9u, (unsigned)i); } else p26_fldskip++; }",
               "p26-flood-b2")
    enc = rep1(enc,
               'lzmesh_i5_tr(s, i, "flood1");\n'
               "                { big[s] = (uint32_t)i;"
               " p24_tagB(s, 9u, (unsigned)i); }",
               'lzmesh_i5_tr(s, i, "flood1");\n'
               "                { if (!(p26_floodtab & 4u)) { big[s] = (uint32_t)i;"
               " p24_tagB(s, 9u, (unsigned)i); } else p26_fldskip++; }",
               "p26-flood-b1")

    # ---------- guard census: class of guard-read slot + pin class ----------
    enc = rep1(enc,
               "            uint32_t cur = small[s];\n"
               "            /* P23-MIRROR V5c: flood3 keeps pinned pos0 guard, drops",
               "            uint32_t cur = small[s];\n"
               "            { p26_gtot++; unsigned p26_gc = p24_ts[s];\n"
               "              if (p26_gc < 16u) { p26_gcls[p26_gc]++;\n"
               "                if (cur == 0u) p26_gpincls[p26_gc]++; } }\n"
               "            /* P23-MIRROR V5c: flood3 keeps pinned pos0 guard, drops",
               "p26-g-h3")
    enc = rep1(enc,
               '            if (big[s] != 0u) {\n'
               '                if (md->ho_trh)\n'
               '                    lzmesh_i5_tr(s, i, "flood2");',
               "            { unsigned p26_gv = big[s]; p26_gtot++;\n"
               "              unsigned p26_gc = p24_tb[s];\n"
               "              if (p26_gc < 16u) { p26_gcls[p26_gc]++;\n"
               "                if (p26_gv == 0u) p26_gpincls[p26_gc]++; } }\n"
               '            if (big[s] != 0u) {\n'
               '                if (md->ho_trh)\n'
               '                    lzmesh_i5_tr(s, i, "flood2");',
               "p26-g-h2")
    enc = rep1(enc,
               '            if (big[s] != 0u) {\n'
               '                if (md->ho_trh)\n'
               '                    lzmesh_i5_tr(s, i, "flood1");',
               "            { unsigned p26_gv = big[s]; p26_gtot++;\n"
               "              unsigned p26_gc = p24_tb[s];\n"
               "              if (p26_gc < 16u) { p26_gcls[p26_gc]++;\n"
               "                if (p26_gv == 0u) p26_gpincls[p26_gc]++; } }\n"
               '            if (big[s] != 0u) {\n'
               '                if (md->ho_trh)\n'
               '                    lzmesh_i5_tr(s, i, "flood1");',
               "p26-g-h1")

    # ---------- NOGUARD knob (force guards open; count unblocked pins) ----------
    enc = rep1(enc,
               "if (cur != 0u) {",
               "if (p26_noguard || cur != 0u) {"
               " if (p26_noguard && cur == 0u) p26_nogpin++;",
               "p26-nog-h3")
    enc = rep1(enc,
               'if (big[s] != 0u) {\n'
               '                if (md->ho_trh)\n'
               '                    lzmesh_i5_tr(s, i, "flood2");',
               'if (p26_noguard || big[s] != 0u) {'
               ' if (p26_noguard && big[s] == 0u) p26_nogpin++;\n'
               '                if (md->ho_trh)\n'
               '                    lzmesh_i5_tr(s, i, "flood2");',
               "p26-nog-h2")
    enc = rep1(enc,
               'if (big[s] != 0u) {\n'
               '                if (md->ho_trh)\n'
               '                    lzmesh_i5_tr(s, i, "flood1");',
               'if (p26_noguard || big[s] != 0u) {'
               ' if (p26_noguard && big[s] == 0u) p26_nogpin++;\n'
               '                if (md->ho_trh)\n'
               '                    lzmesh_i5_tr(s, i, "flood1");',
               "p26-nog-h1")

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
