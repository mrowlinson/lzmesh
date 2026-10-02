#!/usr/bin/env python3
# fwport_dec.py — r10-memo: forward-port R4MEMO dec-census hooks onto tip
# lzmesh_dec.c COPY. Bed-only. Output excluded-regen; this script is the rig.
# Usage: fwport_dec.py <tip-dec.c> <out-census.c>
# R4MDEC lines byte-compatible with r4take.py/ANSWER-r4-* parsers.
# R10MDEC lines are NEW cuts (fast/generic path split, lit-inline split).
import sys

SRC, DST = sys.argv[1], sys.argv[2]
src = open(SRC).read()

HDR = r'''
/* R10MEMO decode census (owner: r10-memo; -DLZMESH_R4MEMO_CENSUS=1 only).
 * Forward-port of R4MEMO hooks (lanes/r4-memo@b321eab4a) onto tip dec.c.
 * Tip replay has TWO loops (R4 fast + generic); both hooked, same R4MDEC
 * counters. R10 additions: fast/generic path split + lit-inline split
 * (R10MDEC lines). Zero codegen impact when flag off. Dump gated on
 * LZMESH_R4MEMO_DCENSUS=1 at exit (one decode per process); take-dump on
 * LZMESH_R4MEMO_TAKEDUMP=<path>. */
#ifdef LZMESH_R4MEMO_CENSUS
#include <stdio.h>
#include <stdlib.h>
typedef struct {
    unsigned long long raw_blocks, comp_blocks, end_seen, raw_bytes,
        comp_bytes;
    unsigned long long tokens, litonly, cap_legs;
    unsigned long long run0, run1, run1_7, run8_31, run32p, clamp_lit;
    unsigned long long mcell_c[9], mcell_b[9];
    unsigned long long clamp_match;
    unsigned long long rep, newd, suf_fetch, sb0;
    unsigned long long dge_hit, dge_call, take0;
    unsigned long long lit_set_c, lit_set_b, lit_cpy_c, lit_cpy_b,
        lit_loop_c, lit_loop_b;
    unsigned long long tok_set, tok_cpy, tok_loop, dist_set, dist_cpy,
        dist_null, lit_esc, match_esc, sfx_u64, sfx_call;
} lzmesh_r4d_t;
static lzmesh_r4d_t lzmesh_r4d;
typedef struct {
    unsigned long long fast_tok, gen_tok;
    unsigned long long lit_inl_c, lit_inl_b, lit_mem_c, lit_mem_b;
    unsigned long long fast_blk, gen_blk;
    unsigned long long g_tokmode, g_tokp, g_litmode, g_litp;
    unsigned long long g_distmode, g_distp, g_lanes, g_room;
    unsigned long long sbc[32];
} lzmesh_r10d_t;
static lzmesh_r10d_t lzmesh_r10d;
static FILE *lzmesh_r4d_tf;
static int lzmesh_r4d_tried;
#define R4D_INC(f) (lzmesh_r4d.f++)
#define R4D_ADD(f, v) (lzmesh_r4d.f += (unsigned long long)(v))
#define R10D_INC(f) (lzmesh_r10d.f++)
#define R10D_ADD(f, v) (lzmesh_r10d.f += (unsigned long long)(v))
static void lzmesh_r4d_topen(void) {
    const char *p;
    if (lzmesh_r4d_tried)
        return;
    lzmesh_r4d_tried = 1;
    p = getenv("LZMESH_R4MEMO_TAKEDUMP");
    if (p == NULL || p[0] == '\0')
        return;
    lzmesh_r4d_tf = fopen(p, "w");
    if (lzmesh_r4d_tf != NULL)
        fprintf(lzmesh_r4d_tf, "# take v1 lit_start lit_len m_start m_len d sel sb\n");
}
static void __attribute__((destructor)) lzmesh_r4d_dump(void) {
    const char *e = getenv("LZMESH_R4MEMO_DCENSUS");
    if (lzmesh_r4d_tf != NULL) {
        fclose(lzmesh_r4d_tf);
        lzmesh_r4d_tf = NULL;
    }
    if (e == NULL || e[0] == '\0' || atoi(e) == 0)
        return;
    fprintf(stderr,
        "R4MDEC blocks raw=%llu comp=%llu end=%llu rawB=%llu compB=%llu\n",
        lzmesh_r4d.raw_blocks, lzmesh_r4d.comp_blocks,
        lzmesh_r4d.end_seen, lzmesh_r4d.raw_bytes,
        lzmesh_r4d.comp_bytes);
    fprintf(stderr, "R4MDEC tokens=%llu litonly=%llu caplegs=%llu\n",
        lzmesh_r4d.tokens, lzmesh_r4d.litonly, lzmesh_r4d.cap_legs);
    fprintf(stderr,
        "R4MDEC run0=%llu run1=%llu run1_7=%llu run8_31=%llu run32p=%llu clampl=%llu\n",
        lzmesh_r4d.run0, lzmesh_r4d.run1, lzmesh_r4d.run1_7,
        lzmesh_r4d.run8_31, lzmesh_r4d.run32p, lzmesh_r4d.clamp_lit);
    fprintf(stderr, "R4MDEC rep=%llu new=%llu suffix=%llu sb0=%llu\n",
        lzmesh_r4d.rep, lzmesh_r4d.newd, lzmesh_r4d.suf_fetch,
        lzmesh_r4d.sb0);
    fprintf(stderr, "R4MDEC dgehit=%llu dgecall=%llu take0=%llu clampm=%llu\n",
        lzmesh_r4d.dge_hit, lzmesh_r4d.dge_call, lzmesh_r4d.take0,
        lzmesh_r4d.clamp_match);
    fprintf(stderr,
        "R4MDEC litc set=%llu/%llu cpy=%llu/%llu loop=%llu/%llu\n",
        lzmesh_r4d.lit_set_c, lzmesh_r4d.lit_set_b,
        lzmesh_r4d.lit_cpy_c, lzmesh_r4d.lit_cpy_b,
        lzmesh_r4d.lit_loop_c, lzmesh_r4d.lit_loop_b);
    fprintf(stderr,
        "R4MDEC legs tok=%llu/%llu/%llu dist=%llu/%llu/%llu "
        "lesc=%llu mesc=%llu sfx=%llu/%llu\n",
        lzmesh_r4d.tok_set, lzmesh_r4d.tok_cpy, lzmesh_r4d.tok_loop,
        lzmesh_r4d.dist_set, lzmesh_r4d.dist_cpy,
        lzmesh_r4d.dist_null, lzmesh_r4d.lit_esc,
        lzmesh_r4d.match_esc, lzmesh_r4d.sfx_u64,
        lzmesh_r4d.sfx_call);
    fprintf(stderr,
        "R4MDEC mc c0=%llu b0=%llu c1=%llu b1=%llu c2=%llu b2=%llu "
        "c3=%llu b3=%llu c4=%llu b4=%llu c5=%llu b5=%llu "
        "c6=%llu b6=%llu c7=%llu b7=%llu c8=%llu b8=%llu\n",
        lzmesh_r4d.mcell_c[0], lzmesh_r4d.mcell_b[0],
        lzmesh_r4d.mcell_c[1], lzmesh_r4d.mcell_b[1],
        lzmesh_r4d.mcell_c[2], lzmesh_r4d.mcell_b[2],
        lzmesh_r4d.mcell_c[3], lzmesh_r4d.mcell_b[3],
        lzmesh_r4d.mcell_c[4], lzmesh_r4d.mcell_b[4],
        lzmesh_r4d.mcell_c[5], lzmesh_r4d.mcell_b[5],
        lzmesh_r4d.mcell_c[6], lzmesh_r4d.mcell_b[6],
        lzmesh_r4d.mcell_c[7], lzmesh_r4d.mcell_b[7],
        lzmesh_r4d.mcell_c[8], lzmesh_r4d.mcell_b[8]);
    fprintf(stderr, "R10MDEC path fast=%llu generic=%llu\n",
        lzmesh_r10d.fast_tok, lzmesh_r10d.gen_tok);
    fprintf(stderr, "R10MDEC litinl inl=%llu/%llu mem=%llu/%llu\n",
        lzmesh_r10d.lit_inl_c, lzmesh_r10d.lit_inl_b,
        lzmesh_r10d.lit_mem_c, lzmesh_r10d.lit_mem_b);
    fprintf(stderr, "R10MDEC blk fast=%llu gen=%llu\n",
        lzmesh_r10d.fast_blk, lzmesh_r10d.gen_blk);
    fprintf(stderr, "R10MDEC greason tokmode=%llu tokp=%llu litmode=%llu litp=%llu "
        "distmode=%llu distp=%llu lanes=%llu room=%llu\n",
        lzmesh_r10d.g_tokmode, lzmesh_r10d.g_tokp, lzmesh_r10d.g_litmode,
        lzmesh_r10d.g_litp, lzmesh_r10d.g_distmode, lzmesh_r10d.g_distp,
        lzmesh_r10d.g_lanes, lzmesh_r10d.g_room);
    fprintf(stderr,
        "R10MDEC sbh %llu %llu %llu %llu %llu %llu %llu %llu "
        "%llu %llu %llu %llu %llu %llu %llu %llu "
        "%llu %llu %llu %llu %llu %llu %llu %llu "
        "%llu %llu %llu %llu %llu %llu %llu %llu\n",
        lzmesh_r10d.sbc[0], lzmesh_r10d.sbc[1], lzmesh_r10d.sbc[2],
        lzmesh_r10d.sbc[3], lzmesh_r10d.sbc[4], lzmesh_r10d.sbc[5],
        lzmesh_r10d.sbc[6], lzmesh_r10d.sbc[7], lzmesh_r10d.sbc[8],
        lzmesh_r10d.sbc[9], lzmesh_r10d.sbc[10], lzmesh_r10d.sbc[11],
        lzmesh_r10d.sbc[12], lzmesh_r10d.sbc[13], lzmesh_r10d.sbc[14],
        lzmesh_r10d.sbc[15], lzmesh_r10d.sbc[16], lzmesh_r10d.sbc[17],
        lzmesh_r10d.sbc[18], lzmesh_r10d.sbc[19], lzmesh_r10d.sbc[20],
        lzmesh_r10d.sbc[21], lzmesh_r10d.sbc[22], lzmesh_r10d.sbc[23],
        lzmesh_r10d.sbc[24], lzmesh_r10d.sbc[25], lzmesh_r10d.sbc[26],
        lzmesh_r10d.sbc[27], lzmesh_r10d.sbc[28], lzmesh_r10d.sbc[29],
        lzmesh_r10d.sbc[30], lzmesh_r10d.sbc[31]);
}
#else
#define R4D_INC(f) do { } while (0)
#define R4D_ADD(f, v) do { } while (0)
#define R10D_INC(f) do { } while (0)
#define R10D_ADD(f, v) do { } while (0)
#endif
'''

# ---- region split -------------------------------------------------------
FAST_START = "        lanes != NULL && room > (size_t)ds) {"
GEN_START = "    } else {\n    for (ti = 0; ti < ss[0].n; ti++) {"
GEN_END = "    } /* R4-DECRES: end else (generic loop above byte-verbatim). */"
i_fast = src.index(FAST_START)
i_gen = src.index(GEN_START)
i_gend = src.index(GEN_END)
head, fast, gen, tail = src[:i_fast], src[i_fast:i_gen], src[i_gen:i_gend], src[i_gend:]

def once(region, old, new, tag):
    n = region.count(old)
    assert n == 1, "%s: %d hits" % (tag, n)
    return region.replace(old, new, 1)

# ---- head: header block + topen ------------------------------------------
HDR_ANCH = "/* === container/framing + lzmesh_decoded_size (owner: u1) === */"
head = once(head, HDR_ANCH, HDR + "\n" + HDR_ANCH, "hdr")
TOPEN_ANCH = "    *out_n = (size_t)0;\n    *cap_hit = 0;\n"
head = once(head, TOPEN_ANCH, TOPEN_ANCH +
            "#ifdef LZMESH_R4MEMO_CENSUS\n    lzmesh_r4d_topen();\n#endif\n",
            "topen")

# ---- generic loop (R4 verbatim, 8sp base) ---------------------------------
gen = once(gen, "        uint32_t i;\n        size_t take;\n        int lok;\n",
           "        uint32_t i;\n        size_t take;\n        int lok;\n"
           "#ifdef LZMESH_R4MEMO_CENSUS\n"
           "        size_t r4_w0 = (size_t)0;\n"
           "        size_t r4_ltake = (size_t)0;\n"
           "        uint32_t r4_sb = (uint32_t)0;\n#endif\n", "g-decl")
gen = once(gen, "        /* P2-bitio: direct tok fetch (ti<n by loop bound). */",
           "#ifdef LZMESH_R4MEMO_CENSUS\n        r4_w0 = wblk;\n#endif\n"
           "        /* P2-bitio: direct tok fetch (ti<n by loop bound). */",
           "g-w0")
gen = once(gen,
           "        if (tok_mode == (uint32_t)1) {\n"
           "            t = tok_fill;\n"
           "        } else if (tok_p != NULL) {\n"
           "            t = tok_p[ti];\n"
           "        } else if (lz_u3_ss_byte(&ss[0], ti, &t) != LZ_U3_OK) {\n"
           "            return LZ_U3_FAIL;\n"
           "        }",
           "        if (tok_mode == (uint32_t)1) {\n"
           "            t = tok_fill;\n"
           "            R4D_INC(tok_set);\n"
           "        } else if (tok_p != NULL) {\n"
           "            t = tok_p[ti];\n"
           "            R4D_INC(tok_cpy);\n"
           "        } else if (lz_u3_ss_byte(&ss[0], ti, &t) != LZ_U3_OK) {\n"
           "            return LZ_U3_FAIL;\n"
           "        } else {\n"
           "            R4D_INC(tok_loop);\n"
           "        }", "g-tok")
gen = once(gen,
           "            lok = lz_u3_lit_run(lit_f, &ss[1], &len_used, &run);\n",
           "            lok = lz_u3_lit_run(lit_f, &ss[1], &len_used, &run);\n"
           "            R4D_INC(lit_esc);\n", "g-lit-esc")
gen = once(gen, "            size_t nn = room - wblk;\n            size_t k;\n",
           "            size_t nn = room - wblk;\n            size_t k;\n"
           "            R4D_INC(cap_legs);\n", "g-capleg-lit")
gen = once(gen, "            memset(dst + w_tot + wblk, lit_fill, take);\n",
           "            memset(dst + w_tot + wblk, lit_fill, take);\n"
           "            R4D_INC(lit_set_c);\n"
           "            R4D_ADD(lit_set_b, take);\n"
           "            R10D_INC(lit_mem_c);\n"
           "            R10D_ADD(lit_mem_b, take);\n", "g-lit-set")
gen = once(gen,
           "            memcpy(dst + w_tot + wblk, lit_p + lit_used, take);\n",
           "            memcpy(dst + w_tot + wblk, lit_p + lit_used, take);\n"
           "            R4D_INC(lit_cpy_c);\n"
           "            R4D_ADD(lit_cpy_b, take);\n"
           "            R10D_INC(lit_mem_c);\n"
           "            R10D_ADD(lit_mem_b, take);\n", "g-lit-cpy")
gen = once(gen,
           "                dst[w_tot + wblk + (size_t)i] = lb;\n"
           "            }\n        }\n        lit_used += (uint32_t)take;\n",
           "                dst[w_tot + wblk + (size_t)i] = lb;\n"
           "            }\n"
           "            R4D_INC(lit_loop_c);\n"
           "            R4D_ADD(lit_loop_b, take);\n"
           "            R10D_INC(lit_mem_c);\n"
           "            R10D_ADD(lit_mem_b, take);\n"
           "        }\n        lit_used += (uint32_t)take;\n", "g-lit-loop")
gen = once(gen, "        lit_used += (uint32_t)take;\n        wblk += take;\n"
               "        /* (3) dist-resolve C14 before C13.",
           "        lit_used += (uint32_t)take;\n"
           "#ifdef LZMESH_R4MEMO_CENSUS\n"
           "        r4_ltake = take;\n"
           "        if (run == (uint32_t)0)\n"
           "            R4D_INC(run0);\n"
           "        else if (run < (uint32_t)8) {\n"
           "            if (run == (uint32_t)1)\n"
           "                R4D_INC(run1);\n"
           "            R4D_INC(run1_7);\n"
           "        }\n"
           "        else if (run < (uint32_t)32)\n"
           "            R4D_INC(run8_31);\n"
           "        else\n"
           "            R4D_INC(run32p);\n"
           "        if (take != (size_t)run)\n"
           "            R4D_INC(clamp_lit);\n"
           "#endif\n"
           "        wblk += take;\n"
           "        /* (3) dist-resolve C14 before C13.", "g-run")
gen = once(gen, "        if (sel <= (uint32_t)3) {\n            d = recent[sel];\n",
           "        if (sel <= (uint32_t)3) {\n"
           "            d = recent[sel];\n"
           "            R4D_INC(rep);\n", "g-rep")
gen = once(gen, "                dsym = dist_fill;\n",
           "                dsym = dist_fill;\n"
           "                R4D_INC(dist_set);\n", "g-dist-set")
gen = once(gen, "            } else if (dist_p == NULL) {\n"
               "                return LZ_U3_FAIL;\n",
           "            } else if (dist_p == NULL) {\n"
           "                R4D_INC(dist_null);\n"
           "                return LZ_U3_FAIL;\n", "g-dist-null")
gen = once(gen, "                dsym = dist_p[dist_used];\n",
           "                dsym = dist_p[dist_used];\n"
           "                R4D_INC(dist_cpy);\n", "g-dist-cpy")
gen = once(gen, "                    lanes->l[lk].bitpos = spos + (size_t)sb;\n",
           "                    lanes->l[lk].bitpos = spos + (size_t)sb;\n"
           "                    R4D_INC(sfx_u64);\n", "g-sfx-u64")
gen = once(gen,
           "                } else if (lz_u3_suffix_bits(&lanes->l[lk], sb,\n"
           "                                             &suffix) != LZ_U3_OK) {\n"
           "                    return LZ_U3_FAIL;\n"
           "                }\n",
           "                } else if (lz_u3_suffix_bits(&lanes->l[lk], sb,\n"
           "                                             &suffix) != LZ_U3_OK) {\n"
           "                    return LZ_U3_FAIL;\n"
           "                } else {\n"
           "                    R4D_INC(sfx_call);\n"
           "                }\n", "g-sfx-call")
gen = once(gen, "            d = lz_u3_dist(sb, slow3, suffix);\n",
           "            d = lz_u3_dist(sb, slow3, suffix);\n"
           "            R4D_INC(newd);\n"
           "            if (sb != (uint32_t)0)\n"
           "                R4D_INC(suf_fetch);\n"
           "            else\n"
           "                R4D_INC(sb0);\n"
           "#ifdef LZMESH_R4MEMO_CENSUS\n"
           "            r4_sb = sb;\n"
           "            lzmesh_r10d.sbc[sb & (uint32_t)31]++;\n"
           "#endif\n", "g-newd")
gen = once(gen,
           "            lok = lz_u3_match_len(sel, len_f, &ss[1], &len_used, &mlen);\n",
           "            lok = lz_u3_match_len(sel, len_f, &ss[1], &len_used, &mlen);\n"
           "            R4D_INC(match_esc);\n", "g-match-esc")
gen = once(gen,
           "        if (wblk >= room) {\n"
           "            *out_n = room;\n"
           "            *cap_hit = 1;\n"
           "            return LZ_U3_OK; /* u6k EXP: cap-stop S4.5 prefix */\n"
           "        }\n"
           "        if (take > room - wblk) {\n"
           "            take = room - wblk;\n"
           "            lz_u3_match_copy(dst, w_tot + wblk, d, take);\n"
           "            *out_n = room;\n"
           "            *cap_hit = 1;\n",
           "        if (wblk >= room) {\n"
           "            *out_n = room;\n"
           "            *cap_hit = 1;\n"
           "            R4D_INC(cap_legs);\n"
           "            return LZ_U3_OK; /* u6k EXP: cap-stop S4.5 prefix */\n"
           "        }\n"
           "        if (take > room - wblk) {\n"
           "            take = room - wblk;\n"
           "            lz_u3_match_copy(dst, w_tot + wblk, d, take);\n"
           "            *out_n = room;\n"
           "            *cap_hit = 1;\n"
           "            R4D_INC(cap_legs);\n", "g-cap-match")
gen = once(gen, "        /* R3-MIXDEC: d>=take short-circuits the call (same memcpy as",
           "#ifdef LZMESH_R4MEMO_CENSUS\n"
           "        {\n"
           "            unsigned r4li = take < (size_t)8 ? 0u :\n"
           "                (take < (size_t)16 ? 1u : 2u);\n"
           "            unsigned r4di = d == (uint32_t)1 ? 0u :\n"
           "                (d < (uint32_t)8 ? 1u : 2u);\n"
           "            unsigned r4mi = r4li * 3u + r4di;\n"
           "            lzmesh_r4d.mcell_c[r4mi]++;\n"
           "            lzmesh_r4d.mcell_b[r4mi] += (unsigned long long)take;\n"
           "        }\n"
           "        if (take != (size_t)mlen)\n"
           "            R4D_INC(clamp_match);\n"
           "        if (take == (size_t)0) {\n"
           "            R4D_INC(take0);\n"
           "            R4D_INC(litonly);\n"
           "        }\n"
           "#endif\n"
           "        /* R3-MIXDEC: d>=take short-circuits the call (same memcpy as",
           "g-mcell")
gen = once(gen,
           "        if (take != (size_t)0 && (size_t)d >= take) {\n"
           "            memcpy(dst + w_tot + wblk, dst + w_tot + wblk - (size_t)d,\n"
           "                   take);\n"
           "        } else {\n"
           "            lz_u3_match_copy(dst, w_tot + wblk, d, take);\n"
           "        }\n",
           "        if (take != (size_t)0 && (size_t)d >= take) {\n"
           "            memcpy(dst + w_tot + wblk, dst + w_tot + wblk - (size_t)d,\n"
           "                   take);\n"
           "            R4D_INC(dge_hit);\n"
           "        } else {\n"
           "            lz_u3_match_copy(dst, w_tot + wblk, d, take);\n"
           "            R4D_INC(dge_call);\n"
           "        }\n"
           "#ifdef LZMESH_R4MEMO_CENSUS\n"
           "        if (lzmesh_r4d_tf != NULL)\n"
           '            fprintf(lzmesh_r4d_tf, "T %llu %llu %llu %llu %u %u %u\\n",\n'
           "                (unsigned long long)(w_tot + r4_w0),\n"
           "                (unsigned long long)r4_ltake,\n"
           "                (unsigned long long)(w_tot + wblk),\n"
           "                (unsigned long long)take, d, sel, r4_sb);\n"
           "#endif\n", "g-dge")
gen = once(gen,
           "        if (sel <= (uint32_t)3) {\n"
           "            lz_u3_recents_rep(recent, sel);\n"
           "        } else {\n"
           "            lz_u3_recents_push(recent, d);\n"
           "        }\n",
           "        if (sel <= (uint32_t)3) {\n"
           "            lz_u3_recents_rep(recent, sel);\n"
           "        } else {\n"
           "            lz_u3_recents_push(recent, d);\n"
           "        }\n"
           "        R4D_INC(tokens);\n"
           "        R10D_INC(gen_tok);\n", "g-tokens")

# ---- fast loop (R4-equivalent, 12sp base) -------------------------------
fast = once(fast, FAST_START + "\n",
            FAST_START + "\n"
            "#ifdef LZMESH_R4MEMO_CENSUS\n"
            "        R10D_INC(fast_blk);\n"
            "#endif\n", "f-blk")
gen = once(gen, GEN_START + "\n",
           "    } else {\n"
           "#ifdef LZMESH_R4MEMO_CENSUS\n"
           "        R10D_INC(gen_blk);\n"
           "        if (tok_mode == (uint32_t)1) R10D_INC(g_tokmode);\n"
           "        if (tok_p == NULL) R10D_INC(g_tokp);\n"
           "        if (lit_mode == (uint32_t)1) R10D_INC(g_litmode);\n"
           "        if (lit_p == NULL) R10D_INC(g_litp);\n"
           "        if (dist_mode == (uint32_t)1) R10D_INC(g_distmode);\n"
           "        if (dist_p == NULL) R10D_INC(g_distp);\n"
           "        if (lanes == NULL) R10D_INC(g_lanes);\n"
           "        if (!(room > (size_t)ds)) R10D_INC(g_room);\n"
           "#endif\n"
           "    for (ti = 0; ti < ss[0].n; ti++) {\n", "g-blk")
fast = once(fast, "            size_t take;\n            int lok;\n",
            "            size_t take;\n            int lok;\n"
            "#ifdef LZMESH_R4MEMO_CENSUS\n"
            "            size_t r4_w0 = (size_t)0;\n"
            "            size_t r4_ltake = (size_t)0;\n"
            "            uint32_t r4_sb = (uint32_t)0;\n"
            "#endif\n", "f-decl")
fast = once(fast,
            "            if (wblk == (size_t)ds) {\n"
            "                return LZ_U3_FAIL;\n"
            "            }\n"
            "            t = tok_p[ti];\n",
            "            if (wblk == (size_t)ds) {\n"
            "                return LZ_U3_FAIL;\n"
            "            }\n"
            "#ifdef LZMESH_R4MEMO_CENSUS\n"
            "            r4_w0 = wblk;\n"
            "#endif\n"
            "            t = tok_p[ti];\n"
            "            R4D_INC(tok_cpy);\n", "f-w0-tok")
fast = once(fast,
            "                lok = lz_u3_lit_run(lit_f, &ss[1], &len_used, &run);\n",
            "                lok = lz_u3_lit_run(lit_f, &ss[1], &len_used, &run);\n"
            "                R4D_INC(lit_esc);\n", "f-lit-esc")
fast = once(fast, "            lit_used += (uint32_t)take;\n            wblk += take;\n"
                 "            /* (3) dist-resolve (ptr-direct;",
            "            lit_used += (uint32_t)take;\n"
            "#ifdef LZMESH_R4MEMO_CENSUS\n"
            "            r4_ltake = take;\n"
            "            if (run == (uint32_t)0)\n"
            "                R4D_INC(run0);\n"
            "            else if (run < (uint32_t)8) {\n"
            "                if (run == (uint32_t)1)\n"
            "                    R4D_INC(run1);\n"
            "                R4D_INC(run1_7);\n"
            "            }\n"
            "            else if (run < (uint32_t)32)\n"
            "                R4D_INC(run8_31);\n"
            "            else\n"
            "                R4D_INC(run32p);\n"
            "            if (take != (size_t)run)\n"
            "                R4D_INC(clamp_lit);\n"
            "            R4D_INC(lit_cpy_c);\n"
            "            R4D_ADD(lit_cpy_b, take);\n"
            "            if (take <= (size_t)3) {\n"
            "                R10D_INC(lit_inl_c);\n"
            "                R10D_ADD(lit_inl_b, take);\n"
            "            } else {\n"
            "                R10D_INC(lit_mem_c);\n"
            "                R10D_ADD(lit_mem_b, take);\n"
            "            }\n"
            "#endif\n"
            "            wblk += take;\n"
            "            /* (3) dist-resolve (ptr-direct;", "f-run")
fast = once(fast, "            if (sel <= (uint32_t)3) {\n"
                 "                d = recent[sel];\n",
            "            if (sel <= (uint32_t)3) {\n"
            "                d = recent[sel];\n"
            "                R4D_INC(rep);\n", "f-rep")
fast = once(fast, "                dsym = dist_p[dist_used];\n",
            "                dsym = dist_p[dist_used];\n"
            "                R4D_INC(dist_cpy);\n", "f-dist-cpy")
fast = once(fast,
            "                        lanes->l[lk].bitpos = spos + (size_t)sb;\n",
            "                        lanes->l[lk].bitpos = spos + (size_t)sb;\n"
            "                        R4D_INC(sfx_u64);\n", "f-sfx-u64")
fast = once(fast,
            "                    } else if (lz_u3_suffix_bits(&lanes->l[lk], sb,\n"
            "                                                 &suffix) != LZ_U3_OK) {\n"
            "                        return LZ_U3_FAIL;\n"
            "                    }\n",
            "                    } else if (lz_u3_suffix_bits(&lanes->l[lk], sb,\n"
            "                                                 &suffix) != LZ_U3_OK) {\n"
            "                        return LZ_U3_FAIL;\n"
            "                    } else {\n"
            "                        R4D_INC(sfx_call);\n"
            "                    }\n", "f-sfx-call")
fast = once(fast, "                d = lz_u3_dist(sb, slow3, suffix);\n",
            "                d = lz_u3_dist(sb, slow3, suffix);\n"
            "                R4D_INC(newd);\n"
            "                if (sb != (uint32_t)0)\n"
            "                    R4D_INC(suf_fetch);\n"
            "                else\n"
            "                    R4D_INC(sb0);\n"
            "#ifdef LZMESH_R4MEMO_CENSUS\n"
            "                r4_sb = sb;\n"
            "                lzmesh_r10d.sbc[sb & (uint32_t)31]++;\n"
            "#endif\n", "f-newd")
fast = once(fast,
            "                lok = lz_u3_match_len(sel, len_f, &ss[1], &len_used, &mlen);\n",
            "                lok = lz_u3_match_len(sel, len_f, &ss[1], &len_used, &mlen);\n"
            "                R4D_INC(match_esc);\n", "f-match-esc")
# mcell/clamp/take0 counted at dge site (after match clamp), like R4.
fast = once(fast,
            "            if (take != (size_t)0 && (size_t)d >= take) {\n"
            "                memcpy(dst + w_tot + wblk, dst + w_tot + wblk - (size_t)d,\n"
            "                       take);\n"
            "            } else {\n"
            "                lz_u3_match_copy(dst, w_tot + wblk, d, take);\n"
            "            }\n",
            "#ifdef LZMESH_R4MEMO_CENSUS\n"
            "            {\n"
            "                unsigned r4li = take < (size_t)8 ? 0u :\n"
            "                    (take < (size_t)16 ? 1u : 2u);\n"
            "                unsigned r4di = d == (uint32_t)1 ? 0u :\n"
            "                    (d < (uint32_t)8 ? 1u : 2u);\n"
            "                unsigned r4mi = r4li * 3u + r4di;\n"
            "                lzmesh_r4d.mcell_c[r4mi]++;\n"
            "                lzmesh_r4d.mcell_b[r4mi] += (unsigned long long)take;\n"
            "            }\n"
            "            if (take != (size_t)mlen)\n"
            "                R4D_INC(clamp_match);\n"
            "            if (take == (size_t)0) {\n"
            "                R4D_INC(take0);\n"
            "                R4D_INC(litonly);\n"
            "            }\n"
            "#endif\n"
            "            if (take != (size_t)0 && (size_t)d >= take) {\n"
            "                memcpy(dst + w_tot + wblk, dst + w_tot + wblk - (size_t)d,\n"
            "                       take);\n"
            "                R4D_INC(dge_hit);\n"
            "            } else {\n"
            "                lz_u3_match_copy(dst, w_tot + wblk, d, take);\n"
            "                R4D_INC(dge_call);\n"
            "            }\n"
            "#ifdef LZMESH_R4MEMO_CENSUS\n"
            "            if (lzmesh_r4d_tf != NULL)\n"
            '                fprintf(lzmesh_r4d_tf, "T %llu %llu %llu %llu %u %u %u\\n",\n'
            "                    (unsigned long long)(w_tot + r4_w0),\n"
            "                    (unsigned long long)r4_ltake,\n"
            "                    (unsigned long long)(w_tot + wblk),\n"
            "                    (unsigned long long)take, d, sel, r4_sb);\n"
            "#endif\n", "f-dge")
fast = once(fast,
            "            if (sel <= (uint32_t)3) {\n"
            "                lz_u3_recents_rep(recent, sel);\n"
            "            } else {\n"
            "                lz_u3_recents_push(recent, d);\n"
            "            }\n",
            "            if (sel <= (uint32_t)3) {\n"
            "                lz_u3_recents_rep(recent, sel);\n"
            "            } else {\n"
            "                lz_u3_recents_push(recent, d);\n"
            "            }\n"
            "            R4D_INC(tokens);\n"
            "            R10D_INC(fast_tok);\n", "f-tokens")

# ---- tail: block-walk hooks ----------------------------------------------
tail = once(tail,
            "        if (tag == (uint8_t)LZ_U1_TAG_END) {\n"
            "            return written; /* S4.8: return on END, ignore trailing */\n",
            "        if (tag == (uint8_t)LZ_U1_TAG_END) {\n"
            "            R4D_INC(end_seen);\n"
            "            return written; /* S4.8: return on END, ignore trailing */\n",
            "t-end")
tail = once(tail,
            "            lz_u1_move(dst + written, src + pos + (size_t)LZ_U1_RAW_HDR,\n"
            "                       take);\n"
            "            written += take;\n",
            "            lz_u1_move(dst + written, src + pos + (size_t)LZ_U1_RAW_HDR,\n"
            "                       take);\n"
            "            R4D_INC(raw_blocks);\n"
            "            R4D_ADD(raw_bytes, take);\n"
            "            written += take;\n", "t-raw")
tail = once(tail,
            "            if (got == (size_t)-1) {\n"
            "                return (size_t)0;\n"
            "            }\n"
            "            written += got;\n",
            "            if (got == (size_t)-1) {\n"
            "                return (size_t)0;\n"
            "            }\n"
            "            R4D_INC(comp_blocks);\n"
            "            R4D_ADD(comp_bytes, got);\n"
            "            written += got;\n", "t-comp")

open(DST, "w").write(head + fast + gen + tail)
print("fwport ok: %d -> %d bytes" % (len(src), len(head + fast + gen + tail)))

