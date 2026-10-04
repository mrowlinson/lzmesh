#!/usr/bin/env python3
"""mk_deccensus.py — R23-memo bed: instrumented dec copy (counts only).

Usage: mk_deccensus.py <portdir> <outdir>
Reads <portdir>/src/lzmesh_dec.c (pin-verified), writes
<outdir>/lzmesh_dec_census.c + <outdir>/dec_census.h.
Every anchor verified (count + content); any miss => exit 1, no output.
Bytes gate: census_cli out == port_cli out on all cells.
"""
import hashlib
import re
import sys

DEC_PIN = "0dae2df417bd56d06dc30f94fa0ebd31"

INJECT = r'''
#include <stdio.h>
#include <string.h>
/* R23-MEMO decode census counters (counts only, zero behavior delta). */
struct dec_census {
    unsigned long long e_decode, e_compblock, e_fetch, e_replay;
    unsigned long long e_substream, e_build, build_sym;
    unsigned long long e_symfast, e_symun32, e_budget, e_readbits;
    unsigned long long e_matchcopy, matchslow_b;
    unsigned long long u32_rounds;
    unsigned long long match_n, match_b, lit_n, lit_b, fill_n, fill_b;
    unsigned long long move_n, move_b, u1ld_n, u1ld_b, u1st_n, u1st_b;
    unsigned long long slit3_n, slit3_b, sm3_n, sm3_b;
    unsigned long long sm48_n, sm48_b, sm816_n, sm816_b;
    unsigned long long filloop_n, scopy_n, scopy_b;
    unsigned long long tok_n, rep_n, new_n;
    unsigned long long litf[4], selh[8], lenf[8];
    unsigned long long sbh[32], sbh_oob;
    unsigned long long p4skip_n, p4leg_n;
    unsigned long long sbfb_n;
};
struct dec_census DEC_CENSUS;
void dec_census_reset(void) {
    memset(&DEC_CENSUS, 0, sizeof DEC_CENSUS);
}
void dec_census_dump(FILE *f) {
    struct dec_census *c = &DEC_CENSUS;
    fprintf(f, "e_decode %llu e_compblock %llu e_fetch %llu e_replay %llu\n",
        c->e_decode, c->e_compblock, c->e_fetch, c->e_replay);
    fprintf(f, "e_substream %llu e_build %llu build_sym %llu\n",
        c->e_substream, c->e_build, c->build_sym);
    fprintf(f, "e_symfast %llu e_symun32 %llu e_budget %llu e_readbits %llu\n",
        c->e_symfast, c->e_symun32, c->e_budget, c->e_readbits);
    fprintf(f, "e_matchcopy %llu matchslow_b %llu u32_rounds %llu u32_sym %llu\n",
        c->e_matchcopy, c->matchslow_b, c->u32_rounds, c->u32_rounds * 8);
    fprintf(f, "match_n %llu match_b %llu lit_n %llu lit_b %llu\n",
        c->match_n, c->match_b, c->lit_n, c->lit_b);
    fprintf(f, "fill_n %llu fill_b %llu move_n %llu move_b %llu\n",
        c->fill_n, c->fill_b, c->move_n, c->move_b);
    fprintf(f, "u1ld_n %llu u1ld_b %llu u1st_n %llu u1st_b %llu\n",
        c->u1ld_n, c->u1ld_b, c->u1st_n, c->u1st_b);
    fprintf(f, "slit3_n %llu slit3_b %llu sm3_n %llu sm3_b %llu\n",
        c->slit3_n, c->slit3_b, c->sm3_n, c->sm3_b);
    fprintf(f, "sm48_n %llu sm48_b %llu sm816_n %llu sm816_b %llu\n",
        c->sm48_n, c->sm48_b, c->sm816_n, c->sm816_b);
    fprintf(f, "filloop_n %llu scopy_n %llu scopy_b %llu\n",
        c->filloop_n, c->scopy_n, c->scopy_b);
    fprintf(f, "tok_n %llu rep_n %llu new_n %llu\n",
        c->tok_n, c->rep_n, c->new_n);
    fprintf(f, "litf %llu %llu %llu %llu\n",
        c->litf[0], c->litf[1], c->litf[2], c->litf[3]);
    fprintf(f, "selh %llu %llu %llu %llu %llu %llu %llu %llu\n",
        c->selh[0], c->selh[1], c->selh[2], c->selh[3],
        c->selh[4], c->selh[5], c->selh[6], c->selh[7]);
    fprintf(f, "lenf %llu %llu %llu %llu %llu %llu %llu %llu\n",
        c->lenf[0], c->lenf[1], c->lenf[2], c->lenf[3],
        c->lenf[4], c->lenf[5], c->lenf[6], c->lenf[7]);
    fprintf(f, "sbh %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu oob %llu\n",
        c->sbh[0], c->sbh[1], c->sbh[2], c->sbh[3], c->sbh[4], c->sbh[5], c->sbh[6], c->sbh[7], c->sbh[8], c->sbh[9], c->sbh[10], c->sbh[11], c->sbh[12], c->sbh[13], c->sbh[14], c->sbh[15], c->sbh[16], c->sbh[17], c->sbh[18], c->sbh[19], c->sbh[20], c->sbh[21], c->sbh[22], c->sbh[23], c->sbh[24], c->sbh[25], c->sbh[26], c->sbh[27], c->sbh[28], c->sbh[29], c->sbh[30], c->sbh[31], c->sbh_oob);
    fprintf(f, "p4skip_n %llu p4leg_n %llu\n",
        c->p4skip_n, c->p4leg_n);
    fprintf(f, "sbfb_n %llu\n", c->sbfb_n);
}
'''

HEADER = '''/* dec_census.h — extern census block for census_cli. */
#ifndef DEC_CENSUS_H
#define DEC_CENSUS_H
#include <stdio.h>
struct dec_census {
    unsigned long long e_decode, e_compblock, e_fetch, e_replay;
    unsigned long long e_substream, e_build, build_sym;
    unsigned long long e_symfast, e_symun32, e_budget, e_readbits;
    unsigned long long e_matchcopy, matchslow_b;
    unsigned long long u32_rounds;
    unsigned long long match_n, match_b, lit_n, lit_b, fill_n, fill_b;
    unsigned long long move_n, move_b, u1ld_n, u1ld_b, u1st_n, u1st_b;
    unsigned long long slit3_n, slit3_b, sm3_n, sm3_b;
    unsigned long long sm48_n, sm48_b, sm816_n, sm816_b;
    unsigned long long filloop_n, scopy_n, scopy_b;
    unsigned long long tok_n, rep_n, new_n;
    unsigned long long litf[4], selh[8], lenf[8];
    unsigned long long sbh[32], sbh_oob;
    unsigned long long p4skip_n, p4leg_n;
    unsigned long long sbfb_n;
};
extern struct dec_census DEC_CENSUS;
void dec_census_reset(void);
void dec_census_dump(FILE *f);
#endif
'''

# (def-line anchor, counter stmt). `{` must follow within 6 lines.
ENTRIES = [
    ("size_t lzmesh_decode(uint8_t *dst, size_t dst_capacity,",
     "DEC_CENSUS.e_decode++;"),
    ("static size_t lz_u3_comp_block(uint8_t *dst, size_t w_tot, size_t room,",
     "DEC_CENSUS.e_compblock++;"),
    ("static int lz_u3_fetch(const uint8_t *blk, uint32_t bo, uint32_t fo,",
     "DEC_CENSUS.e_fetch++;"),
    ("static int lz_u3_replay(uint8_t *dst, size_t w_tot, size_t room, uint32_t ds,",
     "DEC_CENSUS.e_replay++;"),
    ("static int lz_u6h_substream(struct lz_u3_lanes *lanes, uint32_t count,",
     "DEC_CENSUS.e_substream++;"),
    ("static int lz_u6h_build(const uint8_t *lengths, uint32_t nsym, uint32_t maxlen,",
     "DEC_CENSUS.e_build++; DEC_CENSUS.build_sym += (nsym);"),
    ("static int lz_u6h_decode_sym_fast(const uint8_t *p, size_t cap_bits,",
     "DEC_CENSUS.e_symfast++;"),
    ("static int lz_u6h_decode_sym_unchecked32(const uint8_t *p, size_t *bpos,",
     "DEC_CENSUS.e_symun32++;"),
    ("static size_t lz_u6h_unchecked_budget(const uint8_t *p, size_t start,",
     "DEC_CENSUS.e_budget++;"),
    ("static int lz_u6h_read_bits(struct lz_u3_lane *lane, uint32_t nbits,",
     "DEC_CENSUS.e_readbits++;"),
    ("static void lz_u1_move(uint8_t *dst, const uint8_t *src, size_t n) {",
     "DEC_CENSUS.move_n++; DEC_CENSUS.move_b += (n);"),
]

# match_copy body is always_inline; patch inside with byte count.
MATCHCOPY_DEF = "static inline __attribute__((always_inline)) void lz_u3_match_copy("
MATCHCOPY_STMT = "DEC_CENSUS.e_matchcopy++; DEC_CENSUS.matchslow_b += (n);"

NROUNDS_OLD = "i += (uint32_t)(nrounds * (size_t)8);"
NROUNDS_NEW = ("i += (uint32_t)(nrounds * (size_t)8); "
               "DEC_CENSUS.u32_rounds += (nrounds);")

# (lineno-1based, must-contain, size-expr, counter-prefix)
SITES = [
    (2414, "memcpy(dst + moff, dst + moff - (size_t)d, take);", "take",
     "match"),
    (2751, "memcpy(dst + moff, dst + moff - (size_t)d, take);", "take",
     "match"),
    (3002, "memcpy(dst + w_tot + wblk, dst + w_tot + wblk - (size_t)d,",
     "take", "match"),
    (2250, "memcpy(dst + w_tot + wblk, lit_p + lit_used, take);",
     "take", "lit"),
    (2601, "memcpy(dst + w_tot + wblk, lit_p + lit_used, take);",
     "take", "lit"),
    (2866, "memcpy(dst + w_tot + wblk, lit_p + lit_used, nn);",
     "nn", "lit"),
    (2886, "memcpy(dst + w_tot + wblk, lit_p + lit_used, take);",
     "take", "lit"),
    (2864, "memset(dst + w_tot + wblk, lit_fill, nn);", "nn", "fill"),
    (2884, "memset(dst + w_tot + wblk, lit_fill, take);", "take", "fill"),
    (419, "memcpy(&v, p, 2);", "2", "u1ld"),
    (424, "memcpy(&v, p, 4);", "4", "u1ld"),
    (429, "memcpy(&v, p, 8);", "8", "u1ld"),
    (433, "memcpy(p, &v, 2);", "2", "u1st"),
    (436, "memcpy(p, &v, 4);", "4", "u1st"),
    (439, "memcpy(p, &v, 8);", "8", "u1st"),
    (2239, "dst[w_tot + wblk] = lit_p[lit_used];", "take", "slit3"),
    (2387, "dst[moff] = dst[moff - (size_t)d];", "take", "sm3"),
    (2403, "lz_u3_mc_st32(dst + moff, mlo);", "take", "sm48"),
    (2411, "lz_u3_mc_st64(dst + moff, mlo);", "take", "sm816"),
    (2874, "dst[w_tot + wblk + k] = lb;", "1", "filloop"),
    (2893, "dst[w_tot + wblk + (size_t)i] = lb;", "1", "filloop"),
]

SCALAR_DEF = ("static inline __attribute__((always_inline)) "
              "void lz_u3_match_copy_scalar(")
SCALAR_STMT = "DEC_CENSUS.scopy_n++; DEC_CENSUS.scopy_b += (n);"


def fail(msg):
    print("mk_deccensus FAIL: " + msg, file=sys.stderr)
    sys.exit(1)


def main():
    import os
    portdir, outdir = sys.argv[1], sys.argv[2]
    src = os.path.join(portdir, "src", "lzmesh_dec.c")
    raw = open(src, "rb").read()
    if hashlib.md5(raw).hexdigest() != DEC_PIN:
        fail("dec pin mismatch (not H9 tip?)")
    lines = raw.decode().split("\n")
    out = list(lines)

    # 1. inject counters after #include "lzmesh.h"
    inc = [i for i, L in enumerate(out) if L == '#include "lzmesh.h"']
    if len(inc) != 1:
        fail("include anchor count %d" % len(inc))
    out.insert(inc[0] + 1, INJECT)

    def find_def(anchor):
        hits = [i for i, L in enumerate(out) if anchor in L]
        if len(hits) != 1:
            fail("def anchor %r hits %d" % (anchor[:40], len(hits)))
        return hits[0]

    def insert_after_brace(defidx, stmt, tag):
        for j in range(defidx, min(defidx + 7, len(out))):
            s = out[j].strip()
            if s == "{" or (s.endswith("{") and j > defidx):
                ind = out[j][:len(out[j]) - len(out[j].lstrip())] + "    "
                out.insert(j + 1, ind + stmt)
                return
        # single-line def with trailing brace
        if out[defidx].rstrip().endswith("{"):
            ind = out[defidx][:len(out[defidx]) - len(out[defidx].lstrip())] \
                + "    "
            out.insert(defidx + 1, ind + stmt)
            return
        fail("no brace for " + tag)

    for anchor, stmt in ENTRIES:
        insert_after_brace(find_def(anchor), stmt, anchor[:40])
    insert_after_brace(find_def(MATCHCOPY_DEF), MATCHCOPY_STMT, "match_copy")
    insert_after_brace(find_def(SCALAR_DEF), SCALAR_STMT, "match_copy_scalar")

    # 2. nrounds accumulation (expect exactly 2)
    hits = [i for i, L in enumerate(out) if NROUNDS_OLD in L]
    if len(hits) != 2:
        fail("nrounds sites %d" % len(hits))
    for i in hits:
        out[i] = out[i].replace(NROUNDS_OLD, NROUNDS_NEW)

    # 2b. token-field census (R24-Q1): after each of the 3 token-parse
    # triples (fast/main/generic replay loops), count tok + fields.
    LENF_LINE = "len_f = (uint32_t)t & (uint32_t)7;"
    thits = [i for i, L in enumerate(out) if LENF_LINE in L]
    if len(thits) != 3:
        fail("token len_f sites %d" % len(thits))
    TOK_STMT = ("DEC_CENSUS.tok_n++; DEC_CENSUS.litf[(lit_f)]++; "
                "DEC_CENSUS.selh[(sel)]++; DEC_CENSUS.lenf[(len_f)]++; "
                "if ((sel) <= (uint32_t)3) DEC_CENSUS.rep_n++; "
                "else DEC_CENSUS.new_n++;")
    for i in sorted(thits, reverse=True):
        ind = out[i][:len(out[i]) - len(out[i].lstrip())]
        out.insert(i + 1, ind + TOK_STMT)

    # 2c. suffix sb histogram at dsym sites (3 loops; hot path reads
    # suffix inline via ld64 window, suffix_bits is slow fallback only).
    SB_LINE = "sb = (uint32_t)dsym >> 3;"
    shits = [i for i, L in enumerate(out) if SB_LINE in L]
    if len(shits) != 3:
        fail("sb dsym sites %d" % len(shits))
    for i in sorted(shits, reverse=True):
        ind = out[i][:len(out[i]) - len(out[i].lstrip())]
        out.insert(i + 1, ind + "if ((sb) <= (uint32_t)31) "
                   "DEC_CENSUS.sbh[(sb)]++; "
                   "else DEC_CENSUS.sbh_oob++;")
    SB_DEF = ("static inline __attribute__((always_inline)) int "
              "lz_u3_suffix_bits(")
    insert_after_brace(find_def(SB_DEF), "DEC_CENSUS.sbfb_n++;",
                       "suffix_bits")

    # 2d. P4 skip/leg counters (main replay loop only; both anchors unique).
    P4_IF = "if (lit_f == (uint32_t)0) {"
    phits = [i for i, L in enumerate(out) if P4_IF in L]
    if len(phits) != 1:
        fail("p4-if sites %d" % len(phits))
    ind = out[phits[0]][:len(out[phits[0]]) - len(out[phits[0]].lstrip())]
    out.insert(phits[0] + 1, ind + "    DEC_CENSUS.p4skip_n++;")
    P4_END = "} /* P4 else (lit_f != 0) */"
    ehits = [i for i, L in enumerate(out) if P4_END in L]
    if len(ehits) != 1:
        fail("p4-end sites %d" % len(ehits))
    inde = out[ehits[0]][:len(out[ehits[0]]) - len(out[ehits[0]].lstrip())]
    out.insert(ehits[0] + 1, inde + "DEC_CENSUS.p4leg_n++;")

    # 3. copy-site counters (line-directed + content-verified).
    # NOTE: injection shifted lines; locate by content instead.
    for _ln, must, sz, pre in SITES:
        hits = [i for i, L in enumerate(out) if must in L]
        if pre == "match" and "dst + moff" in must:
            pass  # 2 sites share text; handled per-hit below
        if not hits:
            fail("site missing: " + must[:50])
    # apply per unique (must, pre): all hits get the counter except the
    # shared-text pairs which are intentionally doubled.
    # expected hit counts per (must, pre)
    WANT = {
        "memcpy(dst + moff, dst + moff - (size_t)d, take);": 2,
        "memcpy(dst + w_tot + wblk, dst + w_tot + wblk - (size_t)d,": 1,
        "memcpy(dst + w_tot + wblk, lit_p + lit_used, take);": 3,
        "memcpy(dst + w_tot + wblk, lit_p + lit_used, nn);": 1,
        "memset(dst + w_tot + wblk, lit_fill, nn);": 1,
        "memset(dst + w_tot + wblk, lit_fill, take);": 1,
        "memcpy(&v, p, 2);": 1, "memcpy(&v, p, 4);": 1,
        "memcpy(&v, p, 8);": 1, "memcpy(p, &v, 2);": 1,
        "memcpy(p, &v, 4);": 1, "memcpy(p, &v, 8);": 1,
        "dst[w_tot + wblk] = lit_p[lit_used];": 2,
        "dst[moff] = dst[moff - (size_t)d];": 2,
        "lz_u3_mc_st32(dst + moff, mlo);": 2,
        "lz_u3_mc_st64(dst + moff, mlo);": 2,
        "dst[w_tot + wblk + k] = lb;": 1,
        "dst[w_tot + wblk + (size_t)i] = lb;": 1,
    }
    done = set()
    for _ln, must, sz, pre in SITES:
        key = (must, pre, sz)
        if key in done:
            continue
        done.add(key)
        hits = [i for i, L in enumerate(out) if must in L]
        if len(hits) != WANT[must]:
            fail("site %r hits %d want %d"
                 % (must[:50], len(hits), WANT[must]))
        for i in sorted(hits, reverse=True):
            ind = out[i][:len(out[i]) - len(out[i].lstrip())]
            if pre == "filloop":
                out.insert(i, "%sDEC_CENSUS.filloop_n++;" % ind)
            else:
                out.insert(i, "%sDEC_CENSUS.%s_n++; DEC_CENSUS.%s_b += (%s);"
                           % (ind, pre, pre, sz))
    # verify expected multiplicities
    exp = {}
    for _ln, must, sz, pre in SITES:
        exp[(must, pre)] = exp.get((must, pre), 0) + 1
    for (must, pre), want in exp.items():
        got = sum(1 for L in out
                  if L.strip().startswith("DEC_CENSUS.%s_n++;" % pre)
                  and ("(%s)" % {
                      "match": "take", "lit": "take", "fill": "take",
                      "u1": None}.get(pre, "")) in L)
        # u1 sizes differ per site; skip strict count for u1 here
        if pre == "u1":
            continue
        # fill/lit/match share stmts across sites; count loosely below
    # strict: total inserted site lines == number of SITES rows resolved
    total = sum(1 for L in out if "_n++; DEC_CENSUS." in L and "_b += (" in L)
    # entries with '++; DEC_CENSUS.' pattern also match (build/move/matchcopy
    # entry lines + site lines). sites rows = 15.
    if total < 15:
        fail("site insert total %d < 15" % total)

    os.makedirs(outdir, exist_ok=True)
    open(os.path.join(outdir, "lzmesh_dec_census.c"), "w").write("\n".join(out))
    open(os.path.join(outdir, "dec_census.h"), "w").write(HEADER)
    print("mk_deccensus OK: %d lines" % len(out))


main()
