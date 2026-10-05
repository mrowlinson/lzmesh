#!/usr/bin/env python3
# mk_minebed.py: scratch T2-mine bed (counts only, NEVER a vehicle).
# Instruments 3 sites + destructor TSV dump. COUNT-IDENT vs pristine.
import sys

SRC = sys.argv[1] if len(sys.argv) > 1 else "lzmesh_enc.c"
DST = sys.argv[2] if len(sys.argv) > 2 else "lzmesh_enc_minebed.c"

# Bed A: hash-duel quad-split (inside lzmesh_t4_hash_win; all args in scope).
ANCHOR_A = """static int lzmesh_t4_hash_win(int level, uint32_t hlen, uint32_t hdist,
                              uint32_t clen, uint32_t cdist,
                              uint32_t litrun, int64_t sc, int sbduel) {
    if (level == 9 && sbduel)
        return lzmesh_t4_sb_win(hlen, hdist, clen, cdist);
    return lzmesh_u3_score(hlen, hdist, litrun + 1u) > sc;
}
"""
PATCH_A = """static int lzmesh_t4_hash_win(int level, uint32_t hlen, uint32_t hdist,
                              uint32_t clen, uint32_t cdist,
                              uint32_t litrun, int64_t sc, int sbduel) {
    extern unsigned long long mh_hash[4][2][2][2];
    int _li = level == 9 ? 0 : level == 5 ? 1 : level == 1 ? 2 : 3;
    int _le = (hlen <= clen) ? 1 : 0;
    int _ge = (hdist >= cdist) ? 1 : 0;
    int _w;
    if (level == 9 && sbduel)
        _w = lzmesh_t4_sb_win(hlen, hdist, clen, cdist);
    else
        _w = (lzmesh_u3_score(hlen, hdist, litrun + 1u) > sc) ? 1 : 0;
    mh_hash[_li][_le][_ge][_w]++;
    return _w;
}
"""

# Bed C: sc-site env split (append after sc def; r6_* in scope).
ANCHOR_C = "            int64_t sc = lzmesh_u3_score(clen, cdist, litrun);\n"
PATCH_C = ANCHOR_C + (
    "            { extern unsigned long long mh_sc[4][2][2];\n"
    "              int _li = level == 9 ? 0 : level == 5 ? 1 : level == 1 ? 2 : 3;\n"
    "              mh_sc[_li][r6_m4 ? 1 : 0][r6_sbduel ? 1 : 0]++; }\n"
)

# Bed B: peek-store split (prepend before the peek-store if).
ANCHOR_B = """            if (level == 9 && r6_t4peek && pos != f3_pp + 1u
                && !(r6_tcpr && chal_win && cis_rep
                     && cdist > 19u)) {
"""
PATCH_B = (
    "            { extern unsigned long long mh_peek[4][2][2][2][2][2];\n"
    "              int _li = level == 9 ? 0 : level == 5 ? 1 : level == 1 ? 2 : 3;\n"
    "              int _cw = chal_win ? 1 : 0, _cr = cis_rep ? 1 : 0;\n"
    "              int _far = (cdist > 19u) ? 1 : 0, _p2 = (pos == f3_pp + 1u) ? 1 : 0;\n"
    "              int _st = (level == 9 && r6_t4peek && !_p2 && !(r6_tcpr && _cw && _cr && _far)) ? 1 : 0;\n"
    "              mh_peek[_li][_cw][_cr][_far][_p2][_st]++; }\n"
) + ANCHOR_B

TAIL = """
/* MINEBED counters (scratch only). */
unsigned long long mh_hash[4][2][2][2];
unsigned long long mh_sc[4][2][2];
unsigned long long mh_peek[4][2][2][2][2][2];
__attribute__((destructor)) static void mh_dump(void) {
    const char *p = getenv("MINE_HIST_OUT");
    FILE *f = fopen(p ? p : "minehist.tsv", "w");
    int a, b, c, d, e, g;
    static const char *lv[4] = {"L9", "L5", "L1", "Lx"};
    if (!f) return;
    for (a = 0; a < 4; a++)
        for (b = 0; b < 2; b++)
            for (c = 0; c < 2; c++)
                for (d = 0; d < 2; d++)
                    fprintf(f, "HASH\\t%s\\tle%d\\tge%d\\twin%d\\t%llu\\n",
                            lv[a], b, c, d, mh_hash[a][b][c][d]);
    for (a = 0; a < 4; a++)
        for (b = 0; b < 2; b++)
            for (c = 0; c < 2; c++)
                fprintf(f, "SC\\t%s\\tm4_%d\\tsb_%d\\t%llu\\n",
                        lv[a], b, c, mh_sc[a][b][c]);
    for (a = 0; a < 4; a++)
        for (b = 0; b < 2; b++)
            for (c = 0; c < 2; c++)
                for (d = 0; d < 2; d++)
                    for (e = 0; e < 2; e++)
                        for (g = 0; g < 2; g++)
                            fprintf(f, "PEEK\\t%s\\tcw%d\\tcr%d\\tfar%d\\tp2_%d\\tst%d\\t%llu\\n",
                                    lv[a], b, c, d, e, g,
                                    mh_peek[a][b][c][d][e][g]);
    fclose(f);
}
"""


def main():
    src = open(SRC).read()
    assert src.count(ANCHOR_A) == 1, "anchor A not unique: %d" % src.count(ANCHOR_A)
    assert src.count(ANCHOR_C) == 1, "anchor C not unique: %d" % src.count(ANCHOR_C)
    assert src.count(ANCHOR_B) == 1, "anchor B not unique: %d" % src.count(ANCHOR_B)
    out = src.replace(ANCHOR_A, PATCH_A)
    out = out.replace(ANCHOR_C, PATCH_C)
    out = out.replace(ANCHOR_B, PATCH_B)
    assert "mh_hash[_li][_le][_ge][_w]++" in out
    assert "mh_sc[_li]" in out and "mh_peek[_li]" in out
    out = out + TAIL
    open(DST, "w").write(out)
    print("MINEBED-WROTE", DST)


if __name__ == "__main__":
    sys.exit(main())
