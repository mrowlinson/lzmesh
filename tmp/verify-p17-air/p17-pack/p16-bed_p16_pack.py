#!/usr/bin/env python3
"""P16-pack count beds (B1/B2/B3): g1/s3/rank/acc_put/alleq census + table-reuse.
Usage: bed_p16_pack.py <lzmesh_enc.c>  (patches in place; asserts anchors).
Behavior-null: counters + stderr destructor dump only. Bed build never ships.
"""
import sys

HDR = '''
/* P16-PACK BED (counts only; behavior-null; bed build only, never ships). */
static unsigned long long bed_g1_calls, bed_g1_nsum, bed_g1_nbig;
static unsigned long long bed_s3_calls, bed_s3_fail, bed_qq_iter;
static unsigned long long bed_rank_calls;
static unsigned long long bed_acc_calls, bed_acc_bits, bed_acc_n0;
static unsigned long long bed_acc_n32, bed_acc_flush;
static unsigned long long bed_alleq_scans, bed_alleq_iters, bed_alleq_eq;
static unsigned long long bed_alleq_exitpos;
static unsigned long long bed_g1h_prev, bed_g1h_consec, bed_g1h_ncalls;
static unsigned long long bed_g1h_distinct[64];
static unsigned bed_g1h_ndistinct;
static unsigned bed_g1_lastn;
static unsigned long long bed_fnv(const void *p, size_t n,
                                  unsigned long long h) {
    const unsigned char *b = (const unsigned char *)p;
    size_t i;
    for (i = 0u; i < n; i++) {
        h ^= (unsigned long long)b[i];
        h *= 1099511628211ULL;
    }
    return h;
}
static void bed_g1hash(const void *vp); /* def pre-g1_build (needs type) */
__attribute__((destructor)) static void bed_p16_dump(void) {
    fprintf(stderr, "BED g1=%llu/%llu/big=%llu s3=%llu/%llu qq=%llu"
            " rank=%llu acc=%llu/%llu/n0=%llu/n32=%llu/fl=%llu"
            " alq=%llu/%llu/eq=%llu/exit=%llu gh=%llu/consec=%llu/nd=%u\\n",
            bed_g1_calls, bed_g1_nsum, bed_g1_nbig, bed_s3_calls,
            bed_s3_fail, bed_qq_iter, bed_rank_calls, bed_acc_calls,
            bed_acc_bits, bed_acc_n0, bed_acc_n32, bed_acc_flush,
            bed_alleq_scans, bed_alleq_iters, bed_alleq_eq,
            bed_alleq_exitpos, bed_g1h_ncalls, bed_g1h_consec,
            bed_g1h_ndistinct);
}
'''

G1DEF = '''
static void bed_g1hash(const void *vp) {
    const lzmesh_g1_huff *h = (const lzmesh_g1_huff *)vp;
    unsigned long long x = 1469598103934665603ULL;
    unsigned i, found = 0u;
    x = bed_fnv(h->lens, sizeof h->lens, x);
    x = bed_fnv(h->codes, sizeof h->codes, x);
    x = bed_fnv(h->mlens, sizeof h->mlens, x);
    x = bed_fnv(h->mcodes, sizeof h->mcodes, x);
    for (i = 0u; i < h->used; i++)
        x = bed_fnv(&h->vals[i], 1u, x);
    x = bed_fnv(&h->used, sizeof h->used, x);
    x = bed_fnv(&h->bm, sizeof h->bm, x);
    bed_g1h_ncalls++;
    fprintf(stderr, "GH seq=%llu n=%u h=%016llx\\n", bed_g1h_ncalls, bed_g1_lastn, x);
    if (bed_g1h_ncalls > 1u && x == bed_g1h_prev)
        bed_g1h_consec++;
    bed_g1h_prev = x;
    for (i = 0u; i < bed_g1h_ndistinct; i++)
        if (bed_g1h_distinct[i] == x) {
            found = 1u;
            break;
        }
    if (!found && bed_g1h_ndistinct < 64u)
        bed_g1h_distinct[bed_g1h_ndistinct++] = x;
}
'''

EDITS = [
    # (anchor, replacement, expected_count)
    ("#include <stdio.h>\n", "#include <stdio.h>\n" + HDR, 1),
    ("static int lzmesh_g1_build(const uint8_t *s, size_t n,",
     G1DEF + "static int lzmesh_g1_build(const uint8_t *s, size_t n,", 1),
    ("if (s == NULL || h == NULL || n == 0u || n > 65535u)\n        return 0;",
     "if (s == NULL || h == NULL || n == 0u || n > 65535u)\n        return 0;\n"
     "    bed_g1_calls++; bed_g1_nsum += (unsigned long long)n;"
     " bed_g1_lastn = (unsigned)n; if (n > 1024u) bed_g1_nbig++;", 1),
    ("if (lzmesh_s3_huff(qfreq, 256u, h->lens) == 0\n"
     "                && lzmesh_pack1_solve(qfreq, 256u, 10u, h->lens) == 0u)\n"
     "                return 0;",
     "{ int bed_r0; bed_s3_calls++;"
     " bed_r0 = lzmesh_s3_huff(qfreq, 256u, h->lens);"
     " if (bed_r0 != 0) { } else { bed_s3_fail++;"
     " if (lzmesh_pack1_solve(qfreq, 256u, 10u, h->lens) == 0u)"
     " return 0; } }", 1),
    ("if (qq > (1u << 24))\n                return 0;\n            qq <<= 1;",
     "if (qq > (1u << 24))\n                return 0;\n"
     "            qq <<= 1; bed_qq_iter++;", 1),
    ("h->data_bits = dbits;\n    h->pack_bits = pbits;\n    return 1;",
     "h->data_bits = dbits;\n    h->pack_bits = pbits;\n"
     "    bed_g1hash(h);\n    return 1;", 1),
    ("static void lzmesh_u35_rank_assign(const uint32_t *freq, uint8_t *lens) {\n"
     "    unsigned cnt[11];",
     "static void lzmesh_u35_rank_assign(const uint32_t *freq, uint8_t *lens) {\n"
     "    bed_rank_calls++;\n    unsigned cnt[11];", 1),
    ("static void lzmesh_u35_acc_put(lzmesh_u35_acc *a, unsigned *pos,\n"
     "                               unsigned val, unsigned n) {\n    uint64_t v;",
     "static void lzmesh_u35_acc_put(lzmesh_u35_acc *a, unsigned *pos,\n"
     "                               unsigned val, unsigned n) {\n    uint64_t v;\n"
     "    bed_acc_calls++; bed_acc_bits += (unsigned long long)n;"
     " if (n == 0u) bed_acc_n0++; if (n == 32u) bed_acc_n32++;", 1),
    ("if (a->nbits >= 32u) {",
     "if (a->nbits >= 32u) {\n        bed_acc_flush++;", 1),
    ("int alleq = 1;\n        mode[s] = 0u;",
     "int alleq = 1;\n        bed_alleq_scans++;\n        mode[s] = 0u;", 2),
    ("for (i = 1u; i < n; i++) {\n            if (sp[i] != sp[0]) {\n"
     "                alleq = 0;\n                break;\n            }\n        }",
     "for (i = 1u; i < n; i++) {\n            bed_alleq_iters++;\n"
     "            if (sp[i] != sp[0]) {\n                alleq = 0;\n"
     "                bed_alleq_exitpos += (unsigned long long)i;\n"
     "                break;\n            }\n        }", 2),
    ("if (alleq) {\n            mode[s] = 1u;",
     "if (alleq) {\n            bed_alleq_eq++;\n            mode[s] = 1u;", 2),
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
    print(f"BED-PATCHED {path} edits={len(EDITS)}")


main()
