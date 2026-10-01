#!/usr/bin/env python3
"""p20-memo1 Q3 instruments: decoder match-dump + encoder op-counters.

Builds tmp/p20m1/p20probe from COPIES of port sources (port/ untouched):
  dec_dump.c : lzmesh_dec.c + per-token "M wtot wpre dist take sel" to $LZMESH_DUMP
               + per-COMP-block "B wtot ds" header lines.
  enc_count.c: lzmesh_enc.c + op counters to $LZMESH_COUNT (TSV, destructor).
Links both with port/src/port_cli.c (stdio enc/dec plumbing, unchanged).

Byte-identity gate: p20probe enc/dec bytes must equal port_cli on all beds.
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
ENC_SRC = os.path.join(WT, "port", "src", "lzmesh_enc.c")
DEC_SRC = os.path.join(WT, "port", "src", "lzmesh_dec.c")
CLI_SRC = os.path.join(WT, "port", "src", "port_cli.c")
INC = os.path.join(WT, "port", "include")
ENC_CP = os.path.join(HERE, "enc_count.c")
DEC_CP = os.path.join(HERE, "dec_dump.c")
PROBE = os.path.join(HERE, "p20probe")


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, f"{tag}: anchor x{n}, want 1"
    return src.replace(old, new, 1)


def main():
    enc = open(ENC_SRC).read()
    dec = open(DEC_SRC).read()

    # ---------- dec_dump.c ----------
    dec = rep1(dec, '#include "lzmesh.h"',
               '#include "lzmesh.h"\n#include <stdio.h>\n#include <stdlib.h>',
               "dec-includes")
    dec = rep1(dec, '/* P3-N2: NEON match-copy fast path switch.',
               'static FILE *lz_dump_f = NULL;\n'
               '__attribute__((constructor)) static void lz_dump_open(void) {\n'
               '    const char *p = getenv("LZMESH_DUMP");\n'
               '    if (p != NULL && *p != \'\\0\') lz_dump_f = fopen(p, "w");\n'
               '}\n'
               '__attribute__((destructor)) static void lz_dump_close(void) {\n'
               '    if (lz_dump_f != NULL) fclose(lz_dump_f);\n'
               '}\n'
               '/* P3-N2: NEON match-copy fast path switch.',
               "dec-globals")
    dec = rep1(dec,
               "                               int is_first_block, int *cap_hit) {\n"
               "    uint32_t modes;",
               "                               int is_first_block, int *cap_hit) {\n"
               "    uint32_t modes;\n"
               "    if (lz_dump_f != NULL)\n"
               '        fprintf(lz_dump_f, "B %lu %u\\n", (unsigned long)w_tot, ds);',
               "dec-blockhdr")
    dec = rep1(dec,
               "        lz_u3_match_copy(dst, w_tot + wblk, d, take);\n"
               "        wblk += take;",
               "        { size_t wpre = wblk;\n"
               "        lz_u3_match_copy(dst, w_tot + wblk, d, take);\n"
               "        if (lz_dump_f != NULL)\n"
               '            fprintf(lz_dump_f, "M %lu %lu %u %lu %u\\n",\n'
               "                    (unsigned long)w_tot, (unsigned long)wpre,\n"
               "                    d, (unsigned long)take, sel);\n"
               "        wblk += take; }",
               "dec-matchlog")
    open(DEC_CP, "w").write(dec)

    # ---------- enc_count.c ----------
    enc = rep1(enc, '#include <stdlib.h>',
               '#include <stdlib.h>\n'
               'static unsigned long long p20c_best=0,p20c_rep=0,p20c_rep_hit=0,\n'
               '    p20c_slot=0,p20c_h1=0,p20c_h2=0,p20c_h3=0,p20c_w9win=0,\n'
               '    p20c_w9steps=0,p20c_ext_calls=0,p20c_ext_bytes=0,\n'
               '    p20c_catchup=0,p20c_store=0,p20c_per12c=0,p20c_per12b=0,\n'
               '    p20c_per18c=0,p20c_per18b=0,p20c_parse=0,p20c_tab=0;\n'
               '__attribute__((destructor)) static void p20c_dump(void) {\n'
               '    const char *p = getenv("LZMESH_COUNT");\n'
               '    FILE *f;\n'
               '    if (p == NULL || *p == \'\\0\') return;\n'
               '    f = fopen(p, "w");\n'
               '    if (f == NULL) return;\n'
               '    fprintf(f, "best\\t%llu\\nrep\\t%llu\\nrep_hit\\t%llu\\n"\n'
               '        "slot\\t%llu\\nh1\\t%llu\\nh2\\t%llu\\nh3\\t%llu\\n"\n'
               '        "w9win\\t%llu\\nw9steps\\t%llu\\n"\n'
               '        "ext_calls\\t%llu\\next_bytes\\t%llu\\n"\n'
               '        "catchup\\t%llu\\nstore\\t%llu\\n"\n'
               '        "per12c\\t%llu\\nper12b\\t%llu\\nper18c\\t%llu\\nper18b\\t%llu\\n"\n'
               '        "parse\\t%llu\\ntab\\t%llu\\n",\n'
               '        p20c_best,p20c_rep,p20c_rep_hit,p20c_slot,\n'
               '        p20c_h1,p20c_h2,p20c_h3,p20c_w9win,p20c_w9steps,\n'
               '        p20c_ext_calls,p20c_ext_bytes,p20c_catchup,p20c_store,\n'
               '        p20c_per12c,p20c_per12b,p20c_per18c,p20c_per18b,\n'
               '        p20c_parse,p20c_tab);\n'
               '    fclose(f);\n'
               '}',
               "enc-globals")
    # extend scalar: calls + bytes (slice to scalar fn span)
    xs = enc.index("static uint32_t lzmesh_u37_extend_scalar(")
    xe = enc.index("#if defined(__ARM_NEON)", xs)
    xspan = enc[xs:xe]
    xspan = rep1(xspan, "    uint32_t len = need;",
                 "    uint32_t len = need;\n    p20c_ext_calls++;",
                 "enc-ext-scalar-head")
    xspan = rep1(xspan,
                 "    while (len < max && src[pos + len] == src[q + len])\n"
                 "        len++;\n"
                 "    return len;",
                 "    while (len < max && src[pos + len] == src[q + len])\n"
                 "        len++;\n"
                 "    p20c_ext_bytes += (unsigned long long)(len - need);\n"
                 "    return len;",
                 "enc-ext-scalar-tail")
    enc = enc[:xs] + xspan + enc[xe:]
    # extend neon: patch within function span (4 return sites)
    ns = enc.index("static uint32_t lzmesh_u37_extend_neon(")
    ne = enc.index("static int lzmesh_p3_scalar_on(void)")
    nspan = enc[ns:ne]
    assert nspan.count("uint32_t len = need;") == 1
    nspan = nspan.replace("uint32_t len = need;",
                          "uint32_t len = need;\n    p20c_ext_calls++;", 1)
    assert nspan.count("    if (len >= max)\n        return len;") == 1
    # early return: 0 bytes
    nspan = nspan.replace("    if (len >= max)\n        return len;",
                          "    if (len >= max)\n        return len;", 1)
    assert nspan.count("return len + (uint32_t)(__builtin_ctzll(~lo) >> 3);") == 1
    nspan = nspan.replace(
        "return len + (uint32_t)(__builtin_ctzll(~lo) >> 3);",
        "return (p20c_ext_bytes += (unsigned long long)(__builtin_ctzll(~lo) >> 3), "
        "len + (uint32_t)(__builtin_ctzll(~lo) >> 3));", 1)
    assert nspan.count("return len + 8u + (uint32_t)(__builtin_ctzll(~hi) >> 3);") == 1
    nspan = nspan.replace(
        "return len + 8u + (uint32_t)(__builtin_ctzll(~hi) >> 3);",
        "return (p20c_ext_bytes += (unsigned long long)(8u + (__builtin_ctzll(~hi) >> 3)), "
        "len + 8u + (uint32_t)(__builtin_ctzll(~hi) >> 3));", 1)
    # vector-loop + scalar-tail accumulation: hoist via len snapshots
    nspan = nspan.replace("    while (max - len >= 16u) {",
                          "    { uint32_t l0 = len;\n    while (max - len >= 16u) {", 1)
    # find end of vector loop + scalar tail + final return
    tail_old = ("    while (len < max && src[pos + len] == src[q + len])\n"
                "        len++;\n"
                "    return len;\n"
                "}")
    assert nspan.count(tail_old) == 1
    nspan = nspan.replace(tail_old,
                          "    while (len < max && src[pos + len] == src[q + len])\n"
                          "        len++;\n"
                          "    p20c_ext_bytes += (unsigned long long)(len - l0);\n"
                          "    return len;\n"
                          "    } }", 1)
    # vector-loop early ctz returns bypass l0 block: account 16B chunks via len diff
    # (ctz returns happen mid-loop; add len-l0 at those two sites too)
    nspan = nspan.replace(
        "(p20c_ext_bytes += (unsigned long long)(__builtin_ctzll(~lo) >> 3), ",
        "(p20c_ext_bytes += (unsigned long long)(len - l0 + (__builtin_ctzll(~lo) >> 3)), ", 1)
    # NOTE: keep 'return (' prefix intact (added above); only extend the accumulant
    nspan = nspan.replace(
        "(p20c_ext_bytes += (unsigned long long)(8u + (__builtin_ctzll(~hi) >> 3)), ",
        "(p20c_ext_bytes += (unsigned long long)(len - l0 + 8u + (__builtin_ctzll(~hi) >> 3)), ", 1)
    enc = enc[:ns] + nspan + enc[ne:]
    # rep_best entry
    enc = rep1(enc,
               "                               int relax) {\n"
               "    unsigned j;\n"
               "    if (!lzmesh_u37_elig(pos, size, relax))",
               "                               int relax) {\n"
               "    unsigned j;\n"
               "    p20c_rep++;\n"
               "    if (!lzmesh_u37_elig(pos, size, relax))",
               "enc-rep-entry")
    # u37_best entry + rep-hit
    enc = rep1(enc,
               "                           const unsigned char *ywin) {\n"
               "    unsigned nrep = (level == 1) ? 1u : 3u;",
               "                           const unsigned char *ywin) {\n"
               "    unsigned nrep = (level == 1) ? 1u : 3u;\n"
               "    p20c_best++;",
               "enc-best-entry")
    enc = rep1(enc,
               "    if (lzmesh_u37_rep_best(src, size, pos, recent, nrep, blen, bdist,\n"
               "                             level, relax)) {\n"
               "        *is_rep = 1;",
               "    if (lzmesh_u37_rep_best(src, size, pos, recent, nrep, blen, bdist,\n"
               "                             level, relax)) {\n"
               "        p20c_rep_hit++;\n"
               "        *is_rep = 1;",
               "enc-best-rephit")
    # slot_best entry + leg hits (order-based within slot_best span)
    ss = enc.index("static int lzmesh_u37_slot_best(")
    se = enc.index("static int lzmesh_u37_best(")
    sspan = enc[ss:se]
    sspan = rep1(sspan, "                                const unsigned char *ywin) {\n"
                        "    uint32_t q;",
                        "                                const unsigned char *ywin) {\n"
                        "    uint32_t q;\n    p20c_slot++;", "enc-slot-entry")
    t12 = ("            *blen = ln;\n            *bdist = dist;\n            return 1;")
    assert sspan.count(t12) == 2, f"h1/h2 triplets x{sspan.count(t12)}"
    i1 = sspan.index(t12)  # h1 leg (cascade order)
    sspan = sspan[:i1] + "            p20c_h1++;\n" + sspan[i1:]
    # h2 leg: next triplet AFTER the h1-patched one (which keeps t12 inside)
    i2 = sspan.index(t12, i1 + len("            p20c_h1++;\n") + len(t12))
    sspan = sspan[:i2] + "            p20c_h2++;\n" + sspan[i2:]
    t3 = ("                *blen = ln;\n                *bdist = dist;\n                return 1;")
    assert sspan.count(t3) == 1
    sspan = sspan.replace(t3, "                p20c_h3++;\n" + t3, 1)
    # W9 walk steps: walk-loop steps++ (next line is NOT depth++)
    walk_old = ("                steps++;\n"
                "                if (lzmesh_u2_head_eq(src + pos, src + c, 3u)) {")
    assert sspan.count(walk_old) == 1
    sspan = sspan.replace(walk_old,
                          "                steps++;\n                p20c_w9steps++;\n"
                          "                if (lzmesh_u2_head_eq(src + pos, src + c, 3u)) {", 1)
    sspan = rep1(sspan, 'fprintf(stderr, "W9TAKE pos=',
                 'p20c_w9win++, fprintf(stderr, "W9TAKE pos=', "enc-w9win")
    enc = enc[:ss] + sspan + enc[se:]
    # h1_catchup + g6_store entries
    enc = rep1(enc,
               "                              unsigned hb, int level, size_t span_lo,\n"
               "                              unsigned char *stored) {",
               "                              unsigned hb, int level, size_t span_lo,\n"
               "                              unsigned char *stored) {\n"
               "    p20c_catchup++;",
               "enc-catchup-entry")
    nstore = enc.count("static void lzmesh_u37_g6_store(")
    assert nstore == 1, f"g6_store x{nstore}"
    enc = rep1(enc, "static void lzmesh_u37_g6_store(uint32_t *big, uint32_t *small,",
               "static void p20c_store_tick(void) { p20c_store++; }\n"
               "static void lzmesh_u37_g6_store(uint32_t *big, uint32_t *small,",
               "enc-store-fwd")
    # g6_store body start: find its opening brace line
    gs = enc.index("static void lzmesh_u37_g6_store(uint32_t *big, uint32_t *small,")
    gbrace = enc.index("{", gs)
    # include full signature (may span lines); insert after first { after signature
    enc = enc[:gbrace + 1] + "\n    p20c_store_tick();" + enc[gbrace + 1:]
    # period-scan calls + bytes (slice per function; inner loops identical text)
    for fname, nxt, cc, cb in [
            ("int lzmesh_u12_period(", "int lzmesh_u12_rep2_live(",
             "p20c_per12c", "p20c_per12b"),
            ("int lzmesh_u18_period(", "static uint64_t lzmesh_u18_load(",
             "p20c_per18c", "p20c_per18b")]:
        fs = enc.index(fname)
        fe = enc.index(nxt, fs)
        fspan = enc[fs:fe]
        fspan = rep1(fspan, "    if (src == NULL)\n        return 0;",
                     f"    if (src == NULL)\n        return 0;\n    {cc}++;",
                     "enc-" + cc)
        inner = ("        for (i = (size_t)p; i < size; i++)\n"
                 "            if (src[i] != src[i - (size_t)p])\n"
                 "                break;")
        assert fspan.count(inner) == 1, f"{cc}-inner x{fspan.count(inner)}"
        fspan = fspan.replace(inner,
                              "        for (i = (size_t)p; i < size; i++) {\n"
                              f"            {cb}++;\n"
                              "            if (src[i] != src[i - (size_t)p])\n"
                              "                break;\n"
                              "        }", 1)
        enc = enc[:fs] + fspan + enc[fe:]
    # u37_parse entry + table-init bytes
    enc = rep1(enc,
               "                               int level, const size_t *cuts,\n"
               "                               size_t ncut) {\n"
               "    uint32_t recent[4];",
               "                               int level, const size_t *cuts,\n"
               "                               size_t ncut) {\n"
               "    uint32_t recent[4];\n"
               "    p20c_parse++;",
               "enc-parse-entry")
    enc = rep1(enc, "memset(f3arr, 0xFF, sizeof f3arr);",
               "memset(f3arr, 0xFF, sizeof f3arr), p20c_tab += sizeof f3arr;",
               "enc-tab-f3")
    enc = rep1(enc, "memset(head, 0xFF, nh * sizeof *head);",
               "memset(head, 0xFF, nh * sizeof *head), "
               "p20c_tab += nh * sizeof *head;",
               "enc-tab-head")
    enc = rep1(enc, "memset(big, 0xFF, nbig * sizeof *big);",
               "memset(big, 0xFF, nbig * sizeof *big), "
               "p20c_tab += nbig * sizeof *big;",
               "enc-tab-big")
    enc = rep1(enc, ("memset(small, 0xFF,\n"
                     "               (size_t)LZMESH_U2_H3SIZE * sizeof *small);"),
               ("memset(small, 0xFF,\n"
                "               (size_t)LZMESH_U2_H3SIZE * sizeof *small), "
                "p20c_tab += (size_t)LZMESH_U2_H3SIZE * sizeof *small;"),
               "enc-tab-small")
    open(ENC_CP, "w").write(enc)

    # ---------- compile ----------
    open(os.path.join(HERE, "mkinstr.done"), "w").write("patched\n")
    cmd = ["cc", "-O2", "-std=c11", "-Wall", "-I", INC, "-o", PROBE,
           ENC_CP, DEC_CP, CLI_SRC]
    print("CC " + " ".join(cmd), flush=True)
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(p.stdout.decode()[-2000:], flush=True)
    print(p.stderr.decode()[-4000:], flush=True)
    if p.returncode != 0:
        sys.exit(f"COMPILE FAIL rc={p.returncode}")
    print("BUILT " + PROBE, flush=True)


if __name__ == "__main__":
    sys.exit(main())
