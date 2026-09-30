#!/usr/bin/env python3
"""P14-S3HUFF census injector (ship-off; scratch builds only, never port/).

Usage: python3 census_p14_inject.py lzmesh_enc.c
Dump: LZMESH_CENSUS=1 stderr counters.
Sites: 0=unset 1=u35_tryq 2=g1 3=padsim-any 6=ord-twin.
Counts: s3 calls/ok/fail-reason by site, n1 hist, n==2 (B4),
base-sort cmps+shifts (B2a ceiling = shifts = inversion count),
tie mass (B2d), merge iters, parent-walk steps, max nnode (B2c
touched-range proof), PM-fallback declines + qq-doubles (B5),
rank calls (post-msort confirm).
"""
import sys

HDR = r'''
/* P14 census (ship-off instrument; behavior-neutral counters). */
static unsigned long long p14_calls, p14_ok;
static unsigned long long p14_s3site[7], p14_s3ok[7];
static unsigned long long p14_fguard, p14_fdegen, p14_fcap, p14_fovf, p14_fdepth;
static unsigned long long p14_s3fail1, p14_s3fail2;
static unsigned long long p14_n_hist[9], p14_n2, p14_nsum;
static unsigned long long p14_cmp, p14_sh, p14_tiesum;
static unsigned long long p14_mrg, p14_walk, p14_maxnnode, p14_maxn1;
static unsigned long long p14_tryq, p14_g1, p14_qq1, p14_qq2;
static unsigned long long p14_rank, p14_rankn;
static unsigned p14_site;
static void p14_nentry(unsigned n1) {
    unsigned b;
    p14_nsum += n1;
    if (n1 == 2u)
        p14_n2++;
    if (n1 > p14_maxn1)
        p14_maxn1 = n1;
    b = (n1 <= 2u) ? 0u : (n1 <= 4u) ? 1u : (n1 <= 8u) ? 2u : (n1 <= 16u) ? 3u : (n1 <= 32u) ? 4u : (n1 <= 64u) ? 5u : (n1 <= 128u) ? 6u : (n1 <= 256u) ? 7u : 8u;
    p14_n_hist[b]++;
}
static void p14_fail(void) {
    if (p14_site == 1u)
        p14_s3fail1++;
    else if (p14_site == 2u)
        p14_s3fail2++;
}
__attribute__((destructor)) static void p14_dump(void) {
    const char *e = getenv("LZMESH_CENSUS");
    unsigned i;
    if (e == 0)
        return;
    fprintf(stderr, "P14 calls=%llu ok=%llu fguard=%llu fdegen=%llu fcap=%llu fovf=%llu fdepth=%llu\n",
        p14_calls, p14_ok, p14_fguard, p14_fdegen, p14_fcap, p14_fovf, p14_fdepth);
    fprintf(stderr, "P14 s3site:");
    for (i = 0u; i < 7u; i++)
        fprintf(stderr, " %llu", p14_s3site[i]);
    fprintf(stderr, "\nP14 s3ok:");
    for (i = 0u; i < 7u; i++)
        fprintf(stderr, " %llu", p14_s3ok[i]);
    fprintf(stderr, "\nP14 nhist:");
    for (i = 0u; i < 9u; i++)
        fprintf(stderr, " %llu", p14_n_hist[i]);
    fprintf(stderr, "\nP14 n2=%llu nsum=%llu maxn1=%llu cmp=%llu sh=%llu ties=%llu mrg=%llu walk=%llu maxnnode=%llu\n",
        p14_n2, p14_nsum, p14_maxn1, p14_cmp, p14_sh, p14_tiesum,
        p14_mrg, p14_walk, p14_maxnnode);
    fprintf(stderr, "P14 tryq=%llu g1=%llu s3fail1=%llu s3fail2=%llu qq1=%llu qq2=%llu rank=%llu rankn=%llu\n",
        p14_tryq, p14_g1, p14_s3fail1, p14_s3fail2, p14_qq1, p14_qq2,
        p14_rank, p14_rankn);
}
'''


def idx_first(lines, sub, start=0):
    for i in range(start, len(lines)):
        if sub in lines[i]:
            return i
    raise AssertionError(f"anchor not found: {sub!r}")


def main():
    path = sys.argv[1]
    with open(path) as f:
        src = f.read()

    # 1. header after stdlib include (1x, asserted)
    assert src.count("#include <stdlib.h>") == 1
    src = src.replace("#include <stdlib.h>", "#include <stdlib.h>\n" + HDR, 1)

    # 2. span of lzmesh_s3_huff_ord (def to next col-0 '}')
    dstart = idx_first(src.split("\n"),
                       "static int lzmesh_s3_huff_ord(const uint32_t *freq, unsigned nsym,")
    lines = src.split("\n")
    dend = None
    for i in range(dstart + 1, len(lines)):
        if lines[i] == "}":
            dend = i
            break
    assert dend is not None
    span = lines[dstart:dend + 1]
    S = "\n".join(span)

    def rep1(old, new, tag):
        nonlocal S
        assert S.count(old) == 1, f"{tag}: count={S.count(old)} :: {old[:60]!r}"
        S = S.replace(old, new, 1)

    # entry: after fw decl
    rep1("    uint32_t fw[512];",
         "    uint32_t fw[512];\n    p14_calls++; if (p14_site <= 6u) p14_s3site[p14_site]++;",
         "entry")
    # guard fail
    rep1(("    if (freq == 0 || lens == 0 || nsym == 0u || nsym > 256u)\n"
          "        return 0;"),
         ("    if (freq == 0 || lens == 0 || nsym == 0u || nsym > 256u) {\n"
          "        p14_fguard++; p14_fail(); return 0; }"),
         "fguard")
    # ord guards
    rep1(("        if (nord == 0u || nord > 256u)\n            return 0;"),
         ("        if (nord == 0u || nord > 256u) {\n"
          "            p14_fguard++; p14_fail(); return 0; }"),
         "ford-guard")
    rep1(("            if (ord[j] >= nsym)\n                return 0;"),
         ("            if (ord[j] >= nsym) {\n"
          "                p14_fguard++; p14_fail(); return 0; }"),
         "ord-range")
    # n1 entry + degen fail
    rep1("    if (n1 < 2u)\n        return 0;",
         ("    p14_nentry(n1);\n    if (n1 < 2u) {\n"
          "        p14_fdegen++; p14_fail(); return 0; }"),
         "n1-degen")
    # insertion cmps + shifts (comma-op keeps short-circuit + semantics)
    rep1("while (j > 0u && freq[x] < freq[q1[j - 1u]]) {",
         "while (j > 0u && (p14_cmp++, freq[x] < freq[q1[j - 1u]])) {",
         "cmp")
    rep1("            q1[j] = q1[j - 1u];",
         "            q1[j] = q1[j - 1u]; p14_sh++;",
         "shift")
    # tie mass right after sort loop: anchor the init loop start
    rep1("    for (i = 0u; i < 512u; i++) {",
         ("    { unsigned ti; for (ti = 0u; ti + 1u < n1; ti++)\n"
          "        if (freq[q1[ti]] == freq[q1[ti + 1u]]) p14_tiesum++; }\n"
          "    for (i = 0u; i < 512u; i++) {"),
         "ties")
    # merge iters
    rep1("        nn--;", "        nn--; p14_mrg++;", "mrg")
    # nodecap / overflow fails
    rep1(("        if (nnode >= 512u || n2 >= 256u)\n            return 0;"),
         ("        if (nnode >= 512u || n2 >= 256u) {\n"
          "            p14_fcap++; p14_fail(); return 0; }"),
         "fcap")
    rep1(("        if (fw[nnode] < fw[a])\n"
          "            return 0; /* u32 overflow guard */"),
         ("        if (fw[nnode] < fw[a]) {\n"
          "            p14_fovf++; p14_fail(); return 0; } /* u32 overflow guard */"),
         "fovf")
    # parent-walk steps (d++ unique within span)
    assert S.count("            d++;") == 1
    rep1("            d++;", "            d++; p14_walk++;", "walk")
    rep1(("            if (d > 10u)\n                return 0;"),
         ("            if (d > 10u) {\n"
          "                p14_fdepth++; p14_fail(); return 0; }"),
         "fdepth-in")
    rep1(("        if (d == 0u || d > 10u)\n            return 0;"),
         ("        if (d == 0u || d > 10u) {\n"
          "            p14_fdepth++; p14_fail(); return 0; }"),
         "fdepth-out")
    # success
    rep1("        lens[q1[i]] = (uint8_t)d;\n    }\n    return 1;",
         ("        lens[q1[i]] = (uint8_t)d;\n    }\n"
          "    p14_ok++; if (p14_site <= 6u) p14_s3ok[p14_site]++;\n"
          "    if (nnode - 1u > p14_maxnnode) p14_maxnnode = nnode - 1u;\n"
          "    return 1;"),
         "ok")

    lines[dstart:dend + 1] = S.split("\n")
    src = "\n".join(lines)

    def before_first(anchor, payload):
        nonlocal src
        assert src.count(anchor) == 1, f"bf1 {anchor[:50]!r}: {src.count(anchor)}"
        src = src.replace(anchor, payload + "\n" + anchor, 1)

    def before_all(anchor, payload, expect):
        nonlocal src
        assert src.count(anchor) == expect, f"bfa {anchor[:50]!r}: {src.count(anchor)}"
        src = src.replace(anchor, payload + "\n" + anchor)

    # 3. site setters + outer-call counts
    before_first("            if (lzmesh_s3_huff(qfreq, 256u, lens) == 0",
                 "            p14_site = 1; p14_tryq++;")
    before_first("            if (lzmesh_s3_huff(qfreq, 256u, h->lens) == 0",
                 "            p14_site = 2; p14_g1++;")
    before_all("        if (!lzmesh_s3_huff(freq, 256u, rlens))",
               "        p14_site = 3;", 3)
    before_all("        if (!lzmesh_s3_huff(vfreq, 11u, hlens))",
               "        p14_site = 3;", 3)
    before_first("            fok = lzmesh_s3_huff_ord(vfreq, 11u, hlensF, ford, nf);",
                 "            p14_site = 6;")
    # 4. qq-doubles (aggregate + per-site via sticky p14_site)
    assert src.count("            qq <<= 1;") == 2
    src = src.replace("            qq <<= 1;",
                      ("            qq <<= 1; if (p14_site == 1u) p14_qq1++;\n"
                       "            else if (p14_site == 2u) p14_qq2++;"))
    # 5. rank calls (post-msort confirm)
    before_first("        lzmesh_u35_rank_msort(freq, order, rtmp, n);",
                 "        p14_rank++; p14_rankn += n;")

    with open(path, "w") as f:
        f.write(src)
    print("P14 injected into", path)


main()
