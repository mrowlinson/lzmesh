#!/usr/bin/env python3
# mkdec4.py -- generate dec_census.c (counter-instrumented COPY of
# port/src/lzmesh_dec.c @base) + build census_cli. Copy-only; port/ untouched.
# Byte-gate: census_cli stdout == port_cli stdout (same DECODE_SIZE cap).
# R4 scope: post-R3 replay-leg census (token mix, lit/match tails, dist legs,
# room/cap legs, outline-call sites) on text/mixed L1/L5/L9 decode.
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(ROOT, "port", "src", "lzmesh_dec.c")
DST = os.path.join(HERE, "dec_census.c")
MAIN = os.path.join(HERE, "census_cli.c")
BIN = os.path.join(HERE, "census_cli")

HDR = '''#include <stdio.h>
/* R4DECRES census counters (copy-only). */
static unsigned long long R4C_TOK = 0;
static unsigned long long R4C_TOK_FILL = 0, R4C_TOK_PTR = 0, R4C_TOK_SLOW = 0;
static unsigned long long R4C_LIT_SHORT = 0, R4C_LIT_ESC = 0;
static unsigned long long R4C_RUN0 = 0, R4C_RUN1 = 0, R4C_RUN2 = 0, R4C_RUN3 = 0;
static unsigned long long R4C_RUN47 = 0, R4C_RUN831 = 0, R4C_RUN32 = 0;
static unsigned long long R4C_LITFILL_B = 0, R4C_LITPTR_B = 0, R4C_LITSLOW_B = 0;
static unsigned long long R4C_LITCLAMP = 0, R4C_MCLAMP = 0, R4C_TAKE0 = 0;
static unsigned long long R4C_ROOMSTOP = 0, R4C_CAPCLAMP = 0;
static unsigned long long R4C_LITBOUND_F = 0, R4C_LITN_F = 0;
static unsigned long long R4C_REP = 0, R4C_NEW = 0;
static unsigned long long R4C_REPSEL[4] = {0,0,0,0};
static unsigned long long R4C_DFILL = 0, R4C_DNULL = 0, R4C_DPTR = 0;
static unsigned long long R4C_SB0 = 0, R4C_SB17 = 0, R4C_SB8 = 0;
static unsigned long long R4C_U64 = 0, R4C_SBFETCH = 0;
static unsigned long long R4C_MLSHORT = 0, R4C_MLESC = 0;
static unsigned long long R4C_C13F = 0, R4C_C16F = 0;
static unsigned long long R4C_DGE = 0, R4C_DGE_B = 0;
static unsigned long long R4C_RREP = 0, R4C_RPUSH = 0;
/* match_copy entry histogram: n-classes x d-classes, calls + bytes */
static unsigned long long R4C_MC = 0;
static unsigned long long R4C_MC_C[3][4] = {{0,0,0,0},{0,0,0,0},{0,0,0,0}};
static unsigned long long R4C_MC_B[3][4] = {{0,0,0,0},{0,0,0,0},{0,0,0,0}};
static void r4c_mcbkt(unsigned long long nn, unsigned long long dd) {
    unsigned ni = (nn < 8) ? 0 : ((nn < 16) ? 1 : 2);
    unsigned di = (dd < 2) ? 0 : ((dd < 8) ? 1 : ((dd < 16) ? 2 : 3));
    R4C_MC_C[ni][di]++;
    R4C_MC_B[ni][di] += nn;
}
void r4c_dump(void) {
    fprintf(stderr,
        "TOK=%llu TOK_FILL=%llu TOK_PTR=%llu TOK_SLOW=%llu\\n"
        "LIT_SHORT=%llu LIT_ESC=%llu RUN0=%llu RUN1=%llu RUN2=%llu RUN3=%llu RUN47=%llu RUN831=%llu RUN32=%llu\\n"
        "LITFILL_B=%llu LITPTR_B=%llu LITSLOW_B=%llu LITCLAMP=%llu\\n"
        "REP=%llu NEW=%llu REPSEL=%llu/%llu/%llu/%llu\\n"
        "DFILL=%llu DNULL=%llu DPTR=%llu SB0=%llu SB17=%llu SB8=%llu U64=%llu SBFETCH=%llu\\n"
        "MLSHORT=%llu MLESC=%llu C13F=%llu C16F=%llu\\n"
        "MCLAMP=%llu TAKE0=%llu ROOMSTOP=%llu CAPCLAMP=%llu LITBOUND_F=%llu LITN_F=%llu\\n"
        "DGE=%llu DGE_B=%llu RREP=%llu RPUSH=%llu MC=%llu\\n"
        "MC_C_n8xd1=%llu MC_C_n8xd27=%llu MC_C_n8xd815=%llu MC_C_n8xd16=%llu\\n"
        "MC_C_n815xd1=%llu MC_C_n815xd27=%llu MC_C_n815xd815=%llu MC_C_n815xd16=%llu\\n"
        "MC_C_n16xd1=%llu MC_C_n16xd27=%llu MC_C_n16xd815=%llu MC_C_n16xd16=%llu\\n"
        "MC_B_n8xd1=%llu MC_B_n8xd27=%llu MC_B_n8xd815=%llu MC_B_n8xd16=%llu\\n"
        "MC_B_n815xd1=%llu MC_B_n815xd27=%llu MC_B_n815xd815=%llu MC_B_n815xd16=%llu\\n"
        "MC_B_n16xd1=%llu MC_B_n16xd27=%llu MC_B_n16xd815=%llu MC_B_n16xd16=%llu\\n",
        R4C_TOK, R4C_TOK_FILL, R4C_TOK_PTR, R4C_TOK_SLOW,
        R4C_LIT_SHORT, R4C_LIT_ESC, R4C_RUN0, R4C_RUN1, R4C_RUN2, R4C_RUN3,
        R4C_RUN47, R4C_RUN831, R4C_RUN32,
        R4C_LITFILL_B, R4C_LITPTR_B, R4C_LITSLOW_B, R4C_LITCLAMP,
        R4C_REP, R4C_NEW, R4C_REPSEL[0], R4C_REPSEL[1], R4C_REPSEL[2], R4C_REPSEL[3],
        R4C_DFILL, R4C_DNULL, R4C_DPTR, R4C_SB0, R4C_SB17, R4C_SB8, R4C_U64, R4C_SBFETCH,
        R4C_MLSHORT, R4C_MLESC, R4C_C13F, R4C_C16F,
        R4C_MCLAMP, R4C_TAKE0, R4C_ROOMSTOP, R4C_CAPCLAMP, R4C_LITBOUND_F, R4C_LITN_F,
        R4C_DGE, R4C_DGE_B, R4C_RREP, R4C_RPUSH, R4C_MC,
        R4C_MC_C[0][0], R4C_MC_C[0][1], R4C_MC_C[0][2], R4C_MC_C[0][3],
        R4C_MC_C[1][0], R4C_MC_C[1][1], R4C_MC_C[1][2], R4C_MC_C[1][3],
        R4C_MC_C[2][0], R4C_MC_C[2][1], R4C_MC_C[2][2], R4C_MC_C[2][3],
        R4C_MC_B[0][0], R4C_MC_B[0][1], R4C_MC_B[0][2], R4C_MC_B[0][3],
        R4C_MC_B[1][0], R4C_MC_B[1][1], R4C_MC_B[1][2], R4C_MC_B[1][3],
        R4C_MC_B[2][0], R4C_MC_B[2][1], R4C_MC_B[2][2], R4C_MC_B[2][3]);
}
'''

MAIN_SRC = '''#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include "lzmesh.h"
void r4c_dump(void);
int main(int argc, char **argv) {
    FILE *f;
    uint8_t *blob = NULL, *dst = NULL;
    size_t cap = 0, n = 0, got = 0, w = 0;
    if (argc != 4) {
        fprintf(stderr, "usage: census_cli <blob> <cap> <out>\\n");
        return 2;
    }
    cap = (size_t)strtoull(argv[2], NULL, 10);
    f = fopen(argv[1], "rb");
    if (f == NULL) { return 2; }
    fseek(f, 0, SEEK_END);
    n = (size_t)ftell(f);
    fseek(f, 0, SEEK_SET);
    blob = (uint8_t *)malloc(n > 0 ? n : 1);
    dst = (uint8_t *)malloc(cap > 0 ? cap : 1);
    if (blob == NULL || dst == NULL) { return 2; }
    got = fread(blob, 1, n, f);
    fclose(f);
    if (got != n) { return 2; }
    w = lzmesh_decode(dst, cap, blob, n, NULL);
    f = fopen(argv[3], "wb");
    if (f == NULL) { return 2; }
    if (w > 0) {
        if (fwrite(dst, 1, w, f) != w) { fclose(f); return 2; }
    }
    fclose(f);
    fprintf(stderr, "WROTE=%lu\\n", (unsigned long)w);
    r4c_dump();
    return 0;
}
'''

# (anchor, replacement, expected_count). Replacement may use {A} for anchor.
PATCHES = [
    ('#include "lzmesh.h"',
     '#include "lzmesh.h"' + chr(10) + HDR, 1),
    # token loop + tok fetch legs
    ('    for (ti = 0; ti < ss[0].n; ti++) {',
     '    for (ti = 0; ti < ss[0].n; ti++) {\\n        R4C_TOK++;', 1),
    ('            t = tok_fill;',
     '            t = tok_fill;\\n            R4C_TOK_FILL++;', 1),
    ('            t = tok_p[ti];',
     '            t = tok_p[ti];\\n            R4C_TOK_PTR++;', 1),
    ('        } else if (lz_u3_ss_byte(&ss[0], ti, &t) != LZ_U3_OK) {',
     '        } else if (lz_u3_ss_byte(&ss[0], ti, &t) != LZ_U3_OK) {\\n            R4C_TOK_SLOW++;', 1),
    # lit short/escape + run histogram (declared run, post-decode)
    ('        if (lit_f != (uint32_t)3) {',
     '        R4C_LIT_SHORT += (lit_f != (uint32_t)3) ? 1 : 0;\\n        if (lit_f != (uint32_t)3) {', 1),
    ('            lok = lz_u3_lit_run(lit_f, &ss[1], &len_used, &run);',
     '            lok = lz_u3_lit_run(lit_f, &ss[1], &len_used, &run);\\n            R4C_LIT_ESC++;', 1),
    ('        take = (size_t)run;',
     '        take = (size_t)run;\\n        if (run == (uint32_t)0) { R4C_RUN0++; }\\n        else if (run == (uint32_t)1) { R4C_RUN1++; }\\n        else if (run == (uint32_t)2) { R4C_RUN2++; }\\n        else if (run == (uint32_t)3) { R4C_RUN3++; }\\n        else if (run <= (uint32_t)7) { R4C_RUN47++; }\\n        else if (run <= (uint32_t)31) { R4C_RUN831++; }\\n        else { R4C_RUN32++; }', 1),
    # lit clamp + lit bound fails
    ('        if ((size_t)lit_used + (size_t)run > lit_bound) {\\n            return LZ_U3_FAIL;\\n        }',
     '        if ((size_t)lit_used + (size_t)run > lit_bound) {\\n            R4C_LITBOUND_F++;\\n            return LZ_U3_FAIL;\\n        }', 1),
    ('        if (lit_used > lit_n ||\\n            take > (size_t)lit_n - (size_t)lit_used) {\\n            return LZ_U3_FAIL; /* overruns lit stream: C18-class */\\n        }',
     '        if (lit_used > lit_n ||\\n            take > (size_t)lit_n - (size_t)lit_used) {\\n            R4C_LITN_F++;\\n            return LZ_U3_FAIL; /* overruns lit stream: C18-class */\\n        }', 1),
    # room/cap legs (both lit + match sites share text; count together)
    ('        if (wblk >= room) {',
     '        if (wblk >= room) {\\n            R4C_ROOMSTOP++;', 2),
    ('        if (take > room - wblk) {',
     '        if (take > room - wblk) {\\n            R4C_CAPCLAMP++;', 2),
    # lit copy legs (cap-nn + main-take sites)
    ('                memset(dst + w_tot + wblk, lit_fill, nn);',
     '                memset(dst + w_tot + wblk, lit_fill, nn);\\n                R4C_LITFILL_B += nn;', 1),
    ('                memcpy(dst + w_tot + wblk, lit_p + lit_used, nn);',
     '                memcpy(dst + w_tot + wblk, lit_p + lit_used, nn);\\n                R4C_LITPTR_B += nn;', 1),
    ('            memset(dst + w_tot + wblk, lit_fill, take);',
     '            memset(dst + w_tot + wblk, lit_fill, take);\\n            R4C_LITFILL_B += take;', 1),
    ('            memcpy(dst + w_tot + wblk, lit_p + lit_used, take);',
     '            memcpy(dst + w_tot + wblk, lit_p + lit_used, take);\\n            R4C_LITPTR_B += take;', 1),
    ('                    dst[w_tot + wblk + k] = lb;',
     '                    dst[w_tot + wblk + k] = lb;\\n                    R4C_LITSLOW_B++;', 1),
    ('                dst[w_tot + wblk + (size_t)i] = lb;',
     '                dst[w_tot + wblk + (size_t)i] = lb;\\n                R4C_LITSLOW_B++;', 1),
    # dist legs
    ('            d = recent[sel];',
     '            d = recent[sel];\\n            R4C_REP++;\\n            R4C_REPSEL[sel]++;', 1),
    ('                dsym = dist_fill;',
     '                dsym = dist_fill;\\n                R4C_DFILL++;', 1),
    ('                dsym = dist_p[dist_used];',
     '                dsym = dist_p[dist_used];\\n                R4C_DPTR++;', 1),
    ('            } else if (dist_p == NULL) {',
     '            } else if (dist_p == NULL) {\\n                R4C_DNULL++;', 1),
    ('            d = lz_u3_dist(sb, slow3, suffix);',
     '            d = lz_u3_dist(sb, slow3, suffix);\\n            R4C_NEW++;', 1),
    ('            sb = (uint32_t)dsym >> 3;',
     '            sb = (uint32_t)dsym >> 3;\\n            if (sb == (uint32_t)0) { R4C_SB0++; }\\n            else if (sb < (uint32_t)8) { R4C_SB17++; }\\n            else { R4C_SB8++; }', 1),
    ('            if (sb != (uint32_t)0) {',
     '            R4C_SBNZ_PLACEHOLDER;\\n            if (sb != (uint32_t)0) {', 0),  # replaced below; see note
    ('                    lanes->l[lk].bitpos = spos + (size_t)sb;',
     '                    lanes->l[lk].bitpos = spos + (size_t)sb;\\n                    R4C_U64++;', 1),
    ('                if (sbyte + (size_t)8 <= lane_cby[lk]) {',
     '                R4C_SBFETCH++;\\n                if (sbyte + (size_t)8 <= lane_cby[lk]) {', 1),
    # match len + c16/c13 fails
    ('        if (ml_short != ml_esc) {',
     '        R4C_MLSHORT += (ml_short != ml_esc) ? 1 : 0;\\n        if (ml_short != ml_esc) {', 1),
    ('            lok = lz_u3_match_len(sel, len_f, &ss[1], &len_used, &mlen);',
     '            lok = lz_u3_match_len(sel, len_f, &ss[1], &len_used, &mlen);\\n            R4C_MLESC++;', 1),
    ('        if (lz_u2_c16_ok(lok) != LZ_U2_OK) {\\n            return LZ_U3_FAIL;\\n        }',
     '        if (lz_u2_c16_ok(lok) != LZ_U2_OK) {\\n            R4C_C16F++;\\n            return LZ_U3_FAIL;\\n        }', 2),
    ('        if (lz_u2_c13_ok(d, w_tot + wblk) != LZ_U2_OK) {\\n            return LZ_U3_FAIL;\\n        }',
     '        if (lz_u2_c13_ok(d, w_tot + wblk) != LZ_U2_OK) {\\n            R4C_C13F++;\\n            return LZ_U3_FAIL;\\n        }', 1),
    # match take clamp + take0
    ('        take = (size_t)mlen;\\n        if (take > (size_t)ds - wblk) {\\n            take = (size_t)ds - wblk;\\n        }',
     '        take = (size_t)mlen;\\n        if (take > (size_t)ds - wblk) {\\n            take = (size_t)ds - wblk;\\n            R4C_MCLAMP++;\\n        }\\n        if (take == (size_t)0) { R4C_TAKE0++; }', 1),
    # replay d>=take short-circuit
    ('        if (take != (size_t)0 && (size_t)d >= take) {',
     '        if (take != (size_t)0 && (size_t)d >= take) {\\n            R4C_DGE++;\\n            R4C_DGE_B += take;', 1),
    # recents
    ('            lz_u3_recents_rep(recent, sel);',
     '            lz_u3_recents_rep(recent, sel);\\n            R4C_RREP++;', 1),
    ('            lz_u3_recents_push(recent, d);',
     '            lz_u3_recents_push(recent, d);\\n            R4C_RPUSH++;', 1),
    # match_copy entry histogram
    ('static inline __attribute__((always_inline)) void lz_u3_match_copy(\\n    uint8_t *dst, size_t w, uint32_t d, size_t n) {',
     'static inline __attribute__((always_inline)) void lz_u3_match_copy(\\n    uint8_t *dst, size_t w, uint32_t d, size_t n) {\\n    R4C_MC++;\\n    r4c_mcbkt((unsigned long long)n, (unsigned long long)d);', 1),
]


def main():
    with open(SRC, "r") as fh:
        text = fh.read()
    # NOTE: sb-nz is derived (NEW - SB0); the placeholder patch above is
    # intentionally count-0 and skipped (keeps the sb anchor documented).
    for idx, (anchor, repl, want) in enumerate(PATCHES):
        anchor = anchor.replace(chr(92) + 'n', chr(10))
        if idx != 0:
            repl = repl.replace(chr(92) + 'n', chr(10))
        if want == 0:
            continue
        got = text.count(anchor)
        if got != want:
            print(f"ANCHOR-FAIL want={want} got={got}: {anchor[:80]!r}")
            sys.exit(1)
        text = text.replace(anchor, repl)
    with open(DST, "w") as fh:
        fh.write(text)
    with open(MAIN, "w") as fh:
        fh.write(MAIN_SRC)
    inc = os.path.join(ROOT, "port", "include")
    cmd = ["cc", "-O2", "-std=c11", "-Wall", "-Wextra", "-I", inc, "-o", BIN,
           DST, MAIN]
    print("build:", " ".join(cmd))
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout)
    print(r.stderr)
    if r.returncode != 0:
        sys.exit(r.returncode)
    print(f"CENSUS-READY {BIN}")


if __name__ == "__main__":
    main()
