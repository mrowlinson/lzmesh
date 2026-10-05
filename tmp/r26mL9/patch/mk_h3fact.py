#!/usr/bin/env python3
# mk_h3fact.py: V0 -> h3fact (shared seacut-window prefix; decision-identical).
# Usage: mk_h3fact.py <v0enc> <outenc>
# Hoists Cb_new<B + mlen<=3 + [SPLITMIN,litrun) window shared by F1/YF/S1.
# Soundness: toks[i+1] always valid (loop i<n_real + term entry + existing
# unconditional cost[i+1] load); yf_l9cut_on() pure (static-cached); &&-reorder
# preserves decisions. L1 twin untouched (L1REMAIN=43 != SPLITMIN=9).
import sys

HOIST = """            } else {
                /* R26-H3FACT: shared seacut-window prefix (decision-identical).
                 * F1/YF/S1 re-test Cb_new<B + mlen<=3 + [SPLITMIN,litrun);
                 * computed once here (~6 branches -> ~3/iter). &&-reorder is
                 * decision-preserving (pure operands; yf_on static-cached). */
                uint32_t h3_mlen1 = toks[i + 1u].mlen;
                uint32_t h3_lr1 = toks[i + 1u].litrun;
                int h3_cblt = (Cb_new < B);
                size_t h3_bcb = h3_cblt ? (size_t)B - (size_t)Cb_new : 0u;
                int h3_win = (h3_cblt && h3_mlen1 <= 3u
                              && h3_bcb < (size_t)h3_lr1
                              && h3_bcb >= (size_t)LZMESH_H3_SPLITMIN);
"""

OLD_ELSE = "            } else {\n"
OLD_F1 = """                if (f1mid && level == 5 && Cb_new < B
                    && toks[i + 1u].mlen <= 3u
                    && (size_t)B - (size_t)Cb_new
                        < (size_t)toks[i + 1u].litrun
                    && (size_t)B - (size_t)Cb_new
                        >= (size_t)LZMESH_H3_SPLITMIN)
                    seacut = 1;
"""
NEW_F1 = """                if (f1mid && level == 5 && h3_win)
                    seacut = 1;
"""
OLD_YF = """                if (f1mid == 2 && level == 9
                    && lzmesh_yf_l9cut_on()
                    && Cb_new < B
                    && toks[i + 1u].mlen <= 3u
                    && (size_t)B - (size_t)Cb_new
                        < (size_t)toks[i + 1u].litrun
                    && (size_t)B - (size_t)Cb_new
                        >= (size_t)LZMESH_H3_SPLITMIN)
                    seacut = 1;
"""
NEW_YF = """                if (f1mid == 2 && level == 9 && h3_win
                    && lzmesh_yf_l9cut_on())
                    seacut = 1;
"""
OLD_S1 = """                if (f1mid == 1 && i + 1u < n_real && level == 9
                    && toks[i + 1u].mlen <= 3u && Cb_new < B
                    && lzmesh_yf_l9cut_on()
                    && (size_t)B - (size_t)Cb_new
                        < (size_t)toks[i + 1u].litrun
                    && (size_t)B - (size_t)Cb_new
                        >= (size_t)LZMESH_H3_SPLITMIN)
                    yf++;
"""
NEW_S1 = """                if (f1mid == 1 && i + 1u < n_real && level == 9 && h3_win
                    && lzmesh_yf_l9cut_on())
                    yf++;
"""


def main():
    v0, out = sys.argv[1], sys.argv[2]
    src = open(v0).read()
    # anchor hoist: the specific `} else {` preceding the F1 comment.
    anchor = OLD_ELSE + "                /* F1: strictly-mid-sea cut ahead"
    assert src.count(anchor) == 1, f"anchor count={src.count(anchor)}"
    src = src.replace(anchor, HOIST + "                /* F1: strictly-mid-sea cut ahead")
    for old, new, nm in [(OLD_F1, NEW_F1, "F1"), (OLD_YF, NEW_YF, "YF"), (OLD_S1, NEW_S1, "S1")]:
        assert src.count(old) == 1, f"{nm} count={src.count(old)}"
        src = src.replace(old, new)
    open(out, "w").write(src)
    print(f"H3FACT-OK {v0} -> {out}")


if __name__ == "__main__":
    main()
