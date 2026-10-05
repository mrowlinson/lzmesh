#!/usr/bin/env python3
# mk_p2c.py: P2c unroll_count(4) on BOTH m8 loops (ADD1 rank-2 "try 2, then 4").
# P2a count(1) burned NULL (0/24); 2/4 untested. Caps PGO mass-driven unroll
# at 4x instead of disabling. Zero semantic change. T1 locus draw #5.
import sys

SRC = "port/bench/air/r23mL9/enc-07700a11.c"
DST = "port/bench/air/r27mL9/enc-p2c.c"

# loop 1: <512B arm (stock acc_put x8). loop 2: >=512B arm (put_l0 x8).
A1 = """        if (n8 < 512u) {
            for (i = 0u; i < m8; i += 8u) {
                lzmesh_u35_acc_put(&uacc[0], &pos[0], codes[src[i]],"""
A2 = """            for (i = 0u; i < m8; i += 8u) {
                lzmesh_u35_acc_put_l0(&uacc[0], &pos[0], ctab[src[i]]);"""


def pragma(anchor):
    return anchor.replace(
        "            for (i = 0u; i < m8; i += 8u) {",
        "            /* R27-P2c (ADD1 rank 2): cap PGO over-unroll at 4x. */\n"
        '            _Pragma("clang loop unroll_count(4)")\n'
        "            for (i = 0u; i < m8; i += 8u) {",
    )


def main():
    src = open(SRC).read()
    assert src.count(A1) == 1, "loop1 anchor not unique"
    assert src.count(A2) == 1, "loop2 anchor not unique"
    out = src.replace(A1, pragma(A1))
    out = out.replace(A2, pragma(A2))
    assert out.count("unroll_count(4)") == 2, "need exactly 2 pragmas"
    open(DST, "w").write(out)
    print("P2c-WROTE", DST)


if __name__ == "__main__":
    sys.exit(main())
