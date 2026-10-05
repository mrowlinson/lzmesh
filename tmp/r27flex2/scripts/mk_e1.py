#!/usr/bin/env python3
# mk_e1.py: apply R27E1_IMMMASK bed (assert stock text at every anchor; bottom-up).
import sys

F = "/Volumes/NVME/lzmesh-cleanroom/waves/wt-r27-r27-flex2/port/src/lzmesh_enc.c"

E1_DEFS = """
#ifdef R27E1_IMMMASK
/* R27E1 ImmMask: mask-as-immediate clones (table-load kill). Masks for
 * need {2,3,4,5,6,7} all ARM64 logical-imm (mask4 folds to mov-w);
 * decision-identical by construction (same masked-xor predicate, literal
 * mask). Generic e1 drops the n<=8u check: all generic call sites pass n
 * in {2,3,4,5,7} (r0 sites incl S2 6u use the r0 clone). */
#define LZMESH_E1_MASK2 0xFFFFull
#define LZMESH_E1_MASK3 0xFFFFFFull
#define LZMESH_E1_MASK4 0xFFFFFFFFull
#define LZMESH_E1_MASK5 0xFFFFFFFFFFull
#define LZMESH_E1_MASK6 0xFFFFFFFFFFFFull
#define LZMESH_E1_MASK7 0xFFFFFFFFFFFFFFull
static inline __attribute__((always_inline)) int
lzmesh_mf_head_eq_e1(const uint8_t *a, uint64_t wa, int wa_ok,
                     const uint8_t *b, int wb_ok, uint64_t mask, unsigned n) {
    if (wa_ok && wb_ok)
        return (((wa ^ lzmesh_wl_ld64(b)) & mask) == 0u);
    return lzmesh_u2_head_eq(a, b, n);
}
static inline __attribute__((always_inline)) int
lzmesh_mf_head_eq_r0_e1(uint64_t wa, const uint8_t *b, uint64_t mask) {
    return (((wa ^ lzmesh_wl_ld64(b)) & mask) == 0u);
}
#endif
"""


def r0_1line(indent, args, mask):
    s = indent + "&& lzmesh_mf_head_eq_r0(" + args + ", %su)) {\n"
    n = ("", "")
    return ([s % n[0] + "", ], None)  # placeholder, unused


def main():
    with open(F) as fh:
        L = fh.readlines()

    def ck(no, text):
        assert L[no - 1] == text, "anchor %d mismatch: %r" % (no, L[no - 1])

    # O: 20110 S2 single-line r0 (MXHEAD=6)
    ck(20110, "        if (!lzmesh_mf_head_eq_r0(w8, src + qq, LZMESH_S2_MXHEAD))\n")
    # N: 20097-20098 S2 two-line r0
    ck(20097, "                && lzmesh_mf_head_eq_r0(w8, src + qq,\n")
    ck(20098, "                                        LZMESH_S2_MXHEAD)) {\n")
    # M: 12303 r0 3u 12sp; L: 12289 r0 5u 8sp; K: 12277 r0 7u 8sp
    ck(12303, "            && lzmesh_mf_head_eq_r0(p11_w8, src + q, 3u)) {\n")
    ck(12289, "        && lzmesh_mf_head_eq_r0(p11_w8, src + q, 5u)) {\n")
    ck(12277, "        && lzmesh_mf_head_eq_r0(p11_w8, src + q, 7u)) {\n")
    # J: 12203 r0 3u 12sp; I: 12189 r0 5u 8sp; H: 12177 r0 7u 8sp
    ck(12203, "            && lzmesh_mf_head_eq_r0(p11_w8, src + q, 3u)) {\n")
    ck(12189, "        && lzmesh_mf_head_eq_r0(p11_w8, src + q, 5u)) {\n")
    ck(12177, "        && lzmesh_mf_head_eq_r0(p11_w8, src + q, 7u)) {\n")
    # G/F/E/D: generic 2-line
    for no, n in ((12117, "3"), (12096, "5"), (12076, "7"), (12033, "7")):
        ck(no, "            && lzmesh_mf_head_eq(src + pos, p11_w8, p11_fused, src + q,\n")
        ck(no + 1, "                                 (size_t)q + 8u <= size, %su)) {\n" % n)
    # C: 11751 r8
    ck(11751, "    if (!lzmesh_mf_head_eq_r0(mf_w8, src + qq, need))\n")
    # B: 11727-11728 rep_best
    ck(11727, "        if (!lzmesh_mf_head_eq(src + pos, mf_w8, mf_fused, src + qq,\n")
    ck(11728, "                               qq + 8u <= size, need))\n")
    # A: 11688 end of r0 def
    ck(11688, "}\n")
    ck(11689, "\n")

    def rep1(no, new):
        L[no - 1:no] = new

    def rep2(no, new):
        L[no - 1:no + 1] = new

    # O
    rep1(20110, ["#ifdef R27E1_IMMMASK\n",
                 "        if (!lzmesh_mf_head_eq_r0_e1(w8, src + qq, LZMESH_E1_MASK6))\n",
                 "#else\n",
                 "        if (!lzmesh_mf_head_eq_r0(w8, src + qq, LZMESH_S2_MXHEAD))\n",
                 "#endif\n"])
    # N
    rep2(20097, ["#ifdef R27E1_IMMMASK\n",
                 "                && lzmesh_mf_head_eq_r0_e1(w8, src + qq, LZMESH_E1_MASK6)) {\n",
                 "#else\n",
                 "                && lzmesh_mf_head_eq_r0(w8, src + qq,\n",
                 "                                        LZMESH_S2_MXHEAD)) {\n",
                 "#endif\n"])
    # single-line r0 sites: (line, indent, need)
    for no, ind, n in ((12303, "            ", "3"), (12289, "        ", "5"),
                       (12277, "        ", "7"), (12203, "            ", "3"),
                       (12189, "        ", "5"), (12177, "        ", "7")):
        stock = ind + "&& lzmesh_mf_head_eq_r0(p11_w8, src + q, " + n + "u)) {\n"
        new = ind + "&& lzmesh_mf_head_eq_r0_e1(p11_w8, src + q, LZMESH_E1_MASK" + n + ")) {\n"
        rep1(no, ["#ifdef R27E1_IMMMASK\n", new, "#else\n", stock, "#endif\n"])
    # generic 2-line sites
    for no, n in ((12117, "3"), (12096, "5"), (12076, "7"), (12033, "7")):
        s1 = "            && lzmesh_mf_head_eq(src + pos, p11_w8, p11_fused, src + q,\n"
        s2 = "                                 (size_t)q + 8u <= size, " + n + "u)) {\n"
        e1 = "            && lzmesh_mf_head_eq_e1(src + pos, p11_w8, p11_fused, src + q,\n"
        e2 = ("                                    (size_t)q + 8u <= size, LZMESH_E1_MASK"
              + n + ", " + n + "u)) {\n")
        rep2(no, ["#ifdef R27E1_IMMMASK\n", e1, e2, "#else\n", s1, s2, "#endif\n"])
    # C: r8 need-param -> 2|4 select (all 7 r8 callers const 2u/4u)
    rep1(11751, ["#ifdef R27E1_IMMMASK\n",
                 "    /* E1: need is 2|4 at all 7 r8 callers (const-folded per instance). */\n",
                 "    if (!(need == 2u\n",
                 "              ? lzmesh_mf_head_eq_r0_e1(mf_w8, src + qq, LZMESH_E1_MASK2)\n",
                 "              : lzmesh_mf_head_eq_r0_e1(mf_w8, src + qq, LZMESH_E1_MASK4)))\n",
                 "#else\n",
                 "    if (!lzmesh_mf_head_eq_r0(mf_w8, src + qq, need))\n",
                 "#endif\n"])
    # B: rep_best j-split
    rep2(11727, ["#ifdef R27E1_IMMMASK\n",
                 "        /* E1: j-split (need = j==0?2:4); both arms const-folded. */\n",
                 "        if (!(j == 0u\n",
                 "                  ? lzmesh_mf_head_eq_e1(src + pos, mf_w8, mf_fused, src + qq,\n",
                 "                                         qq + 8u <= size, LZMESH_E1_MASK2, 2u)\n",
                 "                  : lzmesh_mf_head_eq_e1(src + pos, mf_w8, mf_fused, src + qq,\n",
                 "                                         qq + 8u <= size, LZMESH_E1_MASK4, 4u)))\n",
                 "#else\n",
                 "        if (!lzmesh_mf_head_eq(src + pos, mf_w8, mf_fused, src + qq,\n",
                 "                               qq + 8u <= size, need))\n",
                 "#endif\n"])
    # A: insert defs after 11688 (list already extended above 11688? no: all
    # reps are below 11688, so index 11688 still means after line 11688)
    L[11688:11688] = [E1_DEFS]

    with open(F, "w") as fh:
        fh.writelines(L)
    print("E1-PATCH-APPLIED 15 sites (A defs + B + C + 4 generic + 6 r0 + 2 S2)")


main()
