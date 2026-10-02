#!/usr/bin/env python3
# mkstore7.py -- generate store-census7/nobitmap7/nok57 copies of
# port/src/lzmesh_enc.c (r6 @208f2cdcd for QUESTION-r6-mix1-1; r7
# retargeted @aa28097f8, viswin anchor +loss-ctx) (L1 S4/K5/MX).
# modes: count (stock + S7 counters), nobitmap (S4 guards out, L1 legs),
# nok5 (K5 tail out). Copy-only; port/ untouched.
# Byte-gate: count out == port_cli out; variants out == port_cli out
# IFF the mechanism is dead (the byte-proof).
import sys

SRC = "port/src/lzmesh_enc.c"
MODE = sys.argv[1] if len(sys.argv) > 1 else "count"
DST = {"count": "tmp/r7memo/enc_store7.c",
       "nobitmap": "tmp/r7memo/enc_nobitmap7.c",
       "nok5": "tmp/r7memo/enc_nok57.c",
       "noshortloss": "tmp/r7memo/enc_noshortloss7.c"}[MODE]

HDR = '''
#include <stdio.h>
/* S7 L1 store/K5/MX census (copy-only). */
static unsigned long long S7_MXQ=0, S7_LINK=0, S7_DEPTH=0;
static unsigned long long S7_D1=0, S7_D2=0, S7_D3=0, S7_D4=0, S7_D58=0, S7_D9P=0;
static unsigned long long S7_HIDE=0, S7_K5SET=0, S7_K5TRY=0, S7_K5DEFER=0, S7_K5WIN=0;
static unsigned long long S7_D3S=0, S7_SHORT=0, S7_LOSS=0, S7_MXVISWIN=0, S7_ELIG0=0;
static unsigned long long S7_G0=0, S7_G1=0, S7_G2=0;
static unsigned long long S7_STV=0, S7_STS=0, S7_STG=0;
static void __attribute__((unused)) s7_bucket(void) {
    unsigned long long d = S7_DEPTH;
    if (d <= 1) S7_D1++;
    else if (d == 2) S7_D2++;
    else if (d == 3) S7_D3++;
    else if (d == 4) S7_D4++;
    else if (d <= 8) S7_D58++;
    else S7_D9P++;
}
void s7_reset(void) {
    S7_MXQ=0;S7_LINK=0;S7_DEPTH=0;
    S7_D1=0;S7_D2=0;S7_D3=0;S7_D4=0;S7_D58=0;S7_D9P=0;
    S7_HIDE=0;S7_K5SET=0;S7_K5TRY=0;S7_K5DEFER=0;S7_K5WIN=0;
    S7_D3S=0;S7_SHORT=0;S7_LOSS=0;S7_MXVISWIN=0;S7_ELIG0=0;
    S7_G0=0;S7_G1=0;S7_G2=0;S7_STV=0;S7_STS=0;S7_STG=0;
}
void s7_dump(const char *label) {
    printf("S7D %s mxq=%llu link=%llu d1=%llu d2=%llu d3=%llu d4=%llu d58=%llu d9p=%llu hide=%llu k5set=%llu k5try=%llu k5defer=%llu k5win=%llu d3s=%llu short=%llu loss=%llu viswin=%llu elig0=%llu\\n",label,
        S7_MXQ,S7_LINK,S7_D1,S7_D2,S7_D3,S7_D4,S7_D58,S7_D9P,S7_HIDE,S7_K5SET,S7_K5TRY,S7_K5DEFER,S7_K5WIN,S7_D3S,S7_SHORT,S7_LOSS,S7_MXVISWIN,S7_ELIG0);
    printf("S7D %s g0=%llu g1=%llu g2=%llu stv=%llu sts=%llu stg=%llu\\n",label,
        S7_G0,S7_G1,S7_G2,S7_STV,S7_STS,S7_STG);
}
'''

EDITS = []
REPS = []
def ins(anchor, add, after=True):
    EDITS.append((anchor, add, after))
def rep(anchor, replacement):
    REPS.append((anchor, replacement))

ins("#define LZMESH_U1_DS_MAX 0x7fffffffu", HDR + "\n", after=False)

if MODE == "count":
    # MX entry: count queries reaching chain + reset depth
    ins("""    q = head[lzmesh_s2_hx(
        lzmesh_u2_load_n(src + pos, LZMESH_S2_MXLOAD), hb)];""",
        "\n    S7_MXQ++; S7_DEPTH=0;")
    # elig early-outs
    rep("""    if (!lzmesh_u37_elig(pos, size, relax))
        return 0;""",
        """    if (!lzmesh_u37_elig(pos, size, relax))
        { S7_ELIG0++; return 0; }""")
    rep("""    if (pos + LZMESH_S2_MXLOAD > size || head == NULL || prev == NULL
        || hb == 0u || hb > 21u)
        return 0;""",
        """    if (pos + LZMESH_S2_MXLOAD > size || head == NULL || prev == NULL
        || hb == 0u || hb > 21u)
        { S7_ELIG0++; return 0; }""")
    # link iterations
    ins("            q = prev[qq];", "\n            S7_LINK++; S7_DEPTH++;")
    # hide fires
    ins("            /* I3 hidden: K5-remember first hidden-verifying->=7. */",
        "\n            S7_HIDE++;")
    # k5 set
    ins("                    k5_have = 1;", "\n                    S7_K5SET++;")
    # D3 shadow exit
    rep("        if (!lzmesh_u2_head_eq(src + pos, src + qq, LZMESH_S2_MXHEAD))\n            return 0; /* D3 shadow: non-verifying blocks older */",
        "        if (!lzmesh_u2_head_eq(src + pos, src + qq, LZMESH_S2_MXHEAD))\n            { s7_bucket(); S7_D3S++; return 0; } /* D3 shadow */")
    # short + loss legs (brace-wrap bare continues)
    rep("""        if (ln < 6u)
            continue;""",
        """        if (ln < 6u)
            { S7_SHORT++; continue; }""")
    rep("""        if (!lzmesh_u37_loss_ok(ln, dist, 0))
            continue;""",
        """        if (!lzmesh_u37_loss_ok(ln, dist, 0))
            { S7_LOSS++; continue; }""")
    # visible win (r7: loss-ctx prefix; bare win x5 after QBR/T9 r0/r1)
    rep("""        if (!lzmesh_u37_loss_ok(ln, dist, 0))
            { S7_LOSS++; continue; }
        *blen = ln;
        *bdist = dist;
        return 1;""",
        """        if (!lzmesh_u37_loss_ok(ln, dist, 0))
            { S7_LOSS++; continue; }
        { s7_bucket(); S7_MXVISWIN++; }
        *blen = ln;
        *bdist = dist;
        return 1;""")
    # chain-exhausted fallthrough -> K5 section
    ins("""    /* K5: no visible->=6; fall back to hidden->=7 (NEW-last only;
     * defer to rep@P+1, len>=2). */""",
        "\n    s7_bucket();", after=False)
    # K5 tail eval: count evals; inside-if = fired
    rep("""    if (k5_have && !last_rep) {
        if (rep0 >= 1u && rep0 <= pos + 1u && pos + 2u < size""",
        """    { S7_K5TRY++; }
    if (k5_have && !last_rep) {
        if (rep0 >= 1u && rep0 <= pos + 1u && pos + 2u < size""")
    rep("            return 0; /* K5: defer to rep@P+1 */",
        "            { S7_K5DEFER++; return 0; } /* K5: defer to rep@P+1 */")
    ins("        *blen = k5_flen;", '\n        { S7_K5WIN++; printf("S7KPOS win pos=%lu len=%u dist=%u\\n", (unsigned long)pos, k5_flen, k5_fdist); }', after=False)
    # S4 guards: visit site
    rep("""        if (stored != NULL) {
            if (stored[pos])
                return;
            stored[pos] = 1u;
        }""",
        """        if (stored != NULL) {
            if (stored[pos])
                { S7_G0++; return; }
            stored[pos] = 1u;
        }
        S7_STV++;""")
    # S4 guards: catchup span site (16sp)
    rep("""                if (stored[i])
                    continue;
                stored[i] = 1u;""",
        """                if (stored[i])
                    { S7_G1++; continue; }
                stored[i] = 1u;
                S7_STS++;""")
    # S4 guards: catchup gap site (20sp)
    rep("""                    if (stored[i])
                        continue;
                    stored[i] = 1u;""",
        """                    if (stored[i])
                        { S7_G2++; continue; }
                    stored[i] = 1u;
                    S7_STG++;""")
elif MODE == "nobitmap":
    # delete S4 guard checks (keep stores); L1 legs only
    rep("""        if (stored != NULL) {
            if (stored[pos])
                return;
            stored[pos] = 1u;
        }""",
        """        (void)stored;""")
    rep("""                if (stored[i])
                    continue;
                stored[i] = 1u;""",
        """                ;""")
    rep("""                    if (stored[i])
                        continue;
                    stored[i] = 1u;""",
        """                    ;""")
elif MODE == "nok5":
    rep("    int k5_have = 0;",
        "    int k5_have = 0;\n    (void)k5_flen; (void)k5_fdist; (void)rep0;")
    # delete K5 tail block
    rep("""    if (k5_have && !last_rep) {
        if (rep0 >= 1u && rep0 <= pos + 1u && pos + 2u < size
            && src[pos + 1u] == src[pos + 1u - rep0]
            && src[pos + 2u] == src[pos + 2u - rep0])
            return 0; /* K5: defer to rep@P+1 */
        *blen = k5_flen;
        *bdist = k5_fdist;
        return 1;
    }
    return 0;""",
        """    return 0;""")
elif MODE == "noshortloss":
    # delete mx short + lossfail filter legs (both continue-legs)
    rep("""        if (ln < 6u)
            continue;""",
        """        ;""")
    rep("""        if (!lzmesh_u37_loss_ok(ln, dist, 0))
            continue;""",
        """        ;""")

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
    print("wrote %s (%d edits+%d reps) mode=%s" % (DST, len(EDITS), len(REPS), MODE))

if __name__ == "__main__":
    main()
