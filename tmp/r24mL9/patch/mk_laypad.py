import sys
# mk_laypad.py (R24: R23 verbatim + retag): layout-perturb variant (insert used-never-called dummy early,
# shifting code layout of all following functions; output-neutral by construction)
src = open(sys.argv[1]).read()
anchor = '#include "lzmesh.h"\n'
assert src.count(anchor) == 1, f"anchor {src.count(anchor)}"
pad = anchor + """/* R24-LAYPAD: layout-perturb dummy (used => emitted, never called).
 * Shifts addresses of all following functions; output-neutral by
 * construction (no caller, volatile sink). Pre-ship gate vehicle. */
__attribute__((used)) static void lzmesh_r24_laypad(void) {
    volatile unsigned long s = 1469598103934665603UL;
    int i;
    for (i = 0; i < 128; i++)
        s = (s ^ (unsigned long)(i * 1099511628211UL)) * 16777619UL;
    (void)s;
}
"""
open(sys.argv[2], "w").write(src.replace(anchor, pad))
print("LAYPAD patched OK")
