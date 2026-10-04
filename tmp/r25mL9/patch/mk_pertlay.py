#!/usr/bin/env python3
# mk_pertlay.py: B3 twin constructor (PRE-REG AMENDMENT v3).
# Usage: mk_pertlay.py <winner: pert1|pert2u2|pert2u4>.
# Appends the R23-LAYPAD pad fn (verbatim, from the enc-07700a11.c ->
# enc-laypad.c diff) to the winner src => enc-<winner>-lay.c (layout twin
# for the B3 laypad-of-record). Bytes-identical by construction (pad never
# called); IDENT 12/12 gated in the B3 script run.
import sys

PAD = """
/* R25-PERTLAY (B3 twin constructor mk_pertlay.py): layout-perturb dummy,
 * R23-LAYPAD block verbatim (used => emitted, never called). Shifts
 * addresses of all following functions; output-neutral by construction
 * (no caller, volatile sink). */
__attribute__((used)) static void lzmesh_r25_pertlay(void) {
    volatile unsigned long s = 1469598103934665603UL;
    int i;
    for (i = 0; i < 128; i++)
        s = (s ^ (unsigned long)(i * 1099511628211UL)) * 16777619UL;
    (void)s;
}
"""


def main():
    w = sys.argv[1]
    assert w in ("pert1", "pert2a"), "winner must be pert1|pert2a"
    src = f"port/bench/air/r25mL9/enc-{w}.c"
    dst = f"port/bench/air/r25mL9/enc-{w}-lay.c"
    body = open(src).read()
    assert "lzmesh_r25_pertlay" not in body, "already has pad"
    open(dst, "w").write(body + PAD)
    print("PERTLAY-WROTE", dst)


if __name__ == "__main__":
    sys.exit(main())
