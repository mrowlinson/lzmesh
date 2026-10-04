"""R24-DIET: put_huff minus provably-dead work (putcensus 2nd ticket).

put_huff (sole call site: p16 hot loop) does per symbol: n==0 early
return + ((1u<<n)-1) mask + drain. Both dead:
- n==0: M2-proof (n=lens[sp[i]] in 1..10: table built from this stream,
  q-floor+rank cap 10, every stream byte used; census n0=0 + batteries).
- mask: canon gate (code<2^len enforced, build fails else) + rev
  width-preserving + codes zero for unused syms + every emitted sym used.
In-place diet (no new fn; units never reference put_huff: static, sole
site p16 — T2a caution N/A, verified by grep over tests/).
Deletion-class (compiler cannot undo, unlike huf-pack v1/v2 KILLED).
L0-inert by dispatch (p16 in u37 only; see LANE).
"""
import sys

src = open(sys.argv[1]).read()

old = """static inline __attribute__((always_inline)) void
lzmesh_u35_acc_put_huff(lzmesh_u35_acc *a, unsigned *pos,
                        unsigned val, unsigned n) {
    uint64_t v;
    if (n == 0u)
        return;
    v = (uint64_t)(val & ((1u << n) - 1u));"""
new = """/* R24-DIET (putcensus 2nd ticket): n==0 early return deleted (M2-proof:
 * n in 1..10 at the sole call site p16 hot loop) + ((1u<<n)-1) mask
 * deleted (canon gate code<2^len + rev width + codes-zero-unused +
 * every emitted sym used; FULL/HOLD/FRESH/d77 prove globally).
 * Contract strengthened: n in 1..10, val < 2^n. Drain verbatim. */
static inline __attribute__((always_inline)) void
lzmesh_u35_acc_put_huff(lzmesh_u35_acc *a, unsigned *pos,
                        unsigned val, unsigned n) {
    uint64_t v = (uint64_t)val;"""
assert src.count(old) == 1, f"diet match {src.count(old)}"
src = src.replace(old, new)

open(sys.argv[2], "w").write(src)
print("DIET patched OK")
