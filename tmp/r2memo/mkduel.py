#!/usr/bin/env python3
# mkduel.py -- generate tmp/r2memo/enc_duel.c (counter-instrumented COPY of
# port/src/lzmesh_enc.c @401b06b2, lazy-duel region only) for QUESTION-r2enc9-1.
# Copy-only; port/ untouched. Byte-gate: duel-census out == port_cli out.
import sys

SRC = "port/src/lzmesh_enc.c"
DST = "tmp/r2memo/enc_duel.c"

HDR = '''
#include <stdio.h>
/* R2MEMO duel census (copy-only). Legs: 0 L5REP 1 L5HASH 2 L9M4 3 L9SCORE
 * 4 L9SB 5 L9HSCORE 6 P2. Margin buckets: 0:<=0 1:1 2:2 3:3 4:4 5:5-8
 * 6:9-16 7:17-64 8:65+. */
static unsigned long long R2D_DUELS=0;
static unsigned long long R2D_R0HAVE=0, R2D_HHAVE=0;
static unsigned long long R2D_L5_REPW=0, R2D_L5_HASHW=0;
static unsigned long long R2D_L9_FORCEW=0, R2D_L9_M4W=0, R2D_L9_SCOREW=0;
static unsigned long long R2D_L9_HASHW=0, R2D_L9_HASHSB=0, R2D_L9_HASHSCORE=0;
static unsigned long long R2D_P2W=0, R2D_P2Q=0;
static unsigned long long R2D_HSTRICT=0, R2D_STAY=0;
static unsigned long long R2D_HASHQ=0, R2D_MXQ=0;
static unsigned long long R2D_MGB[7][9]={{0,0,0,0,0,0,0,0,0},{0,0,0,0,0,0,0,0,0},{0,0,0,0,0,0,0,0,0},{0,0,0,0,0,0,0,0,0},{0,0,0,0,0,0,0,0,0},{0,0,0,0,0,0,0,0,0},{0,0,0,0,0,0,0,0,0}};
static unsigned long long R2D_PEEK[4]={0,0,0,0};
static unsigned long long R2D_PEEK_DO=0, R2D_PEEK_SKIP=0, R2D_PEEK_TC=0;
static void r2d_mg(int leg, long long mg) {
    int b = mg<=0?0:mg==1?1:mg==2?2:mg==3?3:mg==4?4:mg<=8?5:mg<=16?6:mg<=64?7:8;
    R2D_MGB[leg][b]++;
}
void r2d_reset(void) {
    R2D_DUELS=0;R2D_R0HAVE=0;R2D_HHAVE=0;R2D_L5_REPW=0;R2D_L5_HASHW=0;
    R2D_L9_FORCEW=0;R2D_L9_M4W=0;R2D_L9_SCOREW=0;R2D_L9_HASHW=0;
    R2D_L9_HASHSB=0;R2D_L9_HASHSCORE=0;R2D_P2W=0;R2D_P2Q=0;
    R2D_HSTRICT=0;R2D_STAY=0;R2D_HASHQ=0;R2D_MXQ=0;
    R2D_PEEK_DO=0;R2D_PEEK_SKIP=0;R2D_PEEK_TC=0;
    for(int l=0;l<7;l++)for(int b=0;b<9;b++)R2D_MGB[l][b]=0;
    for(int i=0;i<4;i++)R2D_PEEK[i]=0;
}
void r2d_dump(const char *label) {
    const char *ln[7]={"L5REP","L5HASH","L9M4","L9SCORE","L9SB","L9HSCORE","P2"};
    printf("R2D %s duels=%llu r0have=%llu hhave=%llu hashq=%llu mxq=%llu\\n",label,
        R2D_DUELS,R2D_R0HAVE,R2D_HHAVE,R2D_HASHQ,R2D_MXQ);
    printf("R2D %s wins L5rep=%llu L5hash=%llu L9force=%llu L9m4=%llu L9score=%llu L9hash=%llu(sb=%llu,sc=%llu) P2=%llu P2q=%llu hstrict=%llu stay=%llu\\n",
        label,R2D_L5_REPW,R2D_L5_HASHW,R2D_L9_FORCEW,R2D_L9_M4W,R2D_L9_SCOREW,
        R2D_L9_HASHW,R2D_L9_HASHSB,R2D_L9_HASHSCORE,R2D_P2W,R2D_P2Q,R2D_HSTRICT,R2D_STAY);
    for(int l=0;l<7;l++){
        printf("R2D %s mg%s=",label,ln[l]);
        for(int b=0;b<9;b++)printf("%s%llu",b?",":"",R2D_MGB[l][b]);
        printf("\\n");
    }
    printf("R2D %s peek out00=%llu out01=%llu out10=%llu out11=%llu do=%llu skip=%llu tc=%llu\\n",
        label,R2D_PEEK[0],R2D_PEEK[1],R2D_PEEK[2],R2D_PEEK[3],R2D_PEEK_DO,R2D_PEEK_SKIP,R2D_PEEK_TC);
}
'''

EDITS = []
REPS = []
def ins(anchor, add, after=True):
    EDITS.append((anchor, add, after))
def rep(anchor, replacement):
    REPS.append((anchor, replacement))

ins("#define LZMESH_U1_DS_MAX 0x7fffffffu", HDR + "\n", after=False)
# E1 region entry
ins("""        if (chave && !cis_rep && !lzmesh_m1_long_take(level, clen)
            && lzmesh_u3_lazy_on(level) && !j4_hit) {""",
    "\n            R2D_DUELS++;")
# E2+E3: the +1 hash probe is braceless if/else (one arm runs per duel);
# count the query + tallies at f3_pp (no early exits between probe and here)
ins("            size_t f3_pp = pos + 1u;",
    "\n            R2D_R0HAVE += (unsigned)r0have; R2D_HHAVE += (unsigned)hhave; if (level == 1) R2D_MXQ++; else R2D_HASHQ++;")
# E4 L5 rep win
ins("                    && lzmesh_l2_rep_win(clen, cdist, r0len)) {",
    "\n                    { long long r2mg = (long long)lzmesh_l2_cost(cdist) - ((long long)4 * ((long long)clen - (long long)r0len) + 4); R2D_L5_REPW++; r2d_mg(0, r2mg); }")
# E5 L5 hash win (+ strict)
ins("""                    && lzmesh_l2_hash_win(clen, cdist, hlen,
                                          hdist)) {""",
    "\n                    { long long r2mg = (long long)lzmesh_l2_cost(cdist) - ((long long)lzmesh_l2_cost(hdist) + (long long)4 * ((long long)clen - (long long)hlen) + 4); R2D_L5_HASHW++; r2d_mg(1, r2mg); if (r0have && !lzmesh_l2_rep_win(clen, cdist, r0len)) R2D_HSTRICT++; }")
# E6 L9 rep win (force vs m4 vs score)
ins("                                              litrun + 1u) > sc))) {",
    "\n                { int r2f = (level != 1 && r0len >= 3u && (r0len >= clen || (r0dist == 1u && level != 9)));"
    "\n                  if (level == 9 && r2f) { R2D_L9_FORCEW++; }"
    "\n                  else if (level == 9 && lzmesh_m4_on()) { long long r2mg = (long long)lzmesh_l2_cost(cdist) - ((long long)4 * ((long long)clen - (long long)r0len) + 4); R2D_L9_M4W++; r2d_mg(2, r2mg); }"
    "\n                  else if (level == 9) { long long r2mg = (long long)lzmesh_u3_score(r0len, r0dist, litrun + 1u) - (long long)sc; R2D_L9_SCOREW++; r2d_mg(3, r2mg); } }")
# E7 L9 hash win (+ strict)
ins("""                && lzmesh_t4_hash_win(level, hlen, hdist, clen,
                                      cdist, litrun, sc)) {""",
    "\n                { long long r2mg;"
    "\n                  if (level == 9) R2D_L9_HASHW++;"
    "\n                  if (level == 9 && lzmesh_t4_sbduel_on()) { long long dl = (long long)hlen - (long long)clen; long long ds = (long long)lzmesh_u3_sb_of(hdist) - (long long)lzmesh_u3_sb_of(cdist); r2mg = (long long)4 * dl - ds - 4; R2D_L9_HASHSB++; r2d_mg(4, r2mg); }"
    "\n                  else if (level == 9) { r2mg = (long long)lzmesh_u3_score(hlen, hdist, litrun + 1u) - (long long)sc; R2D_L9_HASHSCORE++; r2d_mg(5, r2mg); }"
    "\n                  { int r2f = (level != 1 && r0len >= 3u && (r0len >= clen || (r0dist == 1u && level != 9))); int r2rw = r0have && (r2f || (level == 9 && lzmesh_m4_on() ? lzmesh_m4_rep_win(clen, cdist, r0len) : lzmesh_u3_score(r0len, r0dist, litrun + 1u) > sc)); if (level == 9 && r0have && !r2rw) R2D_HSTRICT++; } }")
# E8 +2 probes + wins
ins("            if (level == 9 && lzmesh_m4_on() && !chal_win) {",
    "\n                R2D_P2Q++;", after=True)
ins("            if (level == 5 && !chal_win) {",
    "\n                R2D_P2Q++;", after=True)
rep("""                    && lzmesh_j3_p2_win(clen, cdist, n2len)) {
                    lzmesh_i5_direct(big, small, src, size, pos + 1u, hb,""",
    """                    && lzmesh_j3_p2_win(clen, cdist, n2len)) {
                    { long long r2mg = (long long)lzmesh_j3_cost(cdist) - ((long long)4 * ((long long)clen - (long long)n2len) + 8); R2D_P2W++; r2d_mg(6, r2mg); }
                    lzmesh_i5_direct(big, small, src, size, pos + 1u, hb,""")
rep("""                    && lzmesh_j3_p2_win(clen, cdist, n2len)) {
                    lzmesh_k2_drain(head, prev, big, small, vis, src,""",
    """                    && lzmesh_j3_p2_win(clen, cdist, n2len)) {
                    { long long r2mg = (long long)lzmesh_j3_cost(cdist) - ((long long)4 * ((long long)clen - (long long)n2len) + 8); R2D_P2W++; r2d_mg(6, r2mg); }
                    lzmesh_k2_drain(head, prev, big, small, vis, src,""")
# E9 stay at region end
ins("""        }
        if (!chave) {""",
    "            R2D_STAY += chal_win ? 0 : 1;\n", after=False)
# E10 peek-store gating (L9)
ins("""            if (level == 9 && lzmesh_t4_peek_on() && pos != f3_pp + 1u""",
    "            { int r2d_tc = (lzmesh_tc_peekrep_on() && chal_win && cis_rep && cdist > 19u); int r2d_do = (level == 9 && lzmesh_t4_peek_on() && pos != f3_pp + 1u && !r2d_tc); R2D_PEEK[chal_win * 2 + cis_rep]++; if (r2d_do) R2D_PEEK_DO++; else R2D_PEEK_SKIP++; if (r2d_tc) R2D_PEEK_TC++; }\n",
    after=False)

def main():
    import sys
    t = open(SRC).read()
    for anchor, add, after in EDITS:
        n = t.count(anchor)
        if n != 1:
            print("ANCHOR x%d: %r" % (n, anchor[:80]))
            sys.exit(1)
        t = t.replace(anchor, (anchor + add) if after else (add + anchor))
    for anchor, replacement in REPS:
        n = t.count(anchor)
        if n != 1:
            print("REP-ANCHOR x%d: %r" % (n, anchor[:80]))
            sys.exit(1)
        t = t.replace(anchor, replacement)
    open(DST, "w").write(t)
    print("wrote %s (%d edits+%d reps)" % (DST, len(EDITS), len(REPS)))

if __name__ == "__main__":
    main()

