#!/usr/bin/env python3
# mk_j4bed.py: scratch J4 tail-distribution bed (counts only, NEVER committed
# as a vehicle). Instruments the L14084 J4 site with a level-split j4back
# histogram + destructor TSV dump. COUNT-IDENT verified against pristine.
import sys

SRC = "lzmesh_enc.c"
DST = "lzmesh_enc_j4bed.c"

ANCHOR = "            uint32_t j4back = lzmesh_u3_backext(src, pos, cdist);\n"
PATCH = ANCHOR + (
    "            { extern unsigned long long j4_hist[2][8];\n"
    "              int _lv = (level == 9) ? 0 : 1;\n"
    "              int _b = j4back == 0u ? 0 : j4back == 1u ? 1 : j4back == 2u ? 2 :\n"
    "                       j4back <= 7u ? 3 : j4back <= 15u ? 4 : j4back <= 63u ? 5 :\n"
    "                       j4back <= 255u ? 6 : 7;\n"
    "              j4_hist[_lv][_b]++; }\n"
)
TAIL = """
/* J4BED counters (scratch only). */
unsigned long long j4_hist[2][8];
__attribute__((destructor)) static void j4_hist_dump(void) {
    const char *p = getenv("J4_HIST_OUT");
    FILE *f = fopen(p ? p : "j4hist.tsv", "w");
    int i, b;
    if (!f) return;
    for (i = 0; i < 2; i++) {
        for (b = 0; b < 8; b++)
            fprintf(f, "%s\\tbin%d\\t%llu\\n", i == 0 ? "L9" : "Lx", b,
                    j4_hist[i][b]);
    }
    fclose(f);
}
"""


def main():
    src = open(SRC).read()
    assert src.count(ANCHOR) == 1, "J4 anchor not unique"
    out = src.replace(ANCHOR, PATCH)
    assert "j4_hist[_lv][_b]++" in out
    out = out + TAIL
    open(DST, "w").write(out)
    print("J4BED-WROTE", DST)


if __name__ == "__main__":
    sys.exit(main())
