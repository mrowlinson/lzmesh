#!/usr/bin/env python3
"""mk_emit2.py — enc_tip.c -> enc_emit2.c (R20 table-build family prices).

Entry counters on u35_lengths/u35_tryq/s3_huff/pack1_solve + rassign
outcome split (null/unsolved/n2/full). Read-only; recon gates EXACT.
Usage: mk_emit2.py <enc_tip.c> <enc_emit2.c>
"""
import sys

SRC, DST = sys.argv[1], sys.argv[2]
s = open(SRC).read()

GLOBALS = r'''
/* R20-EMIT2 (memo table-build prices; read-only, bytes-neutral). */
static unsigned long long r20_t_lengths, r20_t_lengths_n;
static unsigned long long r20_t_tryq, r20_t_tryq_n;
static unsigned long long r20_t_s3huff, r20_t_s3huff_n;
static unsigned long long r20_t_p1solve, r20_t_p1solve_n;
static unsigned long long r20_t_ra_null, r20_t_ra_uns, r20_t_ra_n2, r20_t_ra_full;
static __attribute__((destructor)) void r20_treport(void) {
    fprintf(stderr, "R20TBL lengths=%llu n=%llu\n", r20_t_lengths, r20_t_lengths_n);
    fprintf(stderr, "R20TBL tryq=%llu n=%llu\n", r20_t_tryq, r20_t_tryq_n);
    fprintf(stderr, "R20TBL s3huff=%llu n=%llu\n", r20_t_s3huff, r20_t_s3huff_n);
    fprintf(stderr, "R20TBL p1solve=%llu n=%llu\n", r20_t_p1solve, r20_t_p1solve_n);
    fprintf(stderr, "R20TBL ra_null=%llu ra_uns=%llu ra_n2=%llu ra_full=%llu\n",
        r20_t_ra_null, r20_t_ra_uns, r20_t_ra_n2, r20_t_ra_full);
}
'''

s = s.replace("#define LZMESH_U2_EMPTY 0xFFFFFFFFu\n",
              "#define LZMESH_U2_EMPTY 0xFFFFFFFFu\n" + GLOBALS, 1)

ENTRY = [
    ("static int lzmesh_u35_lengths(const uint8_t *s, size_t n,",
     "r20_t_lengths++; r20_t_lengths_n += (unsigned long long)n;"),
    ("static int lzmesh_u35_tryq(const uint8_t *s, size_t n,",
     "r20_t_tryq++; r20_t_tryq_n += (unsigned long long)n;"),
    ("static int lzmesh_s3_huff(const uint32_t *freq, unsigned nsym,\n    uint8_t *lens)\n{",
     "r20_t_s3huff++; r20_t_s3huff_n += nsym;"),
]
for anc, stmt in ENTRY:
    n = s.count(anc)
    assert n >= 1, anc
    # patch every def (s3_huff has 2 #if-variant defs, one compiled)
    parts = s.split(anc)
    out = [parts[0]]
    for p in parts[1:]:
        if anc.endswith("{"):
            out.append(anc + "\n    " + stmt + " /* R20-TBL */" + p)
        else:
            j = p.index("{")
            out.append(anc + p[:j+1] + "\n    " + stmt + " /* R20-TBL */" + p[j+1:])
    s = "".join(out)

# pack1_solve: find def head first
import re
m = re.findall(r"static \w+ lzmesh_pack1_solve\([^;]*?\)\s*\{", s)
assert len(m) == 1, m
s = s.replace(m[0], m[0] + "\n    r20_t_p1solve++; /* R20-TBL */", 1)

# rassign outcome split: instrument each return + full-run point
A_NULL = ("    if (freq == NULL || lens == NULL)\n        return;\n")
assert s.count(A_NULL) == 1
s = s.replace(A_NULL, "    if (freq == NULL || lens == NULL) {\n        r20_t_ra_null++; return; }\n", 1)
A_UN1 = "            if (lens[i] == 0u || lens[i] > 10u)\n                return; /* unsolved: leave untouched */"
assert s.count(A_UN1) == 1
s = s.replace(A_UN1, "            if (lens[i] == 0u || lens[i] > 10u) {\n                r20_t_ra_uns++; return; }", 1)
A_UN2 = "        } else if (lens[i] != 0u) {\n            return; /* not a solved table: leave untouched */\n        }"
assert s.count(A_UN2) == 1
s = s.replace(A_UN2, "        } else if (lens[i] != 0u) {\n            r20_t_ra_uns++; return;\n        }", 1)
A_N2 = "    if (n < 2u)\n        return;\n    { /* P13-RANK"
assert s.count(A_N2) == 1
s = s.replace(A_N2, "    if (n < 2u) {\n        r20_t_ra_n2++; return; }\n    { /* P13-RANK", 1)
A_FULL = "    { /* P13-RANK: msort == insertion output (total order, unique). */"
assert s.count(A_FULL) == 1
s = s.replace(A_FULL, "    r20_t_ra_full++;\n" + A_FULL, 1)

open(DST, "w").write(s)
print("emit2 patched OK")
