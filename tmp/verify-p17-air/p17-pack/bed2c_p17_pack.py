#!/usr/bin/env python3
"""P17-pack bed2c: split_nc per-site counters. Bed build only."""
import sys
HDR = '''
/* P17-PACK BED2C (behavior-null; bed build only, never ships). */
static unsigned long long bed_nc_probe, bed_nc_emit, bed_nc_mraw;
static unsigned long long bed_nc_b1, bed_nc_b2;
__attribute__((destructor)) static void bed2c_dump(void) {
    fprintf(stderr, "BED2C-NC probe=%llu emit=%llu mraw=%llu b1=%llu b2=%llu\\n",
            bed_nc_probe, bed_nc_emit, bed_nc_mraw, bed_nc_b1, bed_nc_b2);
}
'''
EDITS = [
    ("#include <stdio.h>\n", "#include <stdio.h>\n" + HDR, 1),
    ("            lzmesh_u4_dist_split_nc(dist, &sb, &low, &suf);",
     "            bed_nc_probe++;\n            lzmesh_u4_dist_split_nc(dist, &sb, &low, &suf);", 1),
    ("            lzmesh_u35_put(dst + bo + startb[kk], &pos[kk], suf, sb);",
     "            bed_nc_emit++;\n            lzmesh_u35_put(dst + bo + startb[kk], &pos[kk], suf, sb);", 1),
    ("                        lzmesh_u4_dist_split_nc(toks[t].dist, &sb, &low,\n                                             &suf);",
     "                        bed_nc_mraw++;\n                        lzmesh_u4_dist_split_nc(toks[t].dist, &sb, &low,\n                                             &suf);", 1),
    ("            tok[ti++] = lzmesh_u7_token_new(lit_f, ms);\n            lzmesh_u4_dist_split_nc(toks[t].dist, &sb, &low, &suf);",
     "            tok[ti++] = lzmesh_u7_token_new(lit_f, ms);\n            bed_nc_b1++;\n            lzmesh_u4_dist_split_nc(toks[t].dist, &sb, &low, &suf);", 1),
    ("            unsigned sb, low, b;\n            uint32_t suf, kk;\n            if (!toks[t].is_new)\n                continue;\n            lzmesh_u4_dist_split_nc(toks[t].dist, &sb, &low, &suf);",
     "            unsigned sb, low, b;\n            uint32_t suf, kk;\n            if (!toks[t].is_new)\n                continue;\n            bed_nc_b2++;\n            lzmesh_u4_dist_split_nc(toks[t].dist, &sb, &low, &suf);", 1),
]
def main():
    path = sys.argv[1]
    src = open(path).read()
    for anchor, repl, want in EDITS:
        n = src.count(anchor)
        if n != want:
            print(f"ANCHOR-FAIL want={want} got={n}: {anchor[:60]!r}")
            sys.exit(1)
        src = src.replace(anchor, repl)
    open(path, "w").write(src)
    print(f"BED2C-PATCHED {path} edits={len(EDITS)}")
main()
