#!/usr/bin/env python3
# mk_p3lay.py: P3 B3 twin constructor (PRE-REG v1: laypad twin per gate vehicle).
# Usage: mk_p3lay.py <p3enc> <outenc>.
# Appends the R23-LAYPAD pad fn (verbatim) to P3 src => enc-p3-lay.c.
# Bytes-identical by construction (pad never called); IDENT gated in B3 run.
import sys

PAD = """
/* R26-P3LAY (B3 twin constructor mk_p3lay.py): layout-perturb dummy,
 * R23-LAYPAD block verbatim (used => emitted, never called). Shifts
 * addresses of all following functions; output-neutral by construction
 * (no caller, volatile sink). */
__attribute__((used)) static void lzmesh_r26_p3lay(void) {
    volatile unsigned long s = 1469598103934665603UL;
    int i;
    for (i = 0; i < 128; i++)
        s = (s ^ (unsigned long)(i * 1099511628211UL)) * 16777619UL;
    (void)s;
}
"""


def main():
    src, dst = sys.argv[1], sys.argv[2]
    body = open(src).read()
    assert "lzmesh_r26_p3lay" not in body, "already has pad"
    open(dst, "w").write(body + PAD)
    print("P3LAY-WROTE", dst)


if __name__ == "__main__":
    main()
