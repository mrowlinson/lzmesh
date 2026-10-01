#!/usr/bin/env python3
"""p21-parse census: per-position finder op counters on a COPY of port sources.

Builds tmp/p21parse/p21count from COPIES (port/ untouched):
  enc_count.c : lzmesh_enc.c + finder op counters to $LZMESH_COUNT (TSV, dtor).
Links with stock lzmesh_dec.c + port_cli.c (unchanged).

Byte-identity gate: p21count enc bytes must equal port_cli on all inputs.
Counts are deterministic (same bytes -> same counts, any box).
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# HERE may be <wt>/tmp/p21parse or the Air job copy <job>/p21parse.
CANDS = [os.path.abspath(os.path.join(HERE, "..", "..")),
         os.path.abspath(os.path.join(HERE, ".."))]
WT = next((c for c in CANDS
           if os.path.exists(os.path.join(c, "port", "src", "lzmesh_enc.c"))),
          CANDS[0])
ENC_SRC = os.path.join(WT, "port", "src", "lzmesh_enc.c")
DEC_SRC = os.path.join(WT, "port", "src", "lzmesh_dec.c")
CLI_SRC = os.path.join(WT, "port", "src", "port_cli.c")
INC = os.path.join(WT, "port", "include")
ENC_CP = os.path.join(HERE, "enc_count.c")
PROBE = os.path.join(HERE, "p21count")


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, "%s: anchor x%d, want 1" % (tag, n)
    return src.replace(old, new, 1)


def repN(src, old, new, want, tag):
    n = src.count(old)
    assert n == want, "%s: anchor x%d, want %d" % (tag, n, want)
    return src.replace(old, new)


GLOBALS = """#include <stdlib.h>
static unsigned long long p21c_pos=0,p21c_rep=0,p21c_rep_ext=0,p21c_rep_extb=0,
    p21c_s1=0,p21c_s2=0,p21c_s3=0,p21c_s1h=0,p21c_s2h=0,p21c_s3h=0,
    p21c_s1b=0,p21c_s2b=0,p21c_s3b=0,p21c_heq=0,p21c_heq_pass=0,
    p21c_store=0,p21c_storeb=0,p21c_i5d=0,p21c_lazy1r=0,p21c_lazy1h=0,
    p21c_lazy2=0;
__attribute__((destructor)) static void p21c_dump(void) {
    const char *p = getenv("LZMESH_COUNT");
    FILE *f;
    if (p == NULL || *p == '\\0') return;
    f = fopen(p, "w");
    if (f == NULL) return;
    fprintf(f, "pos\\t%llu\\nrep\\t%llu\\nrep_ext\\t%llu\\nrep_extb\\t%llu\\n"
        "s1\\t%llu\\ns2\\t%llu\\ns3\\t%llu\\n"
        "s1h\\t%llu\\ns2h\\t%llu\\ns3h\\t%llu\\n"
        "s1b\\t%llu\\ns2b\\t%llu\\ns3b\\t%llu\\n"
        "heq\\t%llu\\nheq_pass\\t%llu\\n"
        "store\\t%llu\\nstoreb\\t%llu\\ni5d\\t%llu\\n"
        "lazy1r\\t%llu\\nlazy1h\\t%llu\\nlazy2\\t%llu\\n",
        p21c_pos,p21c_rep,p21c_rep_ext,p21c_rep_extb,
        p21c_s1,p21c_s2,p21c_s3,p21c_s1h,p21c_s2h,p21c_s3h,
        p21c_s1b,p21c_s2b,p21c_s3b,p21c_heq,p21c_heq_pass,
        p21c_store,p21c_storeb,p21c_i5d,
        p21c_lazy1r,p21c_lazy1h,p21c_lazy2);
    fclose(f);
}"""


def main():
    enc = open(ENC_SRC).read()
    enc = rep1(enc, "#include <stdlib.h>", GLOBALS, "globals")
    # parse-loop positions (= u37_best parse-loop evals)
    enc = rep1(enc,
               "        chave = lzmesh_u37_best(src, size, pos, head, prev, big, small,",
               "        p21c_pos++;\n"
               "        chave = lzmesh_u37_best(src, size, pos, head, prev, big, small,",
               "pos")
    # rep_best calls + rep-path extends
    enc = rep1(enc,
               "                               uint32_t *blen, uint32_t *bdist, int level,\n"
               "                               int relax) {\n"
               "    unsigned j;\n"
               "    if (!lzmesh_u37_elig(pos, size, relax))",
               "                               uint32_t *blen, uint32_t *bdist, int level,\n"
               "                               int relax) {\n"
               "    unsigned j;\n"
               "    p21c_rep++;\n"
               "    if (!lzmesh_u37_elig(pos, size, relax))",
               "rep")
    enc = rep1(enc,
               "        ln = lzmesh_u37_extend(src, size, pos, qq, need);",
               "        { p21c_rep_ext++; ln = lzmesh_u37_extend(src, size, pos, qq, need); "
               "p21c_rep_extb += ln; }",
               "rep-ext")
    # cascade probes (h1/h2 x2: slot_best + i4_tier which is L5-only => 0 on L9)
    enc = repN(enc,
               "        q = big[lzmesh_u2_h1(p11_fused",
               "        p21c_s1++;\n        q = big[lzmesh_u2_h1(p11_fused",
               2, "s1")
    enc = repN(enc,
               "        q = big[lzmesh_u2_h2(p11_fused",
               "        p21c_s2++;\n        q = big[lzmesh_u2_h2(p11_fused",
               2, "s2")
    enc = rep1(enc,
               "        q = small[s];",
               "        p21c_s3++;\n        q = small[s];",
               "s3")
    # cascade extends (per-leg need tail)
    enc = rep1(enc,
               "            uint32_t ln = lzmesh_u37_extend(src, size, pos, (size_t)q,\n"
               "                                            7u);",
               "            uint32_t ln; p21c_s1h++;\n"
               "            ln = lzmesh_u37_extend(src, size, pos, (size_t)q, 7u); "
               "p21c_s1b += ln;",
               "s1h")
    enc = rep1(enc,
               "            uint32_t ln = lzmesh_u37_extend(src, size, pos, (size_t)q,\n"
               "                                            5u);",
               "            uint32_t ln; p21c_s2h++;\n"
               "            ln = lzmesh_u37_extend(src, size, pos, (size_t)q, 5u); "
               "p21c_s2b += ln;",
               "s2h")
    enc = rep1(enc,
               "            uint32_t ln = lzmesh_u37_extend(src, size, pos, (size_t)q,\n"
               "                                            3u);",
               "            uint32_t ln; p21c_s3h++;\n"
               "            ln = lzmesh_u37_extend(src, size, pos, (size_t)q, 3u); "
               "p21c_s3b += ln;",
               "s3h")
    # head_eq calls + passes
    enc = rep1(enc,
               "static int lzmesh_u2_head_eq(const uint8_t *a, const uint8_t *b, unsigned n) {\n"
               "    /* P5-W3: word compares, early exit on mismatch (the hot probe case).",
               "static int lzmesh_u2_head_eq(const uint8_t *a, const uint8_t *b, unsigned n) {\n"
               "    p21c_heq++;\n"
               "    /* P5-W3: word compares, early exit on mismatch (the hot probe case).",
               "heq")
    enc = rep1(enc,
               "    if (n == 1u && *a != *b)\n        return 0;\n    return 1;",
               "    if (n == 1u && *a != *b)\n        return 0;\n    p21c_heq_pass++;\n    return 1;",
               "heq-pass")
    # stores
    enc = rep1(enc,
               "                                unsigned hb) {\n"
               "    /* P11-WINS: one u64 load feeds all three tiers",
               "                                unsigned hb) {\n"
               "    p21c_store++;\n"
               "    /* P11-WINS: one u64 load feeds all three tiers",
               "store")
    enc = rep1(enc,
               "    /* P11-WINS: fused u64 (see g6_store). */",
               "    p21c_storeb++;\n    /* P11-WINS: fused u64 (see g6_store). */",
               "storeb")
    # i5_direct (L9 visit-store path)
    enc = rep1(enc,
               "                             const unsigned char *i5m,\n"
               "                             const unsigned char *i5ts) {\n"
               "    if (pos + 3u <= size) {",
               "                             const unsigned char *i5m,\n"
               "                             const unsigned char *i5ts) {\n"
               "    p21c_i5d++;\n"
               "    if (pos + 3u <= size) {",
               "i5d")
    # lazy challengers
    enc = rep1(enc,
               "            r0have = lzmesh_u37_rep_best(src, size, pos + 1u, recent, 1u,",
               "            p21c_lazy1r++;\n"
               "            r0have = lzmesh_u37_rep_best(src, size, pos + 1u, recent, 1u,",
               "lazy1r")
    enc = rep1(enc,
               "                hhave = lzmesh_u37_slot_best(src, size, pos + 1u, big,",
               "                p21c_lazy1h++;\n"
               "                hhave = lzmesh_u37_slot_best(src, size, pos + 1u, big,",
               "lazy1h")
    enc = repN(enc,
               "lzmesh_u37_rep_best(src, size, pos + 2u, recent, 1u,",
               "p21c_lazy2++, lzmesh_u37_rep_best(src, size, pos + 2u, recent, 1u,",
               2, "lazy2")
    open(ENC_CP, "w").write(enc)
    # NOTE: lazy2 comma-injection: call sites are `if (lzmesh_u37_rep_best(...`
    # so `if (p21c_lazy2++, lzmesh_...` stays a valid condition. Verify below.
    cc = os.environ.get("CC", "cc")
    cflags = ["-O2", "-std=c11", "-I" + INC]
    r = subprocess.run([cc] + cflags + ["-o", PROBE, ENC_CP, DEC_SRC, CLI_SRC])
    assert r.returncode == 0, "build failed"
    print("built %s from %s" % (PROBE, WT))


if __name__ == "__main__":
    sys.exit(main())
