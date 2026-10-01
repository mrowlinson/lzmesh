#!/usr/bin/env python3
"""p22-memo Q2: L9 store-path census probe (direct/span/flood/skipback + tags).

Builds tmp/p22memo/q4probe from a COPY of port sources (port/ untouched).
Site IDs for i5_direct calls: 0=pos0init 1=lazypre 2=n2lit 3=peek 4=skipwalk
5=takemA 6=takemB 7=drain-pm. Writer tags per big slot: 1=h1 2=h2 (+func).
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
ENC_SRC = os.path.join(WT, "port", "src", "lzmesh_enc.c")
DEC_SRC = os.path.join(WT, "port", "src", "lzmesh_dec.c")
CLI_SRC = os.path.join(WT, "port", "src", "port_cli.c")
INC = os.path.join(WT, "port", "include")
ENC_CP = os.path.join(HERE, "enc_q4.c")
PROBE = os.path.join(HERE, "q4probe")


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, f"{tag}: anchor x{n}, want 1"
    return src.replace(old, new, 1)


GLOBALS = r'''
static int p22_site = -1;
static unsigned long long p22_dcall[8]={0,0,0,0,0,0,0,0};
static unsigned long long p22_h3e=0,p22_h3ow=0,p22_h3redir=0,p22_h3other=0;
static unsigned long long p22_dkd=0,p22_df3=0,p22_dns=0,p22_dtc=0;
static unsigned long long p22_dh2=0,p22_dh1=0;
static unsigned long long p22_spanc=0,p22_spanb=0,p22_spanrun=0;
static unsigned long long p22_s3e=0,p22_s3store=0,p22_s3rule=0;
static unsigned long long p22_skd=0,p22_sf3=0,p22_sns=0,p22_stc=0,p22_sf3rec=0;
static unsigned long long p22_end1e=0,p22_end1s=0;
static unsigned long long p22_legA=0,p22_legB=0,p22_legBtm=0,p22_legBot=0;
static unsigned long long p22_s2e=0,p22_s2store=0,p22_s2skip=0,p22_s1store=0;
static unsigned long long p22_f3e=0,p22_f3store=0,p22_fkd=0,p22_ff3=0,p22_fns=0,p22_ftc=0,p22_fzero=0;
static unsigned long long p22_f2e=0,p22_f2store=0,p22_f1store=0;
static unsigned long long p22_k2e=0,p22_k2store=0,p22_k1store=0;
static unsigned long long p22_win2=0;
static unsigned long long p22_g6=0,p22_g6b=0;
static unsigned long long p22_h1pass=0,p22_h1win=0;
static unsigned long long p22_h1pass_h1=0,p22_h1pass_h2=0,p22_h1pass_no=0;
static unsigned long long p22_h1win_h1=0,p22_h1win_h2=0,p22_h1win_no=0;
static unsigned char *p22_wtag=NULL; static size_t p22_wn=0;
static uint32_t p22_s1cur=0;
static void p22_wtag_reset(size_t n) {
    free(p22_wtag); p22_wtag=NULL; p22_wn=0;
    if (n==0u) return;
    p22_wtag=(unsigned char*)calloc(n,1); if(p22_wtag!=NULL) p22_wn=n;
}
#define P22_TAG(s, k) do { if ((size_t)(s) < p22_wn) p22_wtag[(size_t)(s)]=(k); } while (0)
static void p22_h1hit_rec(uint32_t s1) {
    unsigned char t = 0;
    p22_s1cur = s1;
    if ((size_t)s1 < p22_wn) t = p22_wtag[(size_t)s1];
    p22_h1pass++;
    if (t==1) p22_h1pass_h1++; else if (t==2) p22_h1pass_h2++; else p22_h1pass_no++;
}
static void p22_h1win_rec(void) {
    unsigned char t = 0;
    if ((size_t)p22_s1cur < p22_wn) t = p22_wtag[(size_t)p22_s1cur];
    p22_h1win++;
    if (t==1) p22_h1win_h1++; else if (t==2) p22_h1win_h2++; else p22_h1win_no++;
}
__attribute__((destructor)) static void p22_dump_q4(void) {
    const char *p = getenv("LZMESH_Q4");
    FILE *f; int i;
    if (p==NULL||*p=='\0') return;
    f=fopen(p,"w"); if(f==NULL) return;
    for(i=0;i<8;i++) fprintf(f,"dcall%d\t%llu\n",i,p22_dcall[i]);
    fprintf(f,"h3e\t%llu\nh3ow\t%llu\nh3redir\t%llu\nh3other\t%llu\n",p22_h3e,p22_h3ow,p22_h3redir,p22_h3other);
    fprintf(f,"dkd\t%llu\ndf3\t%llu\ndns\t%llu\ndtc\t%llu\n",p22_dkd,p22_df3,p22_dns,p22_dtc);
    fprintf(f,"dh2\t%llu\ndh1\t%llu\n",p22_dh2,p22_dh1);
    fprintf(f,"spanc\t%llu\nspanb\t%llu\nspanrun\t%llu\n",p22_spanc,p22_spanb,p22_spanrun);
    fprintf(f,"s3e\t%llu\ns3store\t%llu\ns3rule\t%llu\n",p22_s3e,p22_s3store,p22_s3rule);
    fprintf(f,"skd\t%llu\nsf3\t%llu\nsns\t%llu\nstc\t%llu\nsf3rec\t%llu\n",p22_skd,p22_sf3,p22_sns,p22_stc,p22_sf3rec);
    fprintf(f,"end1e\t%llu\nend1s\t%llu\n",p22_end1e,p22_end1s);
    fprintf(f,"legA\t%llu\nlegB\t%llu\nlegBtm\t%llu\nlegBot\t%llu\n",p22_legA,p22_legB,p22_legBtm,p22_legBot);
    fprintf(f,"s2e\t%llu\ns2store\t%llu\ns2skip\t%llu\ns1store\t%llu\n",p22_s2e,p22_s2store,p22_s2skip,p22_s1store);
    fprintf(f,"f3e\t%llu\nf3store\t%llu\nfkd\t%llu\nff3\t%llu\nfns\t%llu\nftc\t%llu\nfzero\t%llu\n",p22_f3e,p22_f3store,p22_fkd,p22_ff3,p22_fns,p22_ftc,p22_fzero);
    fprintf(f,"f2e\t%llu\nf2store\t%llu\nf1store\t%llu\n",p22_f2e,p22_f2store,p22_f1store);
    fprintf(f,"k2e\t%llu\nk2store\t%llu\nk1store\t%llu\n",p22_k2e,p22_k2store,p22_k1store);
    fprintf(f,"win2\t%llu\ng6\t%llu\ng6b\t%llu\n",p22_win2,p22_g6,p22_g6b);
    fprintf(f,"h1pass\t%llu\nh1win\t%llu\n",p22_h1pass,p22_h1win);
    fprintf(f,"h1pass_h1\t%llu\nh1pass_h2\t%llu\nh1pass_no\t%llu\n",p22_h1pass_h1,p22_h1pass_h2,p22_h1pass_no);
    fprintf(f,"h1win_h1\t%llu\nh1win_h2\t%llu\nh1win_no\t%llu\n",p22_h1win_h1,p22_h1win_h2,p22_h1win_no);
    fclose(f);
}
'''


def brace_call(src, anchor, site, tag, after=False):
    """Wrap the i5_direct call near anchor in { p22_site=N; call; }.
    after=False: call starts before anchor (rfind); True: after anchor."""
    n = src.count(anchor)
    assert n == 1, f"{tag}-anchor: x{n}"
    ai = src.index(anchor)
    if after:
        ci = src.index("lzmesh_i5_direct(", ai)
    else:
        ci = src.rfind("lzmesh_i5_direct(", 0, ai)
        assert ci != -1, f"{tag}: no call before anchor"
    end = src.index(");", ci) + 2
    stmt = src[ci:end]
    assert stmt.count("lzmesh_i5_direct(") == 1, f"{tag}: stmt span"
    return (src[:ci] + "{ p22_site=%d; " % site + stmt + " }" + src[end:])


def repn(src, old, new, want, tag):
    n = src.count(old)
    assert n == want, f"{tag}: anchor x{n}, want {want}"
    return src.replace(old, new)


def main():
    enc = open(ENC_SRC).read()
    enc = rep1(enc, '#include <stdlib.h>',
               '#include <stdlib.h>\n' + GLOBALS, "globals")

    # tag reset at big memset
    enc = rep1(enc, "memset(big, 0xFF, nbig * sizeof *big);",
               "memset(big, 0xFF, nbig * sizeof *big), p22_wtag_reset(nbig);",
               "tag-reset")

    # ---- site tags (brace-wrap each direct call) ----
    enc = brace_call(enc, "size, p->pm, hb, 0u, md,", 7, "s7")
    enc = brace_call(enc, "size, 0u, hb, 0u, &i5md,", 0, "s0")
    enc = brace_call(enc, "size, pos, hb, 0u,", 1, "s1")
    enc = brace_call(enc, "pos + 1u, hb,", 2, "s2")
    enc = brace_call(enc, "size, f3_pp, hb, f3_le,", 3, "s3")
    enc = brace_call(enc, "size, pos, hb, last_end,", 4, "s4")
    enc = brace_call(enc,
                     "                if (!chal_win && !pre_stored && !cis_rep)\n"
                     "                    lzmesh_i5_direct(",
                     5, "s5", after=True)
    enc = brace_call(enc, "if (!o4_skip)", 6, "s6", after=True)

    # ---- direct body: call count + h3 decision + h2/h1 ----
    enc = rep1(enc,
               "                             const unsigned char *i5m,\n"
               "                             const unsigned char *i5ts) {\n"
               "    if (pos + 3u <= size) {",
               "                             const unsigned char *i5m,\n"
               "                             const unsigned char *i5ts) {\n"
               "    if (p22_site>=0 && p22_site<8) p22_dcall[p22_site]++;\n"
               "    if (pos + 3u <= size) {",
               "dcount")
    enc = rep1(enc,
               "        if (!kdskip && !f3skip && !nsskip && !tcskip) {\n"
               "            lzmesh_w9_prev_record(md->qlink, cur, pos);\n"
               "            small[s3] = (uint32_t)pos;\n"
               "        }\n"
               "        else if (f3skip && !kdskip && md->f3skip != NULL)\n"
               "            md->f3skip[s3] = (uint32_t)pos;",
               "        p22_h3e++; if(kdskip)p22_dkd++; if(f3skip)p22_df3++;\n"
               "        if(nsskip)p22_dns++; if(tcskip)p22_dtc++;\n"
               "        if (!kdskip && !f3skip && !nsskip && !tcskip) {\n"
               "            lzmesh_w9_prev_record(md->qlink, cur, pos);\n"
               "            small[s3] = (uint32_t)pos; p22_h3ow++;\n"
               "        }\n"
               "        else if (f3skip && !kdskip && md->f3skip != NULL) {\n"
               "            md->f3skip[s3] = (uint32_t)pos; p22_h3redir++; }\n"
               "        else p22_h3other++;",
               "dh3")
    enc = rep1(enc,
               '            lzmesh_i5_tr(s, pos, "direct");\n'
               "        big[s] = (uint32_t)pos;",
               '            lzmesh_i5_tr(s, pos, "direct");\n'
               "        big[s] = (uint32_t)pos; p22_dh2++; P22_TAG(s,2);",
               "dh2")
    enc = rep1(enc,
               '            lzmesh_i5_tr(s1, pos, "direct1");\n'
               "        big[s1] = (uint32_t)pos;",
               '            lzmesh_i5_tr(s1, pos, "direct1");\n'
               "        big[s1] = (uint32_t)pos; p22_dh1++; P22_TAG(s1,1);",
               "dh1")

    # ---- span: call + per-pos + h3 legs + gates ----
    enc = rep1(enc,
               "    int u9 = md->u9;\n"
               "    size_t i;\n"
               "    for (i = span_lo; i < end; i++) {",
               "    int u9 = md->u9;\n"
               "    size_t i;\n"
               "    p22_spanc++;\n"
               "    for (i = span_lo; i < end; i++) {\n"
               "        p22_spanb++;",
               "spanloop")
    enc = rep1(enc,
               "        if (((md->run) & 2) && lzmesh_i5_isrun(src, size, i))\n"
               "            continue;",
               "        if (((md->run) & 2) && lzmesh_i5_isrun(src, size, i)) {\n"
               "            p22_spanrun++; continue; }",
               "spanrun")
    enc = rep1(enc,
               "                    if (rl >= 4u)\n"
               "                        skip = 1;",
               "                    p22_end1e++;\n"
               "                    if (rl >= 4u) { skip = 1; p22_end1s++; }",
               "end1")
    enc = rep1(enc,
               "                    if (legA || legB)\n"
               "                        skip = 1;",
               "                    if (legA) p22_legA++;\n"
               "                    if (legB) { p22_legB++;\n"
               "                        if (cur==(uint32_t)tm) p22_legBtm++;\n"
               "                        else p22_legBot++; }\n"
               "                    if (legA || legB)\n"
               "                        skip = 1;",
               "legAB")
    enc = rep1(enc,
               "            if (!skip && !kdskip && !f3skip && !nsskip && !tcskip) {",
               "            p22_s3e++; if(kdskip)p22_skd++; if(f3skip)p22_sf3++;\n"
               "            if(nsskip)p22_sns++; if(tcskip)p22_stc++;\n"
               "            if (!skip && !kdskip && !f3skip && !nsskip && !tcskip) {",
               "s3eval")
    enc = rep1(enc,
               '                    lzmesh_i5_tr(s, i, "span3");\n'
               "                lzmesh_w9_prev_record(md->qlink, cur, i);\n"
               "                small[s] = (uint32_t)i;",
               '                    lzmesh_i5_tr(s, i, "span3");\n'
               "                lzmesh_w9_prev_record(md->qlink, cur, i);\n"
               "                small[s] = (uint32_t)i; p22_s3store++;",
               "s3store")
    enc = rep1(enc,
               "                if (f3skip && !skip && !kdskip && md->f3skip != NULL)\n"
               "                    md->f3skip[s] = (uint32_t)i;",
               "                if (skip) p22_s3rule++;\n"
               "                if (f3skip && !skip && !kdskip && md->f3skip != NULL) {\n"
               "                    md->f3skip[s] = (uint32_t)i; p22_sf3rec++; }",
               "s3skip")
    # span h2 arm
    enc = rep1(enc,
               "            if (md->p0 && s == 0u)\n"
               "                skip = 1;\n"
               "            if (!skip) {",
               "            if (md->p0 && s == 0u)\n"
               "                skip = 1;\n"
               "            p22_s2e++; if (skip) p22_s2skip++;\n"
               "            if (!skip) {",
               "s2eval")
    enc = rep1(enc,
               '                    lzmesh_i5_tr(s, i, "span");\n'
               "                big[s] = (uint32_t)i;",
               '                    lzmesh_i5_tr(s, i, "span");\n'
               "                big[s] = (uint32_t)i; p22_s2store++; P22_TAG(s,2);",
               "s2store")
    enc = rep1(enc,
               '                        lzmesh_i5_tr(s1, i, "span1");\n'
               "                    big[s1] = (uint32_t)i;",
               '                        lzmesh_i5_tr(s1, i, "span1");\n'
               "                    big[s1] = (uint32_t)i; p22_s1store++; P22_TAG(s1,1);",
               "s1store")

    # ---- flood ----
    enc = rep1(enc,
               "            if (cur != 0u && !kdskip && !f3skip && !nsskip && !tcskip) {",
               "            p22_f3e++; if(kdskip)p22_fkd++; if(f3skip)p22_ff3++;\n"
               "            if(nsskip)p22_fns++; if(tcskip)p22_ftc++;\n"
               "            if (cur==0u) p22_fzero++;\n"
               "            if (cur != 0u && !kdskip && !f3skip && !nsskip && !tcskip) {",
               "f3eval")
    enc = rep1(enc,
               "                lzmesh_w9_prev_record(md->qlink, cur, i);\n"
               "                small[s] = (uint32_t)i;\n"
               "            } else if (nsskip) {",
               "                lzmesh_w9_prev_record(md->qlink, cur, i);\n"
               "                small[s] = (uint32_t)i; p22_f3store++;\n"
               "            } else if (nsskip) {",
               "f3store")
    enc = rep1(enc,
               '                    lzmesh_i5_tr(s, i, "flood2");\n'
               "                big[s] = (uint32_t)i;",
               '                    lzmesh_i5_tr(s, i, "flood2");\n'
               "                big[s] = (uint32_t)i; p22_f2store++; P22_TAG(s,2);",
               "f2store")
    enc = rep1(enc,
               "            if (big[s] != 0u) {\n"
               "                if (md->ho_trh)\n"
               '                    lzmesh_i5_tr(s, i, "flood2");',
               "            p22_f2e++;\n"
               "            if (big[s] != 0u) {\n"
               "                if (md->ho_trh)\n"
               '                    lzmesh_i5_tr(s, i, "flood2");',
               "f2eval")
    enc = rep1(enc,
               '                    lzmesh_i5_tr(s, i, "flood1");\n'
               "                big[s] = (uint32_t)i;",
               '                    lzmesh_i5_tr(s, i, "flood1");\n'
               "                big[s] = (uint32_t)i; p22_f1store++; P22_TAG(s,1);",
               "f1store")

    # ---- skipback ----
    enc = rep1(enc,
               "        if (i + 5u <= size) {\n"
               "            uint32_t s = lzmesh_u2_h2(lzmesh_u2_load_n(src + i, 5u),\n"
               "                                      hb);\n"
               "            if (md->ho_trh)",
               "        if (i + 5u <= size) {\n"
               "            p22_k2e++;\n"
               "            uint32_t s = lzmesh_u2_h2(lzmesh_u2_load_n(src + i, 5u),\n"
               "                                      hb);\n"
               "            if (md->ho_trh)",
               "k2eval")
    enc = rep1(enc,
               '                lzmesh_i5_tr(s, i, "skip2");\n'
               "            big[s] = (uint32_t)i;",
               '                lzmesh_i5_tr(s, i, "skip2");\n'
               "            big[s] = (uint32_t)i; p22_k2store++; P22_TAG(s,2);",
               "k2store")
    enc = rep1(enc,
               '                lzmesh_i5_tr(s, i, "skip1");\n'
               "            big[s] = (uint32_t)i;",
               '                lzmesh_i5_tr(s, i, "skip1");\n'
               "            big[s] = (uint32_t)i; p22_k1store++; P22_TAG(s,1);",
               "k1store")

    # ---- catchup win2 ----
    enc = rep1(enc,
               '                    lzmesh_i5_tr(s, i, "win2");\n'
               "                big[s] = (uint32_t)i;",
               '                    lzmesh_i5_tr(s, i, "win2");\n'
               "                big[s] = (uint32_t)i; p22_win2++; P22_TAG(s,2);",
               "win2")

    # ---- g6 tags + counts (expect 0 at L9) ----
    enc = rep1(enc,
               "                                  unsigned char *stored) {",
               "                                  unsigned char *stored) {\n    p22_g6++;",
               "g6count")
    enc = repn(enc,
               "        big[lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb)] = (uint32_t)ins;",
               "        big[lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb)] = (uint32_t)ins; P22_TAG(lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb),2);",
               2, "g6h2fast")
    enc = repn(enc,
               "        big[lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb)] = (uint32_t)ins;",
               "        big[lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb)] = (uint32_t)ins; P22_TAG(lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb),1);",
               2, "g6h1fast")
    enc = rep1(enc,
               "static void lzmesh_u37_g6_store_big(uint32_t *big,\n"
               "                                    const uint8_t *src, size_t size, size_t ins,\n"
               "                                    unsigned hb) {",
               "static void lzmesh_u37_g6_store_big(uint32_t *big,\n"
               "                                    const uint8_t *src, size_t size, size_t ins,\n"
               "                                    unsigned hb) {\n"
               "    p22_g6b++;",
               "g6bcount")

    # ---- h1-leg hit/win tag read (leg-1 only, width 7u) ----
    enc = rep1(enc,
               "        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n"
               "            && lzmesh_u2_head_eq(src + pos, src + q, 7u)) {",
               "        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n"
               "            && lzmesh_u2_head_eq(src + pos, src + q, 7u)) {\n"
               "            { uint32_t s1 = lzmesh_u2_h1((p11_fused ? (p11_w8 & 0xFFFFFFFFFFFFFFull) : lzmesh_u2_load_n(src + pos, 7u)), hb); p22_h1hit_rec(s1); }",
               "h1hit")
    enc = rep1(enc,
               "            if (ln < 7u || !lzmesh_u37_loss_ok(ln, dist, 0))\n"
               "                return 0; /* strict: winner fail = miss */",
               "            if (ln < 7u || !lzmesh_u37_loss_ok(ln, dist, 0))\n"
               "                return 0; /* strict: winner fail = miss */\n"
               "            p22_h1win_rec();",
               "h1win")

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
