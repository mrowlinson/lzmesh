#!/usr/bin/env python3
"""P17-pack implement S-SPLITSKIP (on top of S-ESC). Asserts anchors."""
import sys

TWIN = """            if (f1mid == 2 && level == 9 && lzmesh_yf_l9cut_on()
                && Cb_new < B
                && toks[i + 1u].mlen <= 3u
                && (size_t)B - (size_t)Cb_new
                    < (size_t)toks[i + 1u].litrun
                && (size_t)B - (size_t)Cb_new
                    >= (size_t)LZMESH_H3_SPLITMIN)
                seacut = 1;"""

TWIN_RE = TWIN + """
            /* P17-PACK S-SPLITSKIP count: YF-twin condition sans f1mid
             * (would-fire under f1=2). Caller skips the f1=2 re-split
             * iff 0 (sole f1=1-vs-2 difference on L9; induction needs
             * identical inputs, i.e. cuts==0 since cuts mutate toks;
             * twin-quiet + cut-free => states identical every iter). */
            if (f1mid == 1 && i + 1u < n_real && level == 9
                && toks[i + 1u].mlen <= 3u && Cb_new < B
                && lzmesh_yf_l9cut_on()
                && (size_t)B - (size_t)Cb_new
                    < (size_t)toks[i + 1u].litrun
                && (size_t)B - (size_t)Cb_new
                    >= (size_t)LZMESH_H3_SPLITMIN)
                yf++;"""

EDITS = [
    ("lzmesh_h3_blk **out, int f1mid) {",
     "lzmesh_h3_blk **out, int f1mid, unsigned *yftwin) {", 1),
    ("    unsigned blk = 0u;",
     "    unsigned blk = 0u;\n    unsigned yf = 0u; /* S-SPLITSKIP count */", 1),
    (TWIN, TWIN_RE, 1),
    ("    goto fail;\ndone:\n    free(cost);",
     "    goto fail;\ndone:\n    if (yftwin != NULL)\n        *yftwin = yf;\n    free(cost);", 1),
    ("        h3n = lzmesh_h3_split(toks, h3nr, h3tr, size, level, &h3b, f1);",
     "        unsigned yftwin0 = 1u; /* S-SPLITSKIP: 1 = unknown/no-skip */\n"
     "        h3n = lzmesh_h3_split(toks, h3nr, h3tr, size, level, &h3b, f1,\n"
     "                             &yftwin0);", 1),
    ("                        size_t p0n2 = lzmesh_h3_split(toks, h3nr, h3tr,\n"
     "                                                     size, level, &p0b2,\n"
     "                                                     2);",
     "                        size_t p0n2;\n"
     "                        if (f1 == 1 && yftwin0 == 0u) {\n"
     "                            /* S-SPLITSKIP: call0 twin-quiet+cut-free\n"
     "                             * => f1=2 re-split provably identical. */\n"
     "                            p0skip = 1;\n"
     "                            p0n2 = h3n;\n"
     "                        } else {\n"
     "                            p0n2 = lzmesh_h3_split(toks, h3nr, h3tr,\n"
     "                                                 size, level, &p0b2,\n"
     "                                                 2, NULL);\n"
     "                        }", 1),
    ("? 2 : 1);", "? 2 : 1, NULL);", 1),
    ("&h3b, 1);", "&h3b, 1, NULL);", 1),
    ("    unsigned yf = 0u; /* S-SPLITSKIP count */",
     "    unsigned yf = 0u; /* S-SPLITSKIP count */\n"
     "    unsigned spcuts = 0u; /* S-SPLITSKIP: arms cuts */", 1),
    ("                toks[i].litrun -= (uint32_t)(cutpos - pos);\n"
     "                litcut = 1;",
     "                toks[i].litrun -= (uint32_t)(cutpos - pos);\n"
     "                litcut = 1;\n                spcuts++;", 1),
    ("    if (yftwin != NULL)\n        *yftwin = yf;\n    free(cost);",
     "    if (yftwin != NULL)\n        *yftwin = yf | spcuts;\n    free(cost);", 1),
]


def main():
    path = sys.argv[1]
    src = open(path).read()
    for anchor, repl, want in EDITS:
        n = src.count(anchor)
        if n != want:
            print(f"ANCHOR-FAIL want={want} got={n}: {anchor[:70]!r}")
            sys.exit(1)
        src = src.replace(anchor, repl)
    open(path, "w").write(src)
    print(f"IMPL2-PATCHED {path} edits={len(EDITS)}")


main()
