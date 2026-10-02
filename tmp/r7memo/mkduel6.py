#!/usr/bin/env python3
# mkduel6.py -- mkduel5.py + R9 CUR/OTHER extend attribution (r6-memo).
# r7: retargeted to port/src/lzmesh_enc.c @aa28097f8 (QBR u37_best,
# T9 r1 peek/n2 legs, r6_* hoisted gates). Generates
# tmp/r7memo/enc_duel6.c. R9: r6_incur wraps R1 both-eval; extend
# dispatch splits CUR vs OTHER.
# Byte-gate: duel-census7 out == port_cli out; R5D rows == duel5 verbatim.
import sys

SRC = "port/src/lzmesh_enc.c"
DST = "tmp/r7memo/enc_duel6.c"

HDR = '''
#include <stdio.h>
/* R5MEMO duel census (copy-only). Q1: CUR rep/hash both-hit at u37_best.
 * Q2: per-duel (pos,clen,outcome,sbmg) + peek-query/extend cost share. */
static unsigned long long R5_CURQ=0, R5_CUR_REP=0, R5_CUR_HASH=0;
static unsigned long long R5_CUR_BOTH=0, R5_CUR_BOTHDIFF=0;
static unsigned long long R5_DUELS=0, R5_P2Q=0, R5_P2W=0;
static unsigned long long R5_PEEKQ1=0, R5_PEEKQ5=0, R5_PEEKQ9=0;
static unsigned long long R5_EXTN=0, R5_EXTB=0;
static unsigned long long R6_CUR_EXTN=0, R6_CUR_EXTB=0;
static unsigned long long R6_OTH_EXTN=0, R6_OTH_EXTB=0;
static int r5_inpeek=0;
static int r6_incur=0;
static size_t R5_EPOS=0;
static unsigned R5_ECLEN=0, R5_ECD=0, R5_ELIT=0;
static int R5_P1LEG=0;
void r5_reset(void) {
    R5_CURQ=0;R5_CUR_REP=0;R5_CUR_HASH=0;R5_CUR_BOTH=0;R5_CUR_BOTHDIFF=0;
    R5_DUELS=0;R5_P2Q=0;R5_P2W=0;
    R5_PEEKQ1=0;R5_PEEKQ5=0;R5_PEEKQ9=0;R5_EXTN=0;R5_EXTB=0;
    R6_CUR_EXTN=0;R6_CUR_EXTB=0;R6_OTH_EXTN=0;R6_OTH_EXTB=0;
    r5_inpeek=0;r6_incur=0;R5_EPOS=0;R5_ECLEN=0;R5_ECD=0;R5_ELIT=0;R5_P1LEG=0;
}
void r5_dump(const char *label) {
    printf("R5D %s curq=%llu rep=%llu hash=%llu both=%llu bothdiff=%llu\\n",label,
        R5_CURQ,R5_CUR_REP,R5_CUR_HASH,R5_CUR_BOTH,R5_CUR_BOTHDIFF);
    printf("R5D %s duels=%llu p2q=%llu p2w=%llu peekq1=%llu peekq5=%llu peekq9=%llu extn=%llu extb=%llu\\n",
        label,R5_DUELS,R5_P2Q,R5_P2W,R5_PEEKQ1,R5_PEEKQ5,R5_PEEKQ9,R5_EXTN,R5_EXTB);
    printf("R6D %s curextn=%llu curextb=%llu othextn=%llu othextb=%llu",label,
        R6_CUR_EXTN,R6_CUR_EXTB,R6_OTH_EXTN,R6_OTH_EXTB);
    putchar(10);
}
'''

EDITS = []
REPS = []
def ins(anchor, add, after=True):
    EDITS.append((anchor, add, after))
def rep(anchor, replacement):
    REPS.append((anchor, replacement))

ins("#define LZMESH_U1_DS_MAX 0x7fffffffu", HDR + "\n", after=False)

# R1 (r7): CUR both-hit on the QBR relax==0 fast path (rep_r0 + hash
# ALWAYS evaluated; pure reads). relax leg untouched above. CURQ counts
# fast-path queries reaching the elig checks (elig-fail = double-miss,
# same as stock legs returning 0; 0 relax calls in practice).
rep("""    if (pos + LZMESH_U37_MINREP > size)
        return 0;
    if (pos + 9u > size)
        return 0;
    if (lzmesh_u37_rep_best_r0(src, size, pos, recent, nrep, blen,
                               bdist)) {
        *is_rep = 1;
        return 1;
    }
    if (level == 1) {
        if (lzmesh_s2_mx_best(src, size, pos, head, prev, hb, blen,
                              bdist, level, last_m, last_end, last_rep,
                              recent[0], 0)) {
            *is_rep = 0;
            return 1;
        }
    } else {
        if (lzmesh_u37_slot_best_r0(src, size, pos, big, small, hb,
                                    blen, bdist, level, i5v,
                                    ycon, ywin)) {
            *is_rep = 0;
            return 1;
        }
    }
    return 0;""",
"""    { R5_CURQ++; }
    if (pos + LZMESH_U37_MINREP > size)
        return 0;
    if (pos + 9u > size)
        return 0;
    {
        uint32_t r5_rl = 0u, r5_rd = 0u, r5_hl = 0u, r5_hd = 0u;
        int r5_rh = 0, r5_hh = 0;
        r6_incur=1;
        r5_rh = lzmesh_u37_rep_best_r0(src, size, pos, recent, nrep, &r5_rl,
                                       &r5_rd);
        if (level == 1) {
            r5_hh = lzmesh_s2_mx_best(src, size, pos, head, prev, hb, &r5_hl,
                                      &r5_hd, level, last_m, last_end,
                                      last_rep, recent[0], 0);
        } else {
            r5_hh = lzmesh_u37_slot_best_r0(src, size, pos, big, small, hb, &r5_hl,
                                            &r5_hd, level, i5v, ycon, ywin);
        }
        r6_incur=0;
        if (r5_rh) R5_CUR_REP++;
        if (r5_hh) R5_CUR_HASH++;
        if (r5_rh && r5_hh) {
            R5_CUR_BOTH++;
            if (r5_rl != r5_hl || r5_rd != r5_hd) R5_CUR_BOTHDIFF++;
            printf("R5BH pos=%lu replen=%u repdist=%u hashlen=%u hashdist=%u level=%d\\n",
                   (unsigned long)pos, r5_rl, r5_rd, r5_hl, r5_hd, level);
        }
        if (r5_rh) {
            *blen = r5_rl; *bdist = r5_rd;
            *is_rep = 1;
            return 1;
        }
        if (r5_hh) {
            *blen = r5_hl; *bdist = r5_hd;
            *is_rep = 0;
            return 1;
        }
        return 0;
    }""")

# R2: region entry (duels + entry snapshot)
ins("""        if (chave && !cis_rep && !lzmesh_m1_long_take(level, clen)
            && lzmesh_u3_lazy_on(level) && !j4_hit) {""",
    "\n            R5_DUELS++; R5_EPOS=pos; R5_ECLEN=clen; R5_ECD=cdist; R5_ELIT=litrun; R5_P1LEG=0;")

# R3: +1 legs set p1leg (L5 rep/hash, L9 rep/hash)
ins("                    && lzmesh_l2_rep_win(clen, cdist, r0len)) {",
    "\n                    R5_P1LEG=1;")
ins("""                    && lzmesh_l2_hash_win(clen, cdist, hlen,
                                          hdist)) {""",
    "\n                    R5_P1LEG=2;")
ins("                                              litrun + 1u) > sc))) {",
    "\n                R5_P1LEG=1;")
ins("""                && lzmesh_t4_hash_win(level, hlen, hdist, clen,
                                      cdist, litrun, sc)) {""",
    "\n                R5_P1LEG=2;")

# R4: +2 Q + wins (tip anchors)
ins("            if (level == 9 && r6_m4 && !chal_win) {",
    "\n                R5_P2Q++;", after=True)
ins("            if (level == 5 && !chal_win) {",
    "\n                R5_P2Q++;", after=True)
ins("""                    lzmesh_i5_direct(big, small, src, size, pos + 1u, hb,
                                     last_end, &i5md, i5m, i5ts);""",
    "\n                    R5_P2W++;")
ins("""                    && lzmesh_j3_p2_win(clen, cdist, n2len)) {
                    lzmesh_k2_drain(head, prev, big, small, vis, src,
                                    size, hb, &k2q);""",
    "\n                    R5_P2W++;")

# R5: region end emits per-duel row (out 0 stay 1 r0 2 h 3 p2)
ins("""        }
        if (!chave) {""",
    """            { int r5o = !chal_win ? 0 : (R5_P1LEG ? R5_P1LEG : 3);
              long long r5sb = -1;
              if (level == 9 && hhave) { long long dl = (long long)hlen - (long long)R5_ECLEN; long long ds = (long long)lzmesh_u3_sb_of(hdist) - (long long)lzmesh_u3_sb_of(R5_ECD); r5sb = (long long)4 * dl - ds - 4; }
              printf("R5DUEL pos=%lu clen=%u cdist=%u lit=%u r0=%d:%u@%u h=%d:%u@%u out=%d sbmg=%lld\\n",
                     (unsigned long)R5_EPOS, R5_ECLEN, R5_ECD, R5_ELIT, r0have, r0len, r0dist, hhave, hlen, hdist, r5o, r5sb); }
""", after=False)

# R6: peek-call counts at +1 call sites (brace-wrap: arms are bare statements)
rep("""            if (level == 1)
                hhave = lzmesh_s2_mx_best(src, size, pos + 1u, head,
                                          prev, hb, &hlen, &hdist, level,
                                          last_m, last_end, last_rep,
                                          recent[0], 0);""",
"""            if (level == 1)
                { R5_PEEKQ1++; hhave = lzmesh_s2_mx_best(src, size, pos + 1u, head,
                                          prev, hb, &hlen, &hdist, level,
                                          last_m, last_end, last_rep,
                                          recent[0], 0); }""")
rep("""            else if (level == 5)
                /* R4-ENC5 C3: 7B-only probe (h2/h3 legs elided; tier 7
                 * implied, gate below passes through). */
                hhave = lzmesh_u37_slot_best_h1only(src, size, pos + 1u,
                                                    big, hb, &hlen,
                                                    &hdist, 1),
                mf_htier = hhave ? 7 : 0;""",
"""            else if (level == 5)
                /* R4-ENC5 C3: 7B-only probe (h2/h3 legs elided; tier 7
                 * implied, gate below passes through). */
                { R5_PEEKQ5++; hhave = lzmesh_u37_slot_best_h1only(src, size, pos + 1u,
                                                    big, hb, &hlen,
                                                    &hdist, 1),
                mf_htier = hhave ? 7 : 0; }""")
rep("""                hhave = lzmesh_u37_slot_best_r1(src, size, pos + 1u, big,
                                                small, hb, &hlen, &hdist,
                                                i5v, i5md.ycon, i5md.ywin);""",
"""                { R5_PEEKQ9++; hhave = lzmesh_u37_slot_best_r1(src, size, pos + 1u, big,
                                                small, hb, &hlen, &hdist,
                                                i5v, i5md.ycon, i5md.ywin); }""")
rep("""            else
                hhave = lzmesh_u37_slot_best(src, size, pos + 1u, big,
                                             small, hb, &hlen, &hdist,
                                             (level == 9 && r6_u8) ? 1 : 0,
                                             level, i5v,
                                             i5md.ycon, i5md.ywin,
                                             &mf_htier);""",
"""            else
                { R5_PEEKQ9++; hhave = lzmesh_u37_slot_best(src, size, pos + 1u, big,
                                             small, hb, &hlen, &hdist,
                                             (level == 9 && r6_u8) ? 1 : 0,
                                             level, i5v,
                                             i5md.ycon, i5md.ywin,
                                             &mf_htier); }""")

# R7: inpeek window around +1 queries (extend attribution)
ins("            /* R6-T9: L9 peek fast legs (r1 contract: u8 + pp+8<=size;",
    "            r5_inpeek=1;\n", after=False)
ins("            /* F3: peek pos captured;",
    "            r5_inpeek=0;\n", after=False)

# R8: extend dispatch counts peek-attributed extends + bytes
rep("""static inline __attribute__((always_inline)) uint32_t
lzmesh_u37_extend(const uint8_t *src, size_t size,
                  size_t pos, size_t q, uint32_t need) {
#if defined(__ARM_NEON)
    if (!lzmesh_p3_scalar_on())
        return lzmesh_u37_extend_neon(src, size, pos, q, need);
#else
    (void)lzmesh_p3_scalar_on;
#endif
    return lzmesh_u37_extend_scalar(src, size, pos, q, need);
}""",
"""static inline __attribute__((always_inline)) uint32_t
lzmesh_u37_extend(const uint8_t *src, size_t size,
                  size_t pos, size_t q, uint32_t need) {
    uint32_t r5r;
#if defined(__ARM_NEON)
    if (!lzmesh_p3_scalar_on())
        r5r = lzmesh_u37_extend_neon(src, size, pos, q, need);
    else
        r5r = lzmesh_u37_extend_scalar(src, size, pos, q, need);
#else
    (void)lzmesh_p3_scalar_on;
    r5r = lzmesh_u37_extend_scalar(src, size, pos, q, need);
#endif
    if (r5_inpeek) { R5_EXTN++; R5_EXTB += r5r; }
    else if (r6_incur) { R6_CUR_EXTN++; R6_CUR_EXTB += r5r; }
    else { R6_OTH_EXTN++; R6_OTH_EXTB += r5r; }
    return r5r;
}""")

def main():
    t = open(SRC).read()
    for anchor, add, after in EDITS:
        n = t.count(anchor)
        if n != 1:
            print("ANCHOR x%d: %r" % (n, anchor[:90]))
            sys.exit(1)
        t = t.replace(anchor, (anchor + add) if after else (add + anchor))
    for anchor, replacement in REPS:
        n = t.count(anchor)
        if n != 1:
            print("REP-ANCHOR x%d: %r" % (n, anchor[:90]))
            sys.exit(1)
        t = t.replace(anchor, replacement)
    open(DST, "w").write(t)
    print("wrote %s (%d edits+%d reps)" % (DST, len(EDITS), len(REPS)))

if __name__ == "__main__":
    main()
