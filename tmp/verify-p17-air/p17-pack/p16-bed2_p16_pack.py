#!/usr/bin/env python3
"""P16-pack bed2 (T2 mask/lastL): mask-redundant violations + n/use/lens stats.
Usage: bed2_p16_pack.py <lzmesh_enc.c> (patches in place; asserts anchors).
Behavior-null: counters + stderr dump only. Bed build never ships.
"""
import sys

HDR = '''
/* P16-PACK BED2 (T2; counts only; behavior-null; bed build only). */
static unsigned long long bed2_acc_calls, bed2_mask_viol, bed2_n0, bed2_n32;
static unsigned bed2_nmax;
static unsigned long long bed2_strn_puts;
static unsigned bed2_used_min, bed2_lens_max, bed2_mlens_max;
static int bed2_first = 1;
__attribute__((destructor)) static void bed2_p16_dump(void) {
    fprintf(stderr, "BED2 acc=%llu/mviol=%llu/n0=%llu/n32=%llu/nmax=%u"
            " strn=%llu usedmin=%u lensmax=%u mlensmax=%u\\n",
            bed2_acc_calls, bed2_mask_viol, bed2_n0, bed2_n32, bed2_nmax,
            bed2_strn_puts, bed2_used_min, bed2_lens_max, bed2_mlens_max);
}
'''

EDITS = [
    ("#include <stdio.h>\n", "#include <stdio.h>\n" + HDR, 1),
    # acc_put probe: count + mask-violation (n in 1..31, val has upper bits)
    ("static void lzmesh_u35_acc_put(lzmesh_u35_acc *a, unsigned *pos,\n"
     "                               unsigned val, unsigned n) {\n    uint64_t v;",
     "static void lzmesh_u35_acc_put(lzmesh_u35_acc *a, unsigned *pos,\n"
     "                               unsigned val, unsigned n) {\n    uint64_t v;\n"
     "    bed2_acc_calls++; if (n == 0u) bed2_n0++; if (n == 32u) bed2_n32++;\n"
     "    if (n > bed2_nmax) bed2_nmax = n;\n"
     "    if (n >= 1u && n <= 31u && (val >> n) != 0u) bed2_mask_viol++;", 1),
    # lastL store count (P1 fused store in g1_emit + h3 emit strn loops)
    ("            lastL[i & 7u] = h[s].lens[sp[i]];",
     "            lastL[i & 7u] = h[s].lens[sp[i]]; bed2_strn_puts++;", 2),
    # g1_build: used/lens/mlens stats (anchor on bed_g1hash call? use h->used)
    # Simpler: hook after canon success in g1 (h->lens/codes ready). Anchor:
    # "h->data_bits = dbits;\n    h->pack_bits = pbits;\n    return 1;" exists in g1_build.
    # But bed1 already patched it (bed_g1hash). Anchor on bed_g1hash line if present,
    # else on original. Try bed1-patched anchor first via fallback.
]

EDITS_FALLBACK = [
    ("    bed_g1hash(h);\n    return 1;",
     "    bed_g1hash(h);\n"
     "    { unsigned _i; if (bed2_first || h->used < bed2_used_min) bed2_used_min = h->used;"
     " bed2_first = 0;"
     " for (_i = 0u; _i < 256u; _i++) if (h->lens[_i] > bed2_lens_max) bed2_lens_max = h->lens[_i];"
     " for (_i = 0u; _i < 11u; _i++) if (h->mlens[_i] > bed2_mlens_max) bed2_mlens_max = h->mlens[_i]; }\n"
     "    return 1;", 1),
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
    done = False
    for anchor, repl, want in EDITS_FALLBACK:
        n = src.count(anchor)
        if n == want:
            src = src.replace(anchor, repl)
            done = True
    if not done:
        # try unbedded anchor
        anchor = "h->data_bits = dbits;\n    h->pack_bits = pbits;\n    return 1;"
        repl = ("h->data_bits = dbits;\n    h->pack_bits = pbits;\n"
                "    { unsigned _i; if (bed2_first || h->used < bed2_used_min) bed2_used_min = h->used;"
                " bed2_first = 0;"
                " for (_i = 0u; _i < 256u; _i++) if (h->lens[_i] > bed2_lens_max) bed2_lens_max = h->lens[_i];"
                " for (_i = 0u; _i < 11u; _i++) if (h->mlens[_i] > bed2_mlens_max) bed2_mlens_max = h->mlens[_i]; }\n"
                "    return 1;")
        n = src.count(anchor)
        if n != 1:
            print(f"ANCHOR-FAIL g1stats want=1 got={n}")
            sys.exit(1)
        src = src.replace(anchor, repl)
    open(path, "w").write(src)
    print(f"BED2-PATCHED {path}")


main()
