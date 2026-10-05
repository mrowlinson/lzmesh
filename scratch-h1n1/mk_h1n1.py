#!/usr/bin/env python3
# mk_h1n1.py: H1 hash-pregate + N1 sc-live-guard prototype vehicle.
# Decision-identical by construction (mine1 proof + memo Q1 concur pending).
import sys

SRC = sys.argv[1] if len(sys.argv) > 1 else "lzmesh_enc.c"
DST = sys.argv[2] if len(sys.argv) > 2 else "lzmesh_enc_h1n1.c"

# H1: reject-quad fast-loss before both duel paths (all levels).
ANCHOR_H1 = """                              uint32_t litrun, int64_t sc, int sbduel) {
    if (level == 9 && sbduel)
        return lzmesh_t4_sb_win(hlen, hdist, clen, cdist);
    return lzmesh_u3_score(hlen, hdist, litrun + 1u) > sc;
}
"""
PATCH_H1 = """                              uint32_t litrun, int64_t sc, int sbduel) {
    /* H1 (r27-flex3): hlen<=clen && hdist>=cdist ==> LOSS on every duel
     * path (sb/score/cost monotone + -4 strict margin); skip the duel. */
    if (hlen <= clen && hdist >= cdist)
        return 0;
    if (level == 9 && sbduel)
        return lzmesh_t4_sb_win(hlen, hdist, clen, cdist);
    return lzmesh_u3_score(hlen, hdist, litrun + 1u) > sc;
}
"""

# N1a: sc_live hoistuel flag in the r6 block (loop-invariant).
ANCHOR_N1A = "    int r6_sbduel = lzmesh_t4_sbduel_on();\n"
PATCH_N1A = ANCHOR_N1A + (
    "    /* N1 (r27-flex3): sc consumed only by the rep score arm +\n"
    "     * hash score path, both unreachable unless L9 with m4/sbduel off\n"
    "     * (L5 takes l2 arms; L1 has no lazy gates). loop-invariant. */\n"
    "    int r6_sclive = (level == 9) && (!r6_m4 || !r6_sbduel);\n"
)

# N1b: guard the per-gate sc computation (init 0 keeps warn0).
ANCHOR_N1B = "            int64_t sc = lzmesh_u3_score(clen, cdist, litrun);\n"
PATCH_N1B = (
    "            int64_t sc = 0;\n"
    "            if (r6_sclive)\n"
    "                sc = lzmesh_u3_score(clen, cdist, litrun);\n"
)


def main():
    src = open(SRC).read()
    assert src.count(ANCHOR_H1) == 1, "H1 anchor: %d" % src.count(ANCHOR_H1)
    assert src.count(ANCHOR_N1A) == 1, "N1a anchor: %d" % src.count(ANCHOR_N1A)
    assert src.count(ANCHOR_N1B) == 1, "N1b anchor: %d" % src.count(ANCHOR_N1B)
    out = src.replace(ANCHOR_H1, PATCH_H1)
    out = out.replace(ANCHOR_N1A, PATCH_N1A)
    out = out.replace(ANCHOR_N1B, PATCH_N1B)
    assert "r6_sclive" in out and "hlen <= clen && hdist >= cdist" in out
    open(DST, "w").write(out)
    print("H1N1-WROTE", DST)


if __name__ == "__main__":
    sys.exit(main())
