#!/usr/bin/env python3
# mkcount9.py -- generate tip instrumented enc_count9.c (r9-mix1 L1 census).
# Copy-only; port/ untouched. Byte-gate: count9 out == port_cli out.
import sys

SRC = "port/src/lzmesh_enc.c"
DST = "tmp/r9mix1/enc_count9.c"

HDR = '''
#include <stdio.h>
/* Q9 L1 census (copy-only). L1-gated counters + dispatch arms. */
static unsigned long long Q9_ENC=0;
static unsigned long long Q9_A12=0,Q9_A18=0,Q9_A19=0,Q9_A38=0,Q9_A21=0,Q9_A23=0;
static unsigned long long Q9_A27=0,Q9_A29=0,Q9_A30=0,Q9_A32=0,Q9_A33=0,Q9_AT5=0;
static unsigned long long Q9_AT19=0,Q9_AM6=0,Q9_AM=0,Q9_A35=0,Q9_AREST=0;
static unsigned long long Q9_W6MISS=0,Q9_W6HIT=0;
static unsigned long long Q9_F6CALLS=0,Q9_F6HIT=0,Q9_F6FULL=0,Q9_F6HITJ=0,Q9_F6SLOTS=0,Q9_F6N=0;
static unsigned long long Q9_J4CALL=0,Q9_J4HIT=0;
static unsigned long long Q9_TAKES=0,Q9_REPTK=0,Q9_STORED=0;
static unsigned long long Q9_H3S=0,Q9_H3P=0;
void q9_reset(void) {
    Q9_ENC=0;Q9_A12=0;Q9_A18=0;Q9_A19=0;Q9_A38=0;Q9_A21=0;Q9_A23=0;
    Q9_A27=0;Q9_A29=0;Q9_A30=0;Q9_A32=0;Q9_A33=0;Q9_AT5=0;
    Q9_AT19=0;Q9_AM6=0;Q9_AM=0;Q9_A35=0;Q9_AREST=0;
    Q9_W6MISS=0;Q9_W6HIT=0;
    Q9_F6CALLS=0;Q9_F6HIT=0;Q9_F6FULL=0;Q9_F6HITJ=0;Q9_F6SLOTS=0;Q9_F6N=0;
    Q9_J4CALL=0;Q9_J4HIT=0;Q9_TAKES=0;Q9_REPTK=0;Q9_STORED=0;
    Q9_H3S=0;Q9_H3P=0;
}
void q9_dump(const char *label) {
    printf("Q9 %s enc=%llu a12=%llu a18=%llu a19=%llu a38=%llu a21=%llu a23=%llu a27=%llu a29=%llu a30=%llu a32=%llu a33=%llu at5=%llu at19=%llu am6=%llu am=%llu a35=%llu arest=%llu\\n",label,
        Q9_ENC,Q9_A12,Q9_A18,Q9_A19,Q9_A38,Q9_A21,Q9_A23,Q9_A27,Q9_A29,Q9_A30,Q9_A32,Q9_A33,Q9_AT5,Q9_AT19,Q9_AM6,Q9_AM,Q9_A35,Q9_AREST);
    printf("Q9 %s w6miss=%llu w6hit=%llu f6calls=%llu f6hit=%llu f6full=%llu f6hitj=%llu f6slots=%llu f6n=%llu\\n",label,
        Q9_W6MISS,Q9_W6HIT,Q9_F6CALLS,Q9_F6HIT,Q9_F6FULL,Q9_F6HITJ,Q9_F6SLOTS,Q9_F6N);
    printf("Q9 %s j4call=%llu j4hit=%llu takes=%llu reptk=%llu stored=%llu h3s=%llu h3p=%llu\\n",label,
        Q9_J4CALL,Q9_J4HIT,Q9_TAKES,Q9_REPTK,Q9_STORED,Q9_H3S,Q9_H3P);
}
'''

EDITS = []
REPS = []
def ins(anchor, add, after=True):
    EDITS.append((anchor, add, after))
def rep(anchor, replacement):
    REPS.append((anchor, replacement))

ARMS = [("case P11_U12:", "Q9_A12++;"), ("case P11_U18:", "Q9_A18++;"),
        ("case P11_U19:", "Q9_A19++;"), ("case P11_U38:", "Q9_A38++;"),
        ("case P11_U21:", "Q9_A21++;"), ("case P11_U23:", "Q9_A23++;"),
        ("case P11_U27:", "Q9_A27++;"), ("case P11_U29:", "Q9_A29++;"),
        ("case P11_U30:", "Q9_A30++;"), ("case P11_U32:", "Q9_A32++;"),
        ("case P11_U33:", "Q9_A33++;"), ("case P11_U37_TRY5:", "Q9_AT5++;"),
        ("case P11_U37_TRY19:", "Q9_AT19++;"), ("case P11_U35M6:", "Q9_AM6++;"),
        ("case P11_U35M:", "Q9_AM++;"), ("case P11_U35:", "Q9_A35++;"),
        ("case P11_U36M0:", "Q9_AREST++;"), ("case P11_U36_0:", "Q9_AREST++;"),
        ("case P11_U36_TRY:", "Q9_AREST++;"), ("case P11_U36M_TRY:", "Q9_AREST++;"),
        ("case P11_U16_0:", "Q9_AREST++;"), ("case P11_U10_0:", "Q9_AREST++;"),
        ("case P11_U9RUN:", "Q9_AREST++;")]
for anchor, code in ARMS:
    ins(anchor, "\n                " + code)

ins("        int arm = lzmesh_p11_arm(src, src_size, level);",
    "\n        if (level == 1) Q9_ENC++;")

rep("""        if (lzmesh_u35m6_want(src, size, level))
            return P11_U35M6;""",
    """        if (lzmesh_u35m6_want(src, size, level))
            { Q9_W6HIT++; return P11_U35M6; }
        else if (level == 1) Q9_W6MISS++;""")

ins("static int lzmesh_h6_has_fresh6(const uint8_t *s, size_t n) {",
    "\n    Q9_F6CALLS++; Q9_F6N += (unsigned long long)n;")
ins("    slots = (size_t)1u << hb;",
    "\n    Q9_F6SLOTS += (unsigned long long)slots;")
rep("""        if (lzmesh_h6_query(t, mask, s, j)) {
            free(t);
            return 1;
        }""",
    """        if (lzmesh_h6_query(t, mask, s, j)) {
            Q9_F6HIT++; Q9_F6HITJ += (unsigned long long)j;
            free(t);
            return 1;
        }""")
rep("""        lzmesh_h6_insert(t, mask, s, j);
    }
    free(t);
    return 0;
}""",
    """        lzmesh_h6_insert(t, mask, s, j);
    }
    Q9_F6FULL++;
    free(t);
    return 0;
}""")

ins("            uint32_t j4back = lzmesh_u3_backext(src, pos, cdist);",
    "\n            if (level == 1) Q9_J4CALL++;")
ins("                j4_hit = 1; /* extended: skip lazy, take now */",
    "\n                if (level == 1) Q9_J4HIT++;")

ins("            toks[ntok].litrun = globrun; /* F1: global run (tiling) */",
    "\n            if (level == 1) Q9_TAKES++;")
ins("""            ntok++;
            if (rep) {
                if (level == 1)
                    recent[0] = cdist; /* 1-deep: rep0 only */""",
    "\n                if (level == 1) Q9_REPTK++;")

ins("""    if (level == 1) { /* S4: once-bitmap (calloc fail declines) */
        stored = (unsigned char *)calloc(size > 0u ? size : 1u, 1u);""",
    "\n        Q9_STORED += (unsigned long long)(size > 0u ? size : 1u);")

ins("static size_t lzmesh_h3_split(", "\n    Q9_H3S++;", after=False)
ins("static int lzmesh_h3_probe(const uint8_t *src,", "\n    Q9_H3P++;", after=False)

def main():
    t = open(SRC).read()
    # header prepend (anchor-free) — but after=False on defs needs care:
    # handle prepend-typed edits first via placeholder
    for anchor, add, after in EDITS:
        n = t.count(anchor)
        if n != 1:
            print("ANCHOR x%d: %r" % (n, anchor[:80]))
            sys.exit(1)
        # prepend-before-def: anchor is 'static ...(' — insert counter as
        # first body stmt instead: find the opening brace line after anchor
        if not after:
            idx = t.index(anchor)
            brace = t.index(") {", idx)
            ins_pos = brace + len(") {")
            t = t[:ins_pos] + add + t[ins_pos:]
        else:
            t = t.replace(anchor, anchor + add)
    for anchor, replacement in REPS:
        n = t.count(anchor)
        if n != 1:
            print("REP-ANCHOR x%d: %r" % (n, anchor[:80]))
            sys.exit(1)
        t = t.replace(anchor, replacement)
    t = HDR + "\n" + t
    open(DST, "w").write(t)
    print("wrote %s (%d edits+%d reps)" % (DST, len(EDITS), len(REPS)))

if __name__ == "__main__":
    main()
