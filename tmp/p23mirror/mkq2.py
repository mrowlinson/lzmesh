#!/usr/bin/env python3
"""p21-memo Q2: lazy-duel outcomes + YF-gate + take-path census (text e09).

Builds tmp/p21memo/q2probe from a COPY of port sources (port/ untouched).
Links with stock dec + stock cli. Identity gate: q2probe==port_cli bytes.
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
ENC_SRC = os.path.join(WT, "port", "src", "lzmesh_enc.c")
DEC_SRC = os.path.join(WT, "port", "src", "lzmesh_dec.c")
CLI_SRC = os.path.join(WT, "port", "src", "port_cli.c")
INC = os.path.join(WT, "port", "include")
ENC_CP = os.path.join(HERE, "enc_q2.c")
PROBE = os.path.join(HERE, "q2probe")


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, f"{tag}: anchor x{n}, want 1"
    return src.replace(old, new, 1)


GLOBALS = r'''
static unsigned long long p22_lazy1=0;
static unsigned long long p22_r0have=0,p22_r0win=0,p22_r0f=0,p22_r0m=0,p22_r0s=0;
static unsigned long long p22_hhave=0,p22_hwin=0,p22_hsb=0,p22_hs=0;
static unsigned long long p22_n2eval=0,p22_n2have=0,p22_n2win=0;
static unsigned long long p22_yf_reach=0,p22_yf_range=0,p22_yf_i5v1=0;
static unsigned long long p22_yf_ycon1=0,p22_yf_ywin1=0,p22_yf_decline=0;
static unsigned long long p22_heq_pass[5]={0,0,0,0,0},p22_heq_fail[5]={0,0,0,0,0};
static unsigned long long p22_take_rep=0,p22_take_new=0;
static size_t p22_cur=0; static unsigned p22_arm=0; static unsigned p22_leg=0;
static int p22_inlazy=0;
static unsigned long long p22_Lpos=0,p22_Lclen=0,p22_Lcdist=0;
static long long p22_Lsc=0;
static unsigned p22_Lr0h=0,p22_Lr0l=0,p22_Lr0d=0,p22_Lhh=0,p22_Lhl=0,p22_Lhd=0;
static unsigned p22_Ln2e=0,p22_Ln2h=0,p22_Ln2l=0,p22_Ln2d=0;
static unsigned p22_Lwin=0,p22_Lwinlen=0,p22_Lcause=0;
static unsigned p22_replens[8192]; static int p22_nrep=0;
static unsigned p22_newlens[65536]; static int p22_nnew=0;
static FILE *p22_duelf=NULL;
static void p22_duel_end(void) {
    const char *pre;
    char path[4096];
    if (!p22_inlazy) return;
    p22_inlazy = 0;
    pre = getenv("LZMESH_Q2");
    if (pre == NULL || *pre == '\0') return;
    if (p22_duelf == NULL) {
        snprintf(path, sizeof path, "%s.duel.tsv", pre);
        p22_duelf = fopen(path, "w");
        if (p22_duelf == NULL) return;
        fprintf(p22_duelf, "pos\tclen\tcdist\tsc\tr0h\tr0l\tr0d\thh\thl\thd\tn2e\tn2h\tn2l\tn2d\twin\twinlen\tcause\n");
    }
    fprintf(p22_duelf, "%llu\t%llu\t%llu\t%lld\t%u\t%u\t%u\t%u\t%u\t%u\t%u\t%u\t%u\t%u\t%u\t%u\t%u\n",
            p22_Lpos, p22_Lclen, p22_Lcdist, p22_Lsc,
            p22_Lr0h, p22_Lr0l, p22_Lr0d, p22_Lhh, p22_Lhl, p22_Lhd,
            p22_Ln2e, p22_Ln2h, p22_Ln2l, p22_Ln2d,
            p22_Lwin, p22_Lwinlen, p22_Lcause);
}
__attribute__((destructor)) static void p22_dump_sum(void) {
    const char *pre = getenv("LZMESH_Q2");
    char path[4096];
    FILE *f;
    int i;
    if (pre == NULL || *pre == '\0') return;
    if (p22_duelf != NULL) fclose(p22_duelf);
    snprintf(path, sizeof path, "%s.sum", pre);
    f = fopen(path, "w");
    if (f == NULL) return;
    fprintf(f, "lazy1\t%llu\nr0have\t%llu\nr0win\t%llu\nr0f\t%llu\nr0m\t%llu\nr0s\t%llu\n"
               "hhave\t%llu\nhwin\t%llu\nhsb\t%llu\nhs\t%llu\n"
               "n2eval\t%llu\nn2have\t%llu\nn2win\t%llu\n"
               "yf_reach\t%llu\nyf_range\t%llu\nyf_i5v1\t%llu\nyf_ycon1\t%llu\nyf_ywin1\t%llu\nyf_decline\t%llu\n"
               "take_rep\t%llu\ntake_new\t%llu\n",
            p22_lazy1, p22_r0have, p22_r0win, p22_r0f, p22_r0m, p22_r0s,
            p22_hhave, p22_hwin, p22_hsb, p22_hs,
            p22_n2eval, p22_n2have, p22_n2win,
            p22_yf_reach, p22_yf_range, p22_yf_i5v1, p22_yf_ycon1, p22_yf_ywin1, p22_yf_decline,
            p22_take_rep, p22_take_new);
    for (i = 1; i <= 4; i++)
        fprintf(f, "heq%d\tpass=%llu fail=%llu\n", i, p22_heq_pass[i], p22_heq_fail[i]);
    fclose(f);
    snprintf(path, sizeof path, "%s.takes.tsv", pre);
    f = fopen(path, "w");
    if (f == NULL) return;
    fprintf(f, "is_rep\tlen\n");
    for (i = 0; i < p22_nrep; i++) fprintf(f, "1\t%u\n", p22_replens[i]);
    for (i = 0; i < p22_nnew; i++) fprintf(f, "0\t%u\n", p22_newlens[i]);
    fclose(f);
}
#define P22_ENTRY(p, cl, cd, scc) do { p22_lazy1++; p22_inlazy=1; \
    p22_Lpos=(p); p22_Lclen=(cl); p22_Lcdist=(cd); p22_Lsc=(scc); \
    p22_Lr0h=p22_Lr0l=p22_Lr0d=p22_Lhh=p22_Lhl=p22_Lhd=0; \
    p22_Ln2e=p22_Ln2h=p22_Ln2l=p22_Ln2d=0; p22_Lwin=p22_Lwinlen=p22_Lcause=0; } while (0)
#define P22_R0(h, l, d) do { if (h) p22_r0have++; p22_Lr0h=!!(h); p22_Lr0l=(l); p22_Lr0d=(d); } while (0)
#define P22_HH(h, l, d) do { if (h) p22_hhave++; p22_Lhh=!!(h); p22_Lhl=(l); p22_Lhd=(d); } while (0)
#define P22_N2EVAL() do { p22_n2eval++; p22_Ln2e=1; } while (0)
#define P22_N2HAVE(h, l, d) do { if (h) p22_n2have++; p22_Ln2h=!!(h); p22_Ln2l=(l); p22_Ln2d=(d); } while (0)
#define P22_R0WIN(cl, rl, rd) do { p22_r0win++; \
    { int _f = (level != 1 && (rl) >= 3u && ((rl) >= (cl) || ((rd) == 1u && level != 9))); \
      int _m = (level == 9 && lzmesh_m4_on()); \
      if (_f) { p22_r0f++; p22_Lcause=1; } else if (_m) { p22_r0m++; p22_Lcause=2; } \
      else { p22_r0s++; p22_Lcause=3; } } \
    p22_Lwin=1; p22_Lwinlen=(rl); } while (0)
#define P22_HWIN(hl) do { p22_hwin++; \
    if (lzmesh_t4_sbduel_on()) { p22_hsb++; p22_Lcause=4; } else { p22_hs++; p22_Lcause=6; } \
    p22_Lwin=2; p22_Lwinlen=(hl); } while (0)
#define P22_N2WIN(nl) do { p22_n2win++; p22_Lwin=3; p22_Lwinlen=(nl); p22_Lcause=5; } while (0)
#define P22_END() do { p22_duel_end(); } while (0)
#define P22_TAKE(rep, ln) do { if (rep) { p22_take_rep++; \
    if (p22_nrep < 8192) p22_replens[p22_nrep++]=(ln); } \
    else { p22_take_new++; if (p22_nnew < 65536) p22_newlens[p22_nnew++]=(ln); } } while (0)
#define P22_YF(lv, qq, sz, iv, yc, yw) do { \
    if ((lv) == 9 && (iv) != NULL && lzmesh_yf_svisg_on()) { p22_yf_reach++; \
        if ((size_t)(qq) < (sz) && (size_t)(qq) > 0u) { p22_yf_range++; \
            if ((iv)[qq]) p22_yf_i5v1++; \
            if ((yc) != NULL && (yc)[qq]) p22_yf_ycon1++; \
            if ((yw) != NULL && (yw)[qq]) p22_yf_ywin1++; \
            if (!(iv)[qq] && ((yc) == NULL || !(yc)[qq]) && ((yw) == NULL || !(yw)[qq])) p22_yf_decline++; } } } while (0)
#define P22_HCHK(p, cond, n, lg) do { if ((cond) && (p) < (size_t)-1) { p22_cur=(p); p22_arm=(n); p22_leg=(lg); } else { p22_arm=0; } } while (0)
'''

HEQ_WRAP = r'''
static int lzmesh_u2_head_eq_orig(const uint8_t *a, const uint8_t *b, unsigned n);
static int lzmesh_u2_head_eq(const uint8_t *a, const uint8_t *b, unsigned n) {
    int r = lzmesh_u2_head_eq_orig(a, b, n);
    if (p22_arm && p22_leg >= 1u && p22_leg <= 4u) {
        if (r) p22_heq_pass[p22_leg]++; else p22_heq_fail[p22_leg]++;
    }
    p22_arm = 0;
    return r;
}
static int lzmesh_u2_head_eq_orig(const uint8_t *a, const uint8_t *b, unsigned n) {'''


def main():
    enc = open(ENC_SRC).read()
    enc = rep1(enc, '#include <stdlib.h>',
               '#include <stdlib.h>\n' + GLOBALS, "globals")
    enc = rep1(enc,
               "static int lzmesh_u2_head_eq(const uint8_t *a, const uint8_t *b, unsigned n) {",
               HEQ_WRAP, "heq-wrap")

    # slot legs HCHK with leg ids
    ss = enc.index("static int lzmesh_u37_slot_best(")
    se = enc.index("static int lzmesh_u37_best(")
    sspan = enc[ss:se]
    for width, leg in [("7u", 1), ("5u", 2), ("3u", 3)]:
        old = (f"        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n"
               f"            && lzmesh_u2_head_eq(src + pos, src + q, {width})) {{")
        new = (f"        P22_HCHK(pos, (q != LZMESH_U2_EMPTY && (size_t)q < pos), {width}, {leg});\n"
               + old)
        n = sspan.count(old)
        assert n == 1, f"hchk-{width}: x{n}"
        sspan = sspan.replace(old, new, 1)
    old = ("                steps++;\n"
           "                if (lzmesh_u2_head_eq(src + pos, src + c, 3u)) {")
    assert sspan.count(old) == 1
    sspan = sspan.replace(old,
                          "                steps++;\n"
                          "                P22_HCHK(pos, 1, 3u, 4);\n"
                          "                if (lzmesh_u2_head_eq(src + pos, src + c, 3u)) {", 1)
    enc = enc[:ss] + sspan + enc[se:]

    # YF-gate counting (pure reads, before the gate if)
    enc = rep1(enc,
               "            if (level == 9 && i5v != NULL && lzmesh_yf_svisg_on()\n"
               "                && (size_t)q < size && (size_t)q > 0u && !i5v[q]\n"
               "                && (ycon == NULL || !ycon[q])\n"
               "                && (ywin == NULL || !ywin[q])) {",
               "            P22_YF(level, q, size, i5v, ycon, ywin);\n"
               "            if (level == 9 && i5v != NULL && lzmesh_yf_svisg_on()\n"
               "                && (size_t)q < size && (size_t)q > 0u && !i5v[q]\n"
               "                && (ycon == NULL || !ycon[q])\n"
               "                && (ywin == NULL || !ywin[q])) {",
               "yf-gate")

    # lazy entry
    enc = rep1(enc,
               "            int64_t sc = lzmesh_u3_score(clen, cdist, litrun);",
               "            int64_t sc = lzmesh_u3_score(clen, cdist, litrun);\n"
               "            P22_ENTRY(pos, clen, cdist, sc);",
               "lazy-entry")

    # r0have capture
    enc = rep1(enc,
               "            r0have = lzmesh_u37_rep_best(src, size, pos + 1u, recent, 1u,\n"
               "                                         &r0len, &r0dist, level,\n"
               "                                         (level == 5 || (level == 9 && lzmesh_u8_relax_on())) ? 1 : 0);",
               "            r0have = lzmesh_u37_rep_best(src, size, pos + 1u, recent, 1u,\n"
               "                                         &r0len, &r0dist, level,\n"
               "                                         (level == 5 || (level == 9 && lzmesh_u8_relax_on())) ? 1 : 0);\n"
               "            P22_R0(r0have, r0len, r0dist);",
               "r0-capture")

    # hhave capture (L9 else-branch)
    enc = rep1(enc,
               "            else\n"
               "                hhave = lzmesh_u37_slot_best(src, size, pos + 1u, big,\n"
               "                                             small, hb, &hlen, &hdist,\n"
               "                                             (level == 5 || (level == 9 && lzmesh_u8_relax_on())) ? 1 : 0,\n"
               "                                             qlink, level, i5v,\n"
               "                                             i5md.ycon, i5md.ywin);",
               "            else\n"
               "                hhave = lzmesh_u37_slot_best(src, size, pos + 1u, big,\n"
               "                                             small, hb, &hlen, &hdist,\n"
               "                                             (level == 5 || (level == 9 && lzmesh_u8_relax_on())) ? 1 : 0,\n"
               "                                             qlink, level, i5v,\n"
               "                                             i5md.ycon, i5md.ywin);\n"
               "            P22_HH(hhave, hlen, hdist);",
               "h-capture")

    # L9 r0-win insert (needs cur clen: insert before litrun++)
    enc = rep1(enc,
               "                            : lzmesh_u3_score(r0len, r0dist,\n"
               "                                              litrun + 1u) > sc))) {\n"
               "                litrun++;",
               "                            : lzmesh_u3_score(r0len, r0dist,\n"
               "                                              litrun + 1u) > sc))) {\n"
               "                P22_R0WIN(clen, r0len, r0dist);\n"
               "                litrun++;",
               "r0-win")

    # L9 h-win insert
    enc = rep1(enc,
               "            } else if (hhave\n"
               "                && lzmesh_t4_hash_win(level, hlen, hdist, clen,\n"
               "                                      cdist, litrun, sc)) {\n"
               "                litrun++;",
               "            } else if (hhave\n"
               "                && lzmesh_t4_hash_win(level, hlen, hdist, clen,\n"
               "                                      cdist, litrun, sc)) {\n"
               "                P22_HWIN(hlen);\n"
               "                litrun++;",
               "h-win")

    # M4 +2 leg: hoist rep call (semantics-identical), capture eval/have, win insert
    enc = rep1(enc,
               "            if (level == 9 && lzmesh_m4_on() && !chal_win) {\n"
               "                uint32_t n2len = 0u, n2dist = 0u;\n"
               "                if (lzmesh_u37_rep_best(src, size, pos + 2u, recent, 1u,\n"
               "                                        &n2len, &n2dist, level,\n"
               "                                        lzmesh_u8_relax_on() ? 1 : 0)\n"
               "                    && lzmesh_j3_p2_win(clen, cdist, n2len)) {\n"
               "                    lzmesh_i5_direct(big, small, src, size, pos + 1u, hb,",
               "            if (level == 9 && lzmesh_m4_on() && !chal_win) {\n"
               "                uint32_t n2len = 0u, n2dist = 0u;\n"
               "                int n2have_tmp;\n"
               "                P22_N2EVAL();\n"
               "                n2have_tmp = lzmesh_u37_rep_best(src, size, pos + 2u, recent, 1u,\n"
               "                                        &n2len, &n2dist, level,\n"
               "                                        lzmesh_u8_relax_on() ? 1 : 0);\n"
               "                P22_N2HAVE(n2have_tmp, n2len, n2dist);\n"
               "                if (n2have_tmp\n"
               "                    && lzmesh_j3_p2_win(clen, cdist, n2len)) {\n"
               "                    P22_N2WIN(n2len);\n"
               "                    lzmesh_i5_direct(big, small, src, size, pos + 1u, hb,",
               "n2-leg")

    # lazy-block end: dump row
    enc = rep1(enc,
               "            }\n"
               "        }\n"
               "        if (!chave) {",
               "            }\n"
               "            P22_END();\n"
               "        }\n"
               "        if (!chave) {",
               "duel-end")

    # take record
    enc = rep1(enc,
               "            toks[ntok].mlen = clen;",
               "            toks[ntok].mlen = clen;\n"
               "            P22_TAKE(cis_rep, clen);",
               "take-record")

    open(ENC_CP, "w").write(enc)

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
