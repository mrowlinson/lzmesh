#!/usr/bin/env python3
"""P17-pack bed2b: YF-twin would-fire per split call (S-SPLITSKIP rate). Bed only."""
import sys

HDR = '''
/* P17-PACK BED2B (behavior-null; bed build only, never ships). */
static int bed_site;
static unsigned bed_nc;
static int bed_c_site[8];
static int bed_c_f1[8];
static unsigned long long bed_c_twin[8], bed_c_cheap[8], bed_c_ntok[8];
__attribute__((destructor)) static void bed2b_dump(void) {
    unsigned i;
    for (i = 0u; i < bed_nc && i < 8u; i++)
        fprintf(stderr, "BED2B-CALL i=%u site=%d f1=%d ntok=%llu cheap=%llu twin=%llu\\n",
                i, bed_c_site[i], bed_c_f1[i], bed_c_ntok[i],
                bed_c_cheap[i], bed_c_twin[i]);
}
'''

TWIN = """            if (f1mid == 2 && level == 9 && lzmesh_yf_l9cut_on()
                && Cb_new < B
                && toks[i + 1u].mlen <= 3u
                && (size_t)B - (size_t)Cb_new
                    < (size_t)toks[i + 1u].litrun
                && (size_t)B - (size_t)Cb_new
                    >= (size_t)LZMESH_H3_SPLITMIN)
                seacut = 1;"""

TWIN_RE = TWIN + """
            if (bed_nc < 8u && toks[i + 1u].mlen <= 3u) {
                bed_c_cheap[bed_nc]++;
                if (level == 9 && lzmesh_yf_l9cut_on()
                    && Cb_new < B
                    && (size_t)B - (size_t)Cb_new
                        < (size_t)toks[i + 1u].litrun
                    && (size_t)B - (size_t)Cb_new
                        >= (size_t)LZMESH_H3_SPLITMIN)
                    bed_c_twin[bed_nc]++;
            }"""

EDITS = [
    ("#include <stdio.h>\n", "#include <stdio.h>\n" + HDR, 1),
    ("&h3b, f1);", "&h3b, (bed_site = 1, f1));", 1),
    ("&p0b2,\n                                                     2);",
     "&p0b2,\n                                                     (bed_site = 2, 2));", 1),
    ("&& lzmesh_yf_l9cut_on()) ? 2 : 1);",
     "&& lzmesh_yf_l9cut_on()) ? (bed_site = 3, 2) : (bed_site = 3, 1));", 1),
    ("&h3b, 1);", "&h3b, (bed_site = 4, 1));", 1),
    ("if (b == NULL || cost == NULL || esc == NULL)\n        goto fail;",
     "if (b == NULL || cost == NULL || esc == NULL)\n        goto fail;\n"
     "    if (bed_nc < 8u) { bed_c_site[bed_nc] = bed_site; bed_c_f1[bed_nc] = f1mid;"
     " bed_c_ntok[bed_nc] = (unsigned long long)n_real; }", 1),
    ("    goto fail;\ndone:\n    free(cost);",
     "    goto fail;\ndone:\n    if (bed_nc < 8u) bed_nc++;\n    free(cost);", 1),
    ("    return nb;\nfail:",
     "    return nb;\nfail:\n    if (bed_nc < 8u) bed_nc++;", 1),
    (TWIN, TWIN_RE, 1),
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
    print(f"BED2B-PATCHED {path} edits={len(EDITS)}")


main()
