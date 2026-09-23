#!/usr/bin/env python3
"""u6y gate-trace patcher: instrument a COPY of dec_m36.c (trace only).
Writes dec_trace.c. Prints to stderr:
 B1 <verdict> <inputs>; FETCH <NOLANES|LANES q1verdict>; Q1-KEY <nn> <verdict>
 LEN5B <u> <n> <used> <ok|BOUNDS|C19WIRE>; END <tok litu/lits lenu/lens ...>
 REPLAY <ok|FAIL> per block.
Usage: patch_trace.py <workdir>
"""
import sys
W = sys.argv[1]
SRC = open(f"{W}/dec_m36.c").read()

# needs stdio
assert "#include <stdio.h>" not in SRC
SRC = SRC.replace('#include "lzmesh.h"', '#include "lzmesh.h"\n#include <stdio.h>', 1)

# --- B1 call site: capture verdict ---
old = """    if (lz_u6v_b1_gate(ds, blk, bo, fo, modes, cnt,
                       is_first_block) != LZ_U3_OK) {
        return (size_t)-1;
    }"""
new = """    {
        int b1v;
        b1v = lz_u6v_b1_gate(ds, blk, bo, fo, modes, cnt, is_first_block);
        fprintf(stderr, "B1 v=%d ds=%u bo=%u fo=%u modes=%u c0=%u c1=%u c2=%u c3=%u first=%d\\n",
                b1v, ds, bo, fo, modes, (unsigned)cnt[0], (unsigned)cnt[1],
                (unsigned)cnt[2], (unsigned)cnt[3], is_first_block);
        if (b1v != LZ_U3_OK) {
            return (size_t)-1;
        }
    }"""
assert SRC.count(old) == 1
SRC = SRC.replace(old, new, 1)

# --- fetch call site ---
old = """    if (lz_u3_fetch(blk, bo, fo, modes, cnt, ss, &lanes) != LZ_U3_OK) {
        return (size_t)-1;
    }"""
new = """    {
        int fev;
        fev = lz_u3_fetch(blk, bo, fo, modes, cnt, ss, &lanes);
        fprintf(stderr, "FETCH v=%d\\n", fev);
        if (fev != LZ_U3_OK) {
            return (size_t)-1;
        }
    }"""
assert SRC.count(old) == 1
SRC = SRC.replace(old, new, 1)

# --- replay call site ---
old = """    if (lz_u3_replay(dst, w_tot, room, ds, ss, &lanes, recent, is_first_block,
                     &out_n, cap_hit) != LZ_U3_OK) {"""
new = """    {
        int rpv;
        rpv = lz_u3_replay(dst, w_tot, room, ds, ss, &lanes, recent,
                           is_first_block, &out_n, cap_hit);
        fprintf(stderr, "REPLAY v=%d out=%lu\\n", rpv, (unsigned long)out_n);
        if (rpv != LZ_U3_OK) {"""
assert SRC.count(old) == 1
SRC = SRC.replace(old, new, 1)
old = """        lz_u6h_free_ss(ss); /* u6h: Huffman bufs (no-op if none) */
        return (size_t)-1;
    }
    lz_u6h_free_ss(ss);
    return out_n;"""
new = """            lz_u6h_free_ss(ss); /* u6h: Huffman bufs (no-op if none) */
            return (size_t)-1;
        }
    }
    lz_u6h_free_ss(ss);
    return out_n;"""
assert SRC.count(old) == 1
SRC = SRC.replace(old, new, 1)

# --- fetch early-return (Q1 unreached) ---
old = """    if (any_huf == 0 && fo == bo) {
        return LZ_U3_OK; /* empty lanes, p=NULL/len=0 above */
    }"""
new = """    if (any_huf == 0 && fo == bo) {
        fprintf(stderr, "FETCH-PATH NOLANES huf=%d\\n", any_huf);
        return LZ_U3_OK; /* empty lanes, p=NULL/len=0 above */
    }"""
assert SRC.count(old) == 1
SRC = SRC.replace(old, new, 1)

# --- Q1 call verdict ---
old = """    /* u6v Q1: lane-head exactly-N + 51B L0 (P1 A1-A6, shape-gated). */
    if (lz_u6v_q1_gate(lanes, (uint32_t)cnt[3], any_huf) != LZ_U3_OK) {
        return LZ_U3_FAIL;
    }"""
new = """    /* u6v Q1: lane-head exactly-N + 51B L0 (P1 A1-A6, shape-gated). */
    {
        int q1v;
        q1v = lz_u6v_q1_gate(lanes, (uint32_t)cnt[3], any_huf);
        fprintf(stderr, "FETCH-PATH LANES q1=%d huf=%d dc=%u\\n", q1v, any_huf,
                (unsigned)cnt[3]);
        if (q1v != LZ_U3_OK) {
            return LZ_U3_FAIL;
        }
    }"""
assert SRC.count(old) == 1
SRC = SRC.replace(old, new, 1)

# --- HUNK-A keyed verdict (the suspected refuser) ---
old = """            return (nn != 1) ? LZ_U3_FAIL : LZ_U3_OK;"""
new = """            fprintf(stderr, "Q1-KEY nn=%d v=%d\\n", nn,
                    (nn != 1) ? LZ_U3_FAIL : LZ_U3_OK);
            return (nn != 1) ? LZ_U3_FAIL : LZ_U3_OK;"""
assert SRC.count(old) == 1
SRC = SRC.replace(old, new, 1)

# --- Q1 gate entry shape class ---
old = """    if (is51 == 0 && is59 == 0 && is75 == 0) {
        return LZ_U3_OK;
    }"""
new = """    if (is51 == 0 && is59 == 0 && is75 == 0) {
        fprintf(stderr, "Q1-ENTRY noshape\\n");
        return LZ_U3_OK;
    }
    fprintf(stderr, "Q1-ENTRY is51=%d is59=%d is75=%d\\n", is51, is59, is75);"""
assert SRC.count(old) == 1
SRC = SRC.replace(old, new, 1)

# --- decode_len 5B path ---
old = """    *len_used += (uint32_t)4;
    u = (uint32_t)b0 | ((uint32_t)b1 << 8) | ((uint32_t)b2 << 16) |
        ((uint32_t)b3 << 24);"""
new = """    *len_used += (uint32_t)4;
    u = (uint32_t)b0 | ((uint32_t)b1 << 8) | ((uint32_t)b2 << 16) |
        ((uint32_t)b3 << 24);
    fprintf(stderr, "LEN5B u=%u n=%u used=%u\\n", u, ss_len->n, *len_used);"""
assert SRC.count(old) == 1
SRC = SRC.replace(old, new, 1)

old = """    if (lz_u3_ss_byte(ss_len, *len_used, &b0) != LZ_U3_OK ||
        lz_u3_ss_byte(ss_len, *len_used + (uint32_t)1, &b1) != LZ_U3_OK ||
        lz_u3_ss_byte(ss_len, *len_used + (uint32_t)2, &b2) != LZ_U3_OK ||
        lz_u3_ss_byte(ss_len, *len_used + (uint32_t)3, &b3) != LZ_U3_OK) {
        return LZ_U3_FAIL;
    }"""
new = """    if (lz_u3_ss_byte(ss_len, *len_used, &b0) != LZ_U3_OK ||
        lz_u3_ss_byte(ss_len, *len_used + (uint32_t)1, &b1) != LZ_U3_OK ||
        lz_u3_ss_byte(ss_len, *len_used + (uint32_t)2, &b2) != LZ_U3_OK ||
        lz_u3_ss_byte(ss_len, *len_used + (uint32_t)3, &b3) != LZ_U3_OK) {
        fprintf(stderr, "LEN5B-BOUNDS n=%u used=%u\\n", ss_len->n, *len_used);
        return LZ_U3_FAIL;
    }"""
assert SRC.count(old) == 1
SRC = SRC.replace(old, new, 1)

# --- end checks values ---
old = """    if (lz_u2_end_checks(ti, ss[0].n, lit_used, ss[2].n, len_used, ss[1].n,
                         dist_used, ss[3].n, wblk,
                         (size_t)ds) != LZ_U2_OK) {
        return LZ_U3_FAIL;
    }"""
new = """    {
        int ecv;
        ecv = lz_u2_end_checks(ti, ss[0].n, lit_used, ss[2].n, len_used,
                               ss[1].n, dist_used, ss[3].n, wblk,
                               (size_t)ds);
        fprintf(stderr, "END v=%d ti=%u/tok=%u litu=%u/litn=%u lenu=%u/lenn=%u w=%lu/ds=%u\\n",
                ecv, ti, ss[0].n, lit_used, ss[2].n, len_used, ss[1].n,
                (unsigned long)wblk, ds);
        if (ecv != LZ_U2_OK) {
            return LZ_U3_FAIL;
        }
    }"""
assert SRC.count(old) == 1
SRC = SRC.replace(old, new, 1)

open(f"{W}/dec_trace.c", "w").write(SRC)
print("TRACE-PATCH-OK")
