#!/usr/bin/env python3
# mk_pert2.py: P2 unroll-cap pragma on the ctab/put_l0 i+=8 loop (memo ADD1 rank 2).
# Usage: mk_pert2.py <count: 2|4>. Caps PGO mass-driven unroll. Same work.
import sys

SRC = "port/bench/air/r23mL9/enc-07700a11.c"

ANCHOR = """            for (i = 0u; i < 256u; i++)
                ctab[i] = (uint32_t)codes[i] | ((uint32_t)lens[i] << 16);
            for (i = 0u; i < m8; i += 8u) {
                lzmesh_u35_acc_put_l0(&uacc[0], &pos[0], ctab[src[i]]);"""


def main():
    n = sys.argv[1]
    assert n in ("2", "4"), "count must be 2 or 4"
    dst = f"port/bench/air/r25mL9/enc-pert2u{n}.c"
    src = open(SRC).read()
    assert src.count(ANCHOR) == 1, "loop anchor not unique"
    repl = ANCHOR.replace(
        "            for (i = 0u; i < m8; i += 8u) {",
        "            /* R25-P2 (memo ADD1 rank 2): cap PGO mass-driven unroll. */\n"
        f"            _Pragma(\"clang loop unroll_count({n})\")\n"
        "            for (i = 0u; i < m8; i += 8u) {",
    )
    open(dst, "w").write(src.replace(ANCHOR, repl))
    print("P2-WROTE", dst)


if __name__ == "__main__":
    sys.exit(main())
