#!/usr/bin/env python3
# mkvar9.py -- build copy-only variant sources for PMU pricing (r9-mix1).
# Variants: vf6 (fresh6 stack prefilter), vstored (drop S4 calloc),
# vj4 (inline 1B backext precheck). Asserts anchors x1.
import sys

SRC = "port/src/lzmesh_enc.c"
t0 = open(SRC).read()

def patch(t, anchor, replacement):
    n = t.count(anchor)
    if n != 1:
        print("ANCHOR x%d: %r" % (n, anchor[:90]))
        sys.exit(1)
    return t.replace(anchor, replacement)

# --- Vf6: stack prefilter in fresh6 ---
A_F6 = """    if (n > (size_t)LZMESH_U35M6_NMAX)
        return 1;
    hb = 0u;"""
R_F6 = """    if (n > (size_t)LZMESH_U35M6_NMAX)
        return 1;
    /* R9-MIX1 F6-PRE: exact small-table prefilter (stack, no malloc).
     * Same open-hash semantics as the full table below over j in
     * [2,F6PRE_J): a hit here is a true fresh6 (memcmp-verified) so
     * return 1 is sound. Miss => fall through to the full table
     * (verbatim path). Bench j_hit 292/12 << F6PRE_J. */
    {
        enum { F6PRE_K = 4096u, F6PRE_J = 2048u };
        lzmesh_h6_slot pt[F6PRE_K];
        uint32_t pti;
        size_t pj;
        for (pti = 0u; pti < F6PRE_K; pti++)
            pt[pti].pos = LZMESH_H6_EMPTY;
        lzmesh_h6_insert(pt, F6PRE_K - 1u, s, 0u);
        lzmesh_h6_insert(pt, F6PRE_K - 1u, s, 1u);
        for (pj = 2u; pj + 9u <= n && pj < (size_t)F6PRE_J; pj++) {
            if (lzmesh_h6_query(pt, F6PRE_K - 1u, s, pj))
                return 1;
            lzmesh_h6_insert(pt, F6PRE_K - 1u, s, pj);
        }
    }
    hb = 0u;"""
open("/tmp/r9mix1-enc-vf6.c", "w").write(patch(t0, A_F6, R_F6))
print("vf6 ok")

# --- Vstored: drop S4 calloc block ---
A_ST = """    if (level == 1) { /* S4: once-bitmap (calloc fail declines) */
        stored = (unsigned char *)calloc(size > 0u ? size : 1u, 1u);
        if (stored == NULL) {
            lzmesh_k2_free(&k2q); lzmesh_t4_free(&t4q);
            return 0;
        }
    }
"""
R_ST = """    /* R9-MIX1 NO-STORED: S4 bitmap unread+unwritten at L1 since
     * R7-NOBITMAP (all guards deleted, helpers void it); alloc+OOM
     * path removed. stored stays NULL; free(NULL) safe at exits. */
"""
open("/tmp/r9mix1-enc-vstored.c", "w").write(patch(t0, A_ST, R_ST))
print("vstored ok")

# --- Vj4: inline 1B precheck ---
A_J4 = "            uint32_t j4back = lzmesh_u3_backext(src, pos, cdist);"
R_J4 = """            uint32_t j4back;
            /* R9-MIX1 J4-PRE: inline the 1B-miss fast path (gates above
             * prove dist+8<=pos: dist>=1, pos>=8, s!=NULL, so backext's
             * early-outs are dead and n==0 iff first bytes differ). */
            if (src[pos - 1u] != src[pos - (size_t)cdist - 1u])
                j4back = 0u;
            else
                j4back = lzmesh_u3_backext(src, pos, cdist);"""
open("/tmp/r9mix1-enc-vj4.c", "w").write(patch(t0, A_J4, R_J4))
print("vj4 ok")
