#!/usr/bin/env python3
"""mk_j4.py: J4 tail-histogram + SAT-provisional variants (memo bed, scratch only).

Modes: tail = histogram counters at the J4 call site (level==9) + destructor dump.
       sat  = saturating backext clone (stop-at-2) + L9-dispatch at call site.
Usage: mk_j4.py <tail|sat> <src-enc.c> <out-enc.c>
"""
import sys

CALL = "            uint32_t j4back = lzmesh_u3_backext(src, pos, cdist);\n"
DEF = "uint32_t lzmesh_u3_backext(const uint8_t *s, size_t pos, uint32_t dist) {\n"

TAIL_GLOBALS = """
static unsigned long j4_hist[16];
static unsigned long j4_calls;
__attribute__((destructor)) static void j4_dump(void) {
    unsigned i;
    fprintf(stderr, "J4TAIL calls=%lu", j4_calls);
    for (i = 0u; i < 16u; i++)
        fprintf(stderr, " %u=%lu", i, j4_hist[i]);
    fprintf(stderr, "\\n");
}
"""
TAIL_BUMP = CALL + ("            if (level == 9) { j4_calls++; "
                    "j4_hist[j4back > 15u ? 15u : j4back]++; }\n")

SAT_CLONE = """
/* R27-J4-SAT provisional (memo bed): saturating backext, stop-at-2.
 * Decision-identical for L9 3-class consumer (0/1/>=2). L1/L5 keep stock. */
static uint32_t lzmesh_u3_backext_sat(const uint8_t *s, size_t pos,
                                      uint32_t dist) {
    uint32_t n = 0;
    size_t base;
    if (s == NULL || dist == 0u || (size_t)dist >= pos || pos == 0u)
        return 0u;
    base = pos - (size_t)dist;
    while (n < 2u && n < base && s[pos - 1u - n] == s[base - 1u - n])
        n++;
    return n;
}
"""
SAT_CALL = ("            uint32_t j4back = (level == 9)\n"
            "                ? lzmesh_u3_backext_sat(src, pos, cdist)\n"
            "                : lzmesh_u3_backext(src, pos, cdist);\n")


def main(mode, src, out):
    with open(src) as f:
        text = f.read()
    if text.count(CALL) != 1:
        raise SystemExit(f"call-site count {text.count(CALL)} != 1")
    if text.count(DEF) != 1:
        raise SystemExit("backext def not unique")
    if mode == "tail":
        if "stdio.h" not in text:
            raise SystemExit("no stdio.h for dump")
        text = text.replace(DEF, TAIL_GLOBALS + "\n" + DEF)
        text = text.replace(CALL, TAIL_BUMP)
    elif mode == "sat":
        text = text.replace(DEF, SAT_CLONE + "\n" + DEF)
        text = text.replace(CALL, SAT_CALL)
    else:
        raise SystemExit("mode tail|sat")
    with open(out, "w") as f:
        f.write(text)
    print(f"mode={mode} -> {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
