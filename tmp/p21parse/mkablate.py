#!/usr/bin/env python3
"""p21-parse ablations: timing-only VARIANT copies of port sources (port/ untouched).

Variants (each a full enc-copy; bytes EXPECTED to diverge except V0):
  V0     stock copy (control: must be byte-IDENT + time ~= stock)
  Vnoext u37_extend stubbed -> need (extend cost + downstream take change)
  Vnorep rep_best -> miss always (rep-path cost + downstream)
  Vnolazy lazy challenger block skipped (take cur always; lazy + peek cost)
  Vnoh1  h1 cascade leg skipped (h1-query cost + downstream h2/h3 shift)

Build: python3 mkablate.py  (needs vtime.c beside it; CC, -O2 -std=c11)
Run: ./vtime-V<X> <text-256k.bin> <out.e09>  -> TSV med/min + out size.
NON-GATE bed: outputs intentionally non-identical (except V0); timing only.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CANDS = [os.path.abspath(os.path.join(HERE, "..", "..")),
         os.path.abspath(os.path.join(HERE, ".."))]
WT = next((c for c in CANDS
           if os.path.exists(os.path.join(c, "port", "src", "lzmesh_enc.c"))),
          CANDS[0])
ENC_SRC = os.path.join(WT, "port", "src", "lzmesh_enc.c")
DEC_SRC = os.path.join(WT, "port", "src", "lzmesh_dec.c")
INC = os.path.join(WT, "port", "include")
VTIME = os.path.join(HERE, "vtime.c")


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, "%s: anchor x%d, want 1" % (tag, n)
    return src.replace(old, new, 1)


def repN(src, old, new, want, tag):
    n = src.count(old)
    assert n == want, "%s: anchor x%d, want %d" % (tag, n, want)
    return src.replace(old, new)


def v_noext(src):
    src = rep1(src,
               "        return lzmesh_u37_extend_neon(src, size, pos, q, need);",
               "        return need; /* P21-ABLATE noext */", "noext-neon")
    src = rep1(src,
               "    return lzmesh_u37_extend_scalar(src, size, pos, q, need);",
               "    return need; /* P21-ABLATE noext */", "noext-scalar")
    return src


def v_norep(src):
    return rep1(src,
                "                               int relax) {\n"
                "    unsigned j;\n"
                "    if (!lzmesh_u37_elig(pos, size, relax))",
                "                               int relax) {\n"
                "    unsigned j;\n"
                "    (void)j; return 0; /* P21-ABLATE norep */\n"
                "    if (!lzmesh_u37_elig(pos, size, relax))",
                "norep")


def v_nolazy(src):
    return rep1(src,
                "        if (chave && !cis_rep && !lzmesh_m1_long_take(level, clen)",
                "        if (0 && chave && !cis_rep && !lzmesh_m1_long_take(level, clen) "
                "/* P21-ABLATE nolazy */",
                "nolazy")


def v_noh1(src):
    return repN(src,
                "    if (pos + 7u <= size) {",
                "    if (0 && pos + 7u <= size) { /* P21-ABLATE noh1 */",
                2, "noh1")


VARIANTS = [("V0", lambda s: s), ("Vnoext", v_noext), ("Vnorep", v_norep),
            ("Vnolazy", v_nolazy), ("Vnoh1", v_noh1)]


def main():
    base = open(ENC_SRC).read()
    cc = os.environ.get("CC", "cc")
    cflags = ["-O2", "-std=c11", "-I" + INC]
    for name, fn in VARIANTS:
        cp = os.path.join(HERE, "enc_%s.c" % name.lower())
        out = os.path.join(HERE, "vtime-%s" % name)
        open(cp, "w").write(fn(base))
        r = subprocess.run([cc] + cflags + ["-o", out, cp, DEC_SRC, VTIME])
        assert r.returncode == 0, "build %s failed" % name
        print("built %s" % out)


if __name__ == "__main__":
    sys.exit(main())
