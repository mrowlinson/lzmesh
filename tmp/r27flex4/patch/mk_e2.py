#!/usr/bin/env python3
# mk_e2.py (r27-flex4): E2 strict ln<N halves delete (garnish1 E2).
# 6 sites: slot_best_r0 x h1/h2/h3 + slot_best_r1 x h1/h2/h3.
# PROVEN dead: extend(src,size,pos,q,need) returns ln>=need always (head
# verified n bytes + caller-proven bounds) => `ln<N ||` half never fires.
# `dist>=filt` halves KEPT (h3 8.6% fires; h1/h2 0 in-train = corpus luck).
# Stock slot_best + h1only halves NOT touched (out of E2's 6).
# ~300K cmps/train, ~0.05% optimistic. micro-additive: re-verify layout post-delete.
# Provenance: re-derived from r27-mL9 mk_e2.py (dd91ccaf9, own code, git-show
# only) with DST re-namespaced to r27flex4; byte-identity vs mL9 vehicle
# pin 197de69e... is the acceptance check.
import sys

SRC = "port/bench/air/r23mL9/enc-07700a11.c"
DST = "port/bench/air/r27flex4/enc-e2.c"

SITES = [
    # (tag, indent, posvar, need)
    ("r0-h1", "        ", "pos", "7"),
    ("r0-h2", "        ", "pos", "5"),
    ("r0-h3", "            ", "pos", "3"),
    ("r1-h1", "        ", "pp", "7"),
    ("r1-h2", "        ", "pp", "5"),
    ("r1-h3", "            ", "pp", "3"),
]


def main():
    src = open(SRC).read()
    out = src
    for tag, ind, pv, need in SITES:
        old = (
            "%suint32_t ln = lzmesh_u37_extend(src, size, %s, (size_t)q, %su);\n"
            "%sif (ln < %su\n"
            "%s    || dist >= lzmesh_p3_filt_maxd[ln < 6u ? ln : 6u])"
            % (ind, pv, need, ind, need, ind)
        )
        new = (
            "%suint32_t ln = lzmesh_u37_extend(src, size, %s, (size_t)q, %su);\n"
            "%s/* R27-E2 (%s): ln<%s half PROVEN dead (extend>=need always). */\n"
            "%sif (dist >= lzmesh_p3_filt_maxd[ln < 6u ? ln : 6u])"
            % (ind, pv, need, ind, tag, need, ind)
        )
        assert out.count(old) == 1, "anchor not unique: %s" % tag
        out = out.replace(old, new)
    assert out.count("R27-E2") == 6, "need exactly 6 edits"
    open(DST, "w").write(out)
    print("E2-WROTE", DST)


if __name__ == "__main__":
    sys.exit(main())
