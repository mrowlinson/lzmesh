#!/usr/bin/env python3
"""mk_decleg.py: decode-leg exposure counters into dec-d1.c scratch copy.

Line-anchored (file pinned md5 5a147a81d4df9269f52e652981dd5776); every anchor
text-verified, inserts applied bottom-up. Adds DLEG_* counters + destructor
dump to stderr. Usage: mk_decleg.py <dec-d1.c> <out.c>
"""
import sys

HDR = """#include <stdio.h>
static unsigned long DLEG_fast_tok, DLEG_gen_tok, DLEG_eq_tok;
static unsigned long DLEG_lit0, DLEG_litshort, DLEG_litesc;
static unsigned long DLEG_rep, DLEG_new, DLEG_sb_hist[32];
static unsigned long DLEG_sfx_hit, DLEG_sfx_callout;
static unsigned long DLEG_mlshort, DLEG_mlesc;
static unsigned long DLEG_mc0, DLEG_mc3, DLEG_mc8, DLEG_mc16, DLEG_mcbig,
    DLEG_mcov;
__attribute__((destructor)) static void dleg_dump(void) {
    unsigned i;
    fprintf(stderr, "DLEG tok=%lu/%lu/%lu lit0=%lu short=%lu esc=%lu "
        "rep=%lu new=%lu sfxhit=%lu sfxcall=%lu mlshort=%lu mlesc=%lu "
        "mc0=%lu mc3=%lu mc8=%lu mc16=%lu mcbig=%lu mcov=%lu\\n",
        DLEG_fast_tok, DLEG_gen_tok, DLEG_eq_tok, DLEG_lit0,
        DLEG_litshort, DLEG_litesc, DLEG_rep, DLEG_new,
        DLEG_sfx_hit, DLEG_sfx_callout, DLEG_mlshort, DLEG_mlesc,
        DLEG_mc0, DLEG_mc3, DLEG_mc8, DLEG_mc16, DLEG_mcbig, DLEG_mcov);
    fprintf(stderr, "DLEGSB");
    for (i = 0u; i < 32u; i++)
        fprintf(stderr, " %u=%lu", i, DLEG_sb_hist[i]);
    fprintf(stderr, "\\n");
}
"""

# (lineno, must_contain, insert_after_text)
PATCHES = [
    (3057, "len_f = (uint32_t)t & (uint32_t)7;",
     "        DLEG_gen_tok++;"),
    (2967, "}",
     "            if (take == (size_t)0) DLEG_mc0++;\n"
     "            else if ((size_t)d >= take) {\n"
     "                if (take <= (size_t)3) DLEG_mc3++;\n"
     "                else if (take <= (size_t)8) DLEG_mc8++;\n"
     "                else if (take <= (size_t)16) DLEG_mc16++;\n"
     "                else DLEG_mcbig++;\n"
     "            } else DLEG_mcov++;"),
    (2950, "lok = lz_u3_match_len(",
     "                DLEG_mlesc++;"),
    (2947, "mlen = ml_short + (uint32_t)2;",
     "                DLEG_mlshort++;"),
    (2918, "} else {",
     "                        DLEG_sfx_callout++;"),
    (2912, "uint64_t w64 = lz_u3_mc_ld64(",
     "                        DLEG_sfx_hit++;"),
    (2892, "slow3 = (uint32_t)dsym & (uint32_t)7;",
     "                DLEG_sb_hist[sb]++;"),
    (2879, "} else {",
     "                DLEG_new++;"),
    (2858, "if (sel <= (uint32_t)3) {",
     "                DLEG_rep++;"),
    (2815, "lok = lz_u3_lit_run(",
     "                    DLEG_litesc++;"),
    (2813, "lok = LZ_U3_OK;",
     "                    DLEG_litshort++;"),
    (2809, "take = (size_t)0;",
     "                DLEG_lit0++;"),
    (2795, "t = tok_p[ti];",
     "            DLEG_fast_tok++;"),
    (2444, "t = tok_p[ti];",
     "        DLEG_eq_tok++;"),
]


def main(src, out):
    with open(src) as f:
        lines = f.readlines()
    for ln, needle, ins in sorted(PATCHES, reverse=True):
        if needle not in lines[ln - 1]:
            raise SystemExit(f"anchor {ln} mismatch: {lines[ln-1]!r}")
        lines.insert(ln, ins + "\n")
    if '#include "lzmesh.h"' not in lines[7]:
        raise SystemExit("hdr anchor mismatch")
    lines.insert(8, HDR)
    with open(out, "w") as f:
        f.writelines(lines)
    print(f"patched {len(PATCHES)} sites + hdr -> {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
