#!/usr/bin/env python3
# mk_pert1.py: P1 cold-split of put_l0 drain (memo ADD1 rank 1).
# Moves the nbits>=32 drain arm of lzmesh_u35_acc_put_l0 into a noinline
# helper. Same puts, same order, smaller hot loop. Bytes-identical by
# construction (call boundary transparent; op sequence verbatim when taken).
import sys

SRC = "port/bench/air/r23mL9/enc-07700a11.c"
DST = "port/bench/air/r25mL9/enc-pert1.c"

HELPER = """/* R25-P1 (memo ADD1 rank 1, TARGETED): manual cold-split of the put_l0
 * drain. r2_emit_write is the only inflated hot locus fn PGO did NOT
 * cold-split (lengths got one); this completes the observed pattern.
 * Same puts, same order; call boundary transparent => identical bytes. */
static __attribute__((noinline)) void
lzmesh_u35_acc_put_l0_drain(lzmesh_u35_acc *a) {
    uint32_t w = (uint32_t)a->acc;
    memcpy(a->out, &w, 4u);
    a->out += 4;
    a->acc >>= 32;
    a->nbits -= 32u;
}

"""

OLD_PUTL0 = """lzmesh_u35_acc_put_l0(lzmesh_u35_acc *a, unsigned *pos, uint32_t e) {
    unsigned n = e >> 16;
    if (n == 0u)
        return;
    if (a->nbits >= 32u) {
        uint32_t w = (uint32_t)a->acc;
        memcpy(a->out, &w, 4u);
        a->out += 4;
        a->acc >>= 32;
        a->nbits -= 32u;
    }
"""
NEW_PUTL0 = """lzmesh_u35_acc_put_l0(lzmesh_u35_acc *a, unsigned *pos, uint32_t e) {
    unsigned n = e >> 16;
    if (n == 0u)
        return;
    if (a->nbits >= 32u)
        lzmesh_u35_acc_put_l0_drain(a); /* R25-P1: cold-split */
"""


def main():
    src = open(SRC).read()
    assert src.count(OLD_PUTL0) == 1, "put_l0 anchor not unique"
    # insert helper immediately before the put_l0 DEFINITION (anchor incl decl)
    decl_anchor = "static inline __attribute__((always_inline)) void\nlzmesh_u35_acc_put_l0(lzmesh_u35_acc *a, unsigned *pos, uint32_t e) {"
    assert src.count(decl_anchor) == 1, "put_l0 decl anchor not unique"
    out = src.replace(decl_anchor, HELPER + decl_anchor)
    out = out.replace(OLD_PUTL0, NEW_PUTL0)
    open(DST, "w").write(out)
    print("P1-WROTE", DST)


if __name__ == "__main__":
    sys.exit(main())
