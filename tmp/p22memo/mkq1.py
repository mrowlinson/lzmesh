#!/usr/bin/env python3
"""p21-memo Q1: per-position finder census on text-256k e09 (own-code O-COUNT ext).

Builds tmp/p21memo/q1probe from a COPY of port sources (port/ untouched):
  enc_q1.c: lzmesh_enc.c + per-position query census + attempt/build logs.
Links with port/src/port_cli.c (unchanged).

Byte-identity gate: q1probe enc bytes must equal port_cli on all beds.
Cross-check: parse/tab/best/rep/slot/extc/extb on text-256k must equal
tmp/p20m1/ocount.tsv text row EXACT.
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
ENC_SRC = os.path.join(WT, "port", "src", "lzmesh_enc.c")
CLI_SRC = os.path.join(WT, "port", "src", "port_cli.c")
INC = os.path.join(WT, "port", "include")
ENC_CP = os.path.join(HERE, "enc_q1.c")
PROBE = os.path.join(HERE, "q1probe")


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, f"{tag}: anchor x{n}, want 1"
    return src.replace(old, new, 1)


GLOBALS = r'''
static unsigned long long p21_best=0,p21_rep=0,p21_slot=0,p21_parse=0,p21_tab=0;
static unsigned long long p21_ext_calls=0,p21_ext_bytes=0;
static int p21_att_n=0;
static unsigned long long p21_att_tab[8],p21_att_best[8],p21_att_rep[8];
static unsigned long long p21_att_slot[8],p21_att_extc[8],p21_att_extb[8];
static unsigned long long p21_att_ntok[8],p21_att_cut[8];
static int p21_bld_n=0;
static unsigned long long p21_bld_probe[8],p21_bld_ret[8];
static size_t p21_cap=0;
static unsigned char *p21_qbest=NULL,*p21_qrep=NULL,*p21_qslot=NULL;
static unsigned char *p21_legs=NULL,*p21_repc=NULL;
static unsigned int *p21_w9=NULL,*p21_hcalls=NULL,*p21_hcmp=NULL;
static unsigned int *p21_repp=NULL,*p21_extc=NULL,*p21_extb=NULL;
static unsigned int *p21_bextc=NULL,*p21_bextp=NULL;
static size_t p21_cur=0;
static unsigned p21_arm=0;
static void p21_alloc(size_t n) {
    size_t want = n + 8u;
    if (want <= p21_cap) return;
    free(p21_qbest); free(p21_qrep); free(p21_qslot);
    free(p21_legs); free(p21_repc);
    free(p21_w9); free(p21_hcalls); free(p21_hcmp); free(p21_repp);
    free(p21_extc); free(p21_extb); free(p21_bextc); free(p21_bextp);
    p21_cap = want;
    p21_qbest = calloc(want, 1); p21_qrep = calloc(want, 1);
    p21_qslot = calloc(want, 1); p21_legs = calloc(want, 1);
    p21_repc = calloc(want, 1);
    p21_w9 = calloc(want, sizeof *p21_w9);
    p21_hcalls = calloc(want, sizeof *p21_hcalls);
    p21_hcmp = calloc(want, sizeof *p21_hcmp);
    p21_repp = calloc(want, sizeof *p21_repp);
    p21_extc = calloc(want, sizeof *p21_extc);
    p21_extb = calloc(want, sizeof *p21_extb);
    p21_bextc = calloc(want, sizeof *p21_bextc);
    p21_bextp = calloc(want, sizeof *p21_bextp);
}
static void p21_reset(void) {
    if (p21_cap == 0u) return;
    memset(p21_qbest, 0, p21_cap); memset(p21_qrep, 0, p21_cap);
    memset(p21_qslot, 0, p21_cap); memset(p21_legs, 0, p21_cap);
    memset(p21_repc, 0, p21_cap);
    memset(p21_w9, 0, p21_cap * sizeof *p21_w9);
    memset(p21_hcalls, 0, p21_cap * sizeof *p21_hcalls);
    memset(p21_hcmp, 0, p21_cap * sizeof *p21_hcmp);
    memset(p21_repp, 0, p21_cap * sizeof *p21_repp);
    memset(p21_extc, 0, p21_cap * sizeof *p21_extc);
    memset(p21_extb, 0, p21_cap * sizeof *p21_extb);
    memset(p21_bextc, 0, p21_cap * sizeof *p21_bextc);
    memset(p21_bextp, 0, p21_cap * sizeof *p21_bextp);
}
static void p21_dump_att(int att, size_t size) {
    const char *pre = getenv("LZMESH_Q1");
    char path[4096];
    FILE *f;
    size_t p;
    if (pre == NULL || *pre == '\0') return;
    snprintf(path, sizeof path, "%s.a%d.tsv", pre, att);
    f = fopen(path, "w");
    if (f == NULL) return;
    fprintf(f, "pos\tqbest\tqrep\tqslot\tlegs\trepc\tw9\thcalls\thcmp\trepp\textc\textb\tbextc\tbextp\n");
    for (p = 0u; p < size && p < p21_cap; p++) {
        if (!p21_qbest[p] && !p21_qrep[p] && !p21_qslot[p]) continue;
        fprintf(f, "%lu\t%u\t%u\t%u\t%u\t%u\t%u\t%u\t%u\t%u\t%u\t%u\t%u\t%u\n",
                (unsigned long)p, p21_qbest[p], p21_qrep[p], p21_qslot[p],
                p21_legs[p], p21_repc[p], p21_w9[p], p21_hcalls[p],
                p21_hcmp[p], p21_repp[p], p21_extc[p], p21_extb[p],
                p21_bextc[p], p21_bextp[p]);
    }
    fclose(f);
}
__attribute__((destructor)) static void p21_dump_sum(void) {
    const char *p = getenv("LZMESH_Q1SUM");
    FILE *f;
    int i;
    if (p == NULL || *p == '\0') return;
    f = fopen(p, "w");
    if (f == NULL) return;
    fprintf(f, "best\t%llu\nrep\t%llu\nslot\t%llu\nparse\t%llu\ntab\t%llu\n"
               "ext_calls\t%llu\next_bytes\t%llu\natt_n\t%d\nbld_n\t%d\n",
            p21_best, p21_rep, p21_slot, p21_parse, p21_tab,
            p21_ext_calls, p21_ext_bytes, p21_att_n, p21_bld_n);
    for (i = 0; i < p21_att_n && i < 8; i++)
        fprintf(f, "att%d\tncut=%llu ntok=%llu tab=%llu best=%llu rep=%llu slot=%llu extc=%llu extb=%llu\n",
                i, p21_att_cut[i], p21_att_ntok[i], p21_att_tab[i],
                p21_att_best[i], p21_att_rep[i], p21_att_slot[i],
                p21_att_extc[i], p21_att_extb[i]);
    for (i = 0; i < p21_bld_n && i < 8; i++)
        fprintf(f, "bld%d\tprobe=%llu ret=%llu\n",
                i, p21_bld_probe[i], p21_bld_ret[i]);
    fclose(f);
}
#define P21_OK(p) ((p) < p21_cap)
#define P21_QBEST(p) do { if (P21_OK(p)) p21_qbest[p]=1; } while (0)
#define P21_QREP(p) do { if (P21_OK(p)) p21_qrep[p]=1; } while (0)
#define P21_QSLOT(p) do { if (P21_OK(p)) p21_qslot[p]=1; } while (0)
#define P21_LEG(p) do { if (P21_OK(p)) p21_legs[p]++; } while (0)
#define P21_W9(p) do { if (P21_OK(p)) p21_w9[p]++; } while (0)
#define P21_REPC(p) do { if (P21_OK(p)) p21_repc[p]++; } while (0)
#define P21_REPP(p) do { if (P21_OK(p)) p21_repp[p]++; } while (0)
#define P21_HCHK(p, cond, n) do { if ((cond) && P21_OK(p)) { p21_cur=(p); p21_arm=(n); } else { p21_arm=0; } } while (0)
'''

HEQ_WRAP = r'''
static int lzmesh_u2_head_eq_orig(const uint8_t *a, const uint8_t *b, unsigned n);
static int lzmesh_u2_head_eq(const uint8_t *a, const uint8_t *b, unsigned n) {
    int r = lzmesh_u2_head_eq_orig(a, b, n);
    if (p21_arm && P21_OK(p21_cur)) {
        p21_hcmp[p21_cur] += p21_arm;
        p21_hcalls[p21_cur]++;
    }
    p21_arm = 0;
    return r;
}
static int lzmesh_u2_head_eq_orig(const uint8_t *a, const uint8_t *b, unsigned n) {'''

EXT_WRAP = r'''
static uint32_t lzmesh_u37_extend_orig(const uint8_t *src, size_t size,
                                  size_t pos, size_t q, uint32_t need);
static uint32_t lzmesh_u37_extend(const uint8_t *src, size_t size,
                                  size_t pos, size_t q, uint32_t need) {
    uint32_t r = lzmesh_u37_extend_orig(src, size, pos, q, need);
    unsigned long long over = (r > need) ? (unsigned long long)(r - need) : 0u;
    if (P21_OK(pos)) {
        p21_extc[pos]++;
        p21_extb[pos] += (unsigned)over;
    }
    p21_ext_calls++;
    p21_ext_bytes += over;
    return r;
}
static uint32_t lzmesh_u37_extend_orig(const uint8_t *src, size_t size,
                                  size_t pos, size_t q, uint32_t need) {'''

BEXT_WRAP = r'''
static uint32_t lzmesh_u3_backext_orig(const uint8_t *s, size_t pos, uint32_t dist);
uint32_t lzmesh_u3_backext(const uint8_t *s, size_t pos, uint32_t dist) {
    uint32_t r = lzmesh_u3_backext_orig(s, pos, dist);
    if (P21_OK(pos) && !(s == NULL || dist == 0u || (size_t)dist >= pos || pos == 0u)) {
        size_t base = pos - (size_t)dist;
        p21_bextc[pos]++;
        p21_bextp[pos] += r + ((size_t)r < base ? 1u : 0u);
    }
    return r;
}
uint32_t lzmesh_u3_backext_orig(const uint8_t *s, size_t pos, uint32_t dist) {'''

PARSE_WRAP = r'''
static size_t lzmesh_u37_parse_orig(const uint8_t *src, size_t size,
                               int32_t *head, int32_t *prev,
                               uint32_t *big, uint32_t *small, unsigned hb,
                               lzmesh_u37_tok *toks, size_t tokcap,
                               unsigned char *vis,
                               int level, const size_t *cuts,
                               size_t ncut);
static size_t lzmesh_u37_parse(const uint8_t *src, size_t size,
                               int32_t *head, int32_t *prev,
                               uint32_t *big, uint32_t *small, unsigned hb,
                               lzmesh_u37_tok *toks, size_t tokcap,
                               unsigned char *vis,
                               int level, const size_t *cuts,
                               size_t ncut) {
    int att;
    size_t r;
    unsigned long long t0=p21_tab, b0=p21_best, r0=p21_rep, s0=p21_slot;
    unsigned long long e0=p21_ext_calls, eb0=p21_ext_bytes;
    p21_parse++;
    att = (int)p21_parse - 1;
    p21_alloc(size);
    p21_reset();
    r = lzmesh_u37_parse_orig(src, size, head, prev, big, small, hb, toks,
                              tokcap, vis, level, cuts, ncut);
    if (att < 8) {
        p21_att_n = att + 1;
        p21_att_cut[att] = (unsigned long long)ncut;
        p21_att_ntok[att] = (unsigned long long)r;
        p21_att_tab[att] = p21_tab - t0;
        p21_att_best[att] = p21_best - b0;
        p21_att_rep[att] = p21_rep - r0;
        p21_att_slot[att] = p21_slot - s0;
        p21_att_extc[att] = p21_ext_calls - e0;
        p21_att_extb[att] = p21_ext_bytes - eb0;
    }
    p21_dump_att(att, size);
    return r;
}
static size_t lzmesh_u37_parse_orig(const uint8_t *src, size_t size,
                               int32_t *head, int32_t *prev,
                               uint32_t *big, uint32_t *small, unsigned hb,
                               lzmesh_u37_tok *toks, size_t tokcap,
                               unsigned char *vis,
                               int level, const size_t *cuts,
                               size_t ncut) {'''

BUILD_WRAP = r'''
static size_t lzmesh_u37_build_orig(const uint8_t *src, size_t size,
                               uint8_t *dst, size_t dst_capacity,
                               int level);
static size_t lzmesh_u37_build(const uint8_t *src, size_t size,
                               uint8_t *dst, size_t dst_capacity,
                               int level) {
    size_t r = lzmesh_u37_build_orig(src, size, dst, dst_capacity, level);
    int b = p21_bld_n;
    if (b < 8) {
        p21_bld_probe[b] = (dst == NULL) ? 1u : 0u;
        p21_bld_ret[b] = (unsigned long long)r;
        p21_bld_n = b + 1;
    }
    return r;
}
static size_t lzmesh_u37_build_orig(const uint8_t *src, size_t size,
                               uint8_t *dst, size_t dst_capacity,
                               int level) {'''


def main():
    enc = open(ENC_SRC).read()
    enc = rep1(enc, '#include <stdlib.h>',
               '#include <stdlib.h>\n' + GLOBALS, "globals")

    # head_eq wrap (charged-bytes attribution via arm)
    enc = rep1(enc,
               "static int lzmesh_u2_head_eq(const uint8_t *a, const uint8_t *b, unsigned n) {",
               HEQ_WRAP, "heq-wrap")

    # backext wrap (exact pair count, direct pos attribution)
    enc = rep1(enc,
               "uint32_t lzmesh_u3_backext(const uint8_t *s, size_t pos, uint32_t dist) {",
               BEXT_WRAP, "bext-wrap")

    # extend wrap (per-pos extc/extb beyond need)
    enc = rep1(enc,
               "static uint32_t lzmesh_u37_extend(const uint8_t *src, size_t size,\n"
               "                                  size_t pos, size_t q, uint32_t need) {",
               EXT_WRAP, "ext-wrap")

    # rep_best entry + post-elig mark
    enc = rep1(enc,
               "static int lzmesh_u37_rep_best(const uint8_t *src, size_t size, size_t pos,\n"
               "                               const uint32_t recent[4], unsigned nrep,\n"
               "                               uint32_t *blen, uint32_t *bdist, int level,\n"
               "                               int relax) {\n"
               "    unsigned j;\n"
               "    if (!lzmesh_u37_elig(pos, size, relax))\n"
               "        return 0;",
               "static int lzmesh_u37_rep_best(const uint8_t *src, size_t size, size_t pos,\n"
               "                               const uint32_t recent[4], unsigned nrep,\n"
               "                               uint32_t *blen, uint32_t *bdist, int level,\n"
               "                               int relax) {\n"
               "    unsigned j;\n"
               "    p21_rep++;\n"
               "    if (!lzmesh_u37_elig(pos, size, relax))\n"
               "        return 0;\n"
               "    P21_QREP(pos);",
               "rep-entry")

    # rep candidate + exact pair compares (semantics-identical nesting)
    enc = rep1(enc,
               "        qq = pos - (size_t)r;\n"
               "        if (src[pos] != src[qq] || src[pos + 1u] != src[qq + 1u])\n"
               "            continue;\n"
               "        if (need > 2u\n"
               "            && (src[pos + 2u] != src[qq + 2u]\n"
               "                || src[pos + 3u] != src[qq + 3u]))\n"
               "            continue;",
               "        qq = pos - (size_t)r;\n"
               "        P21_REPC(pos);\n"
               "        P21_REPP(pos); if (src[pos] != src[qq]) continue;\n"
               "        P21_REPP(pos); if (src[pos + 1u] != src[qq + 1u]) continue;\n"
               "        if (need > 2u) {\n"
               "            P21_REPP(pos); if (src[pos + 2u] != src[qq + 2u]) continue;\n"
               "            P21_REPP(pos); if (src[pos + 3u] != src[qq + 3u]) continue;\n"
               "        }",
               "rep-cmps")

    # best entry + visit mark
    enc = rep1(enc,
               "                           const unsigned char *ywin) {\n"
               "    unsigned nrep = (level == 1) ? 1u : 3u;",
               "                           const unsigned char *ywin) {\n"
               "    unsigned nrep = (level == 1) ? 1u : 3u;\n"
               "    p21_best++;\n"
               "    P21_QBEST(pos);",
               "best-entry")

    # slot_best span patches
    ss = enc.index("static int lzmesh_u37_slot_best(")
    se = enc.index("static int lzmesh_u37_best(")
    sspan = enc[ss:se]

    def srep(old, new, tag):
        global_sspan = [sspan]
        n = sspan.count(old)
        assert n == 1, f"{tag}: anchor x{n}, want 1"
        return sspan.replace(old, new, 1)

    sspan = srep("                                const unsigned char *ywin) {\n"
                 "    uint32_t q;",
                 "                                const unsigned char *ywin) {\n"
                 "    uint32_t q;\n    p21_slot++;", "slot-entry")
    sspan = srep("    if (!lzmesh_u37_elig(pos, size, relax))\n"
                 "        return 0;",
                 "    if (!lzmesh_u37_elig(pos, size, relax))\n"
                 "        return 0;\n"
                 "    P21_QSLOT(pos);", "slot-elig")
    for width in ["7u", "5u", "3u"]:
        sspan = srep(f"    if (pos + {width} <= size) {{\n",
                     f"    if (pos + {width} <= size) {{\n        P21_LEG(pos);\n",
                     f"leg-{width}")
        sspan = srep(f"        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n"
                     f"            && lzmesh_u2_head_eq(src + pos, src + q, {width})) {{",
                     f"        P21_HCHK(pos, (q != LZMESH_U2_EMPTY && (size_t)q < pos), {width});\n"
                     f"        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n"
                     f"            && lzmesh_u2_head_eq(src + pos, src + q, {width})) {{",
                     f"hchk-{width}")
    # W9 walk steps + hchk (default-off path, counted anyway)
    sspan = srep("                steps++;\n"
                 "                if (lzmesh_u2_head_eq(src + pos, src + c, 3u)) {",
                 "                steps++;\n                P21_W9(pos);\n"
                 "                P21_HCHK(pos, 1, 3u);\n"
                 "                if (lzmesh_u2_head_eq(src + pos, src + c, 3u)) {",
                 "w9-walk")
    enc = enc[:ss] + sspan + enc[se:]

    # parse wrap (attempt log + per-attempt pos dump)
    enc = rep1(enc,
               "static size_t lzmesh_u37_parse(const uint8_t *src, size_t size,\n"
               "                               int32_t *head, int32_t *prev,\n"
               "                               uint32_t *big, uint32_t *small, unsigned hb,\n"
               "                               lzmesh_u37_tok *toks, size_t tokcap,\n"
               "                               unsigned char *vis,\n"
               "                               int level, const size_t *cuts,\n"
               "                               size_t ncut) {",
               PARSE_WRAP, "parse-wrap")

    # build wrap (probe-vs-emit + ret log)
    enc = rep1(enc,
               "static size_t lzmesh_u37_build(const uint8_t *src, size_t size,\n"
               "                               uint8_t *dst, size_t dst_capacity,\n"
               "                               int level) {",
               BUILD_WRAP, "build-wrap")

    # table-init bytes (mkinstr anchors)
    enc = rep1(enc, "memset(f3arr, 0xFF, sizeof f3arr);",
               "memset(f3arr, 0xFF, sizeof f3arr), p21_tab += sizeof f3arr;",
               "tab-f3")
    enc = rep1(enc, "memset(head, 0xFF, nh * sizeof *head);",
               "memset(head, 0xFF, nh * sizeof *head), "
               "p21_tab += nh * sizeof *head;",
               "tab-head")
    enc = rep1(enc, "memset(big, 0xFF, nbig * sizeof *big);",
               "memset(big, 0xFF, nbig * sizeof *big), "
               "p21_tab += nbig * sizeof *big;",
               "tab-big")
    enc = rep1(enc, ("memset(small, 0xFF,\n"
                     "               (size_t)LZMESH_U2_H3SIZE * sizeof *small);"),
               ("memset(small, 0xFF,\n"
                "               (size_t)LZMESH_U2_H3SIZE * sizeof *small), "
                "p21_tab += (size_t)LZMESH_U2_H3SIZE * sizeof *small;"),
               "tab-small")

    open(ENC_CP, "w").write(enc)

    # ---------- compile (enc_q1 + stock dec + stock cli) ----------
    DEC_SRC = os.path.join(WT, "port", "src", "lzmesh_dec.c")
    cmd = ["cc", "-O2", "-std=c11", "-Wall", "-I", INC, "-o", PROBE,
           ENC_CP, DEC_SRC, CLI_SRC]
    print("CC " + " ".join(cmd), flush=True)
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(p.stdout.decode()[-2000:], flush=True)
    print(p.stderr.decode()[-4000:], flush=True)
    if p.returncode != 0:
        sys.exit(f"COMPILE FAIL rc={p.returncode}")
    print("BUILT " + PROBE, flush=True)


if __name__ == "__main__":
    sys.exit(main())
