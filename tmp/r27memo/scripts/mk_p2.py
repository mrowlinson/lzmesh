#!/usr/bin/env python3
"""mk_p2.py: generate P2b(count 2)/P2c(count 4) enc variants (memo dual-L0 bed).

Inserts `_Pragma("clang loop unroll_count(N)")` + comment above BOTH m8 loops
in lzmesh_r2_emit_write (P2a recipe verbatim, count changed). Scratch only;
never touches the tree. Usage: mk_p2.py <src-enc.c> <count> <out-enc.c>
"""
import sys

ANCHOR = "            for (i = 0u; i < m8; i += 8u) {\n"


def main(src, count, out):
    with open(src) as f:
        text = f.read()
    n = text.count(ANCHOR)
    if n != 2:
        raise SystemExit(f"anchor count {n} != 2, refusing")
    repl = (
        f"            /* R27-P2 (memo dual-L0 bed): unroll cap {count} on m8 loop. */\n"
        f'            _Pragma("clang loop unroll_count({count})")\n' + ANCHOR
    )
    with open(out, "w") as f:
        f.write(text.replace(ANCHOR, repl))
    print(f"patched {n} sites count={count} -> {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
