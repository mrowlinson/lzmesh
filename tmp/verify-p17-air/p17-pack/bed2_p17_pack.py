#!/usr/bin/env python3
"""P17-pack bed2: clean split per-call timers + sb site split. Bed build only."""
import sys

HDR = '''
/* P17-PACK BED2 (behavior-null; bed build only, never ships). */
#include <time.h>
static unsigned long long bed2_now(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (unsigned long long)ts.tv_sec * 1000000000ULL + (unsigned long long)ts.tv_nsec;
}
static int bed_site;
static unsigned bed_nc;
static int bed_c_site[8];
static int bed_c_f1[8];
static unsigned long long bed_c_ntok[8], bed_c_iters[8], bed_c_ns[8];
static unsigned long long bed_c_h3n[8], bed_c_tfnv[8], bed_c_bfnv[8];
static unsigned long long bed2_t0;
static unsigned long long bed2_fnv(const void *p, size_t n) {
    const unsigned char *b = (const unsigned char *)p;
    unsigned long long h = 1469598103934665603ULL;
    size_t i;
    for (i = 0u; i < n; i++) { h ^= (unsigned long long)b[i]; h *= 1099511628211ULL; }
    return h;
}
static unsigned long long bed_sb_f2, bed_sb_probe, bed_sb_u37;
static unsigned long long bed_sb_g1e, bed_sb_msr, bed_sb_tot;
__attribute__((destructor)) static void bed2_dump(void) {
    unsigned i;
    for (i = 0u; i < bed_nc && i < 8u; i++)
        fprintf(stderr, "BED2-CALL i=%u site=%d f1=%d ntok=%llu iters=%llu ns=%llu h3n=%llu tfnv=%016llx bfnv=%016llx\\n",
                i, bed_c_site[i], bed_c_f1[i], bed_c_ntok[i], bed_c_iters[i],
                bed_c_ns[i], bed_c_h3n[i], bed_c_tfnv[i], bed_c_bfnv[i]);
    fprintf(stderr, "BED2-SB f2=%llu probe=%llu u37=%llu g1e=%llu msr=%llu tot=%llu\\n",
            bed_sb_f2, bed_sb_probe, bed_sb_u37, bed_sb_g1e, bed_sb_msr, bed_sb_tot);
}
'''

EDITS = [
    ("#include <stdio.h>\n", "#include <stdio.h>\n" + HDR, 1),
    # call-site tags (comma-expr, behavior-null)
    ("&h3b, f1);", "&h3b, (bed_site = 1, f1));", 1),
    ("&p0b2,\n                                                     2);",
     "&p0b2,\n                                                     (bed_site = 2, 2));", 1),
    ("&& lzmesh_yf_l9cut_on()) ? 2 : 1);",
     "&& lzmesh_yf_l9cut_on()) ? (bed_site = 3, 2) : (bed_site = 3, 1));", 1),
    ("&h3b, 1);", "&h3b, (bed_site = 4, 1));", 1),
    # split entry: per-call record (FNV before t0, excluded from timer)
    ("if (b == NULL || cost == NULL || esc == NULL)\n        goto fail;",
     "if (b == NULL || cost == NULL || esc == NULL)\n        goto fail;\n"
     "    if (bed_nc < 8u) { bed_c_site[bed_nc] = bed_site; bed_c_f1[bed_nc] = f1mid;"
     " bed_c_ntok[bed_nc] = (unsigned long long)n_real;"
     " bed_c_tfnv[bed_nc] = bed2_fnv(toks, n_real * sizeof *toks); }\n"
     "    bed2_t0 = bed2_now();", 1),
    # iters (no clock)
    ("    S = 1u;\n    for (i = 0u; i < n_real; i++) {",
     "    S = 1u;\n    for (i = 0u; i < n_real; i++) {\n"
     "        if (bed_nc < 8u) bed_c_iters[bed_nc]++;", 1),
    # exits: stop timer, framing FNV (after t1, excluded)
    ("    goto fail;\ndone:\n    free(cost);",
     "    goto fail;\ndone:\n"
     "    if (bed_nc < 8u) { bed_c_ns[bed_nc] = bed2_now() - bed2_t0;"
     " bed_c_h3n[bed_nc] = (unsigned long long)nb;"
     " bed_c_bfnv[bed_nc] = bed2_fnv(b, nb * sizeof *b); bed_nc++; }\n"
     "    free(cost);", 1),
    ("    return nb;\nfail:",
     "    return nb;\nfail:\n"
     "    if (bed_nc < 8u) { bed_c_ns[bed_nc] = bed2_now() - bed2_t0;"
     " bed_c_h3n[bed_nc] = 0u; bed_nc++; }", 1),
    # sb sites
    ("    if (d <= 8u)\n        return 0u;",
     "    bed_sb_tot++; if (d <= 8u) { return 0u; }", 1),
    ("    for (t = 0u; t < ntok; t++) {\n        if (!toks[t].is_new)\n"
     "            continue;\n        bitc[slot % 8u] += lzmesh_u3_sb_of(toks[t].dist);",
     "    for (t = 0u; t < ntok; t++) {\n        if (!toks[t].is_new)\n"
     "            continue;\n        bed_sb_f2++;\n        bitc[slot % 8u] += lzmesh_u3_sb_of(toks[t].dist);", 1),
    ("        for (t = start; t < end; t++) {\n            if (!toks[t].is_new)\n"
     "                continue;\n            bitc[slot % 8u] += lzmesh_u3_sb_of(toks[t].dist);",
     "        for (t = start; t < end; t++) {\n            if (!toks[t].is_new)\n"
     "                continue;\n            bed_sb_probe++;\n"
     "            bitc[slot % 8u] += lzmesh_u3_sb_of(toks[t].dist);", 1),
    ("        for (t = 0u; t < ntok; t++) {\n            if (!toks[t].is_new)\n"
     "                continue;\n            bitc[slot % 8u] += lzmesh_u3_sb_of(toks[t].dist);",
     "        for (t = 0u; t < ntok; t++) {\n            if (!toks[t].is_new)\n"
     "                continue;\n            bed_sb_u37++;\n"
     "            bitc[slot % 8u] += lzmesh_u3_sb_of(toks[t].dist);", 1),
    ("        for (t = 0u; t < ntok; t++) {\n            unsigned sb;\n            if (!toks[t].is_new)\n                continue;\n            sb = lzmesh_u3_sb_of(toks[t].dist);",
     "        for (t = 0u; t < ntok; t++) {\n            unsigned sb;\n            if (!toks[t].is_new)\n                continue;\n            bed_sb_g1e++;\n            sb = lzmesh_u3_sb_of(toks[t].dist);", 1),
    ("        for (t = start; t < end; t++) {\n            unsigned sb;\n            if (!toks[t].is_new)\n                continue;\n            sb = lzmesh_u3_sb_of(toks[t].dist);",
     "        for (t = start; t < end; t++) {\n            unsigned sb;\n            if (!toks[t].is_new)\n                continue;\n            bed_sb_msr++;\n            sb = lzmesh_u3_sb_of(toks[t].dist);", 1),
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
    print(f"BED2-PATCHED {path} edits={len(EDITS)}")


main()
