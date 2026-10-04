#!/usr/bin/env python3
# mk_pert2a.py: P2a unroll_count(1) on BOTH m8 loops (memo p2valid1, rank 1).
# PGO inflation = compiler over-unroll of the source-x8 loops; count(1)
# disables further unroll, restoring base shape. Zero semantic change.
import sys

SRC = "port/bench/air/r23mL9/enc-07700a11.c"
DST = "port/bench/air/r25mL9/enc-pert2a.c"

# loop 1: <512B arm (stock acc_put x8). loop 2: >=512B arm (put_l0 x8).
A1 = """        if (n8 < 512u) {
            for (i = 0u; i < m8; i += 8u) {
                lzmesh_u35_acc_put(&uacc[0], &pos[0], codes[src[i]],"""
A2 = """            for (i = 0u; i < m8; i += 8u) {
                lzmesh_u35_acc_put_l0(&uacc[0], &pos[0], ctab[src[i]]);"""


def pragma(anchor):
    return anchor.replace(
        "            for (i = 0u; i < m8; i += 8u) {",
        "            /* R25-P2a (memo p2valid1 rank 1): disable PGO over-unroll. */\n"
        '            _Pragma("clang loop unroll_count(1)")\n'
        "            for (i = 0u; i < m8; i += 8u) {",
    )


def main():
    src = open(SRC).read()
    assert src.count(A1) == 1, "loop1 anchor not unique"
    assert src.count(A2) == 1, "loop2 anchor not unique"
    out = src.replace(A1, pragma(A1))
    out = out.replace(A2, pragma(A2))
    assert out.count("unroll_count(1)") == 2, "need exactly 2 pragmas"
    open(DST, "w").write(out)
    print("P2a-WROTE", DST)


if __name__ == "__main__":
    sys.exit(main())
