#!/usr/bin/env python3
"""mk_emit.py — enc_tip.c -> enc_emit.c (R20 emit-side census).

Function-entry counters + arg volumes on the build-side family.
Read-only probes; bytes-neutral; recon gates EXACT.
Usage: mk_emit.py <enc_tip.c> <enc_emit.c>
"""
import sys

SRC, DST = sys.argv[1], sys.argv[2]
lines = open(SRC).read().split("\n")

GLOBALS = r'''
/* R20-EMIT (memo emit-side census; read-only, bytes-neutral). */
static unsigned long long r20_e_radix, r20_e_radix_n;
static unsigned long long r20_e_msort, r20_e_msort_n;
static unsigned long long r20_e_rassign;
static unsigned long long r20_e_g1, r20_e_g1_n;
static unsigned long long r20_e_hord, r20_e_hord_n;
static unsigned long long r20_e_split, r20_e_split_n;
static unsigned long long r20_e_probe, r20_e_probe_span;
static unsigned long long r20_e_meas, r20_e_meas_li, r20_e_meas_ti;
static unsigned long long r20_e_emit, r20_e_emit_li, r20_e_emit_ti;
static unsigned long long r20_e_multi, r20_e_multi_nb;
static __attribute__((destructor)) void r20_ereport(void) {
    fprintf(stderr, "R20EMIT radix=%llu n=%llu\n", r20_e_radix, r20_e_radix_n);
    fprintf(stderr, "R20EMIT msort=%llu n=%llu\n", r20_e_msort, r20_e_msort_n);
    fprintf(stderr, "R20EMIT rassign=%llu\n", r20_e_rassign);
    fprintf(stderr, "R20EMIT g1=%llu n=%llu\n", r20_e_g1, r20_e_g1_n);
    fprintf(stderr, "R20EMIT hord=%llu n=%llu\n", r20_e_hord, r20_e_hord_n);
    fprintf(stderr, "R20EMIT split=%llu n=%llu\n", r20_e_split, r20_e_split_n);
    fprintf(stderr, "R20EMIT probe=%llu span=%llu\n", r20_e_probe, r20_e_probe_span);
    fprintf(stderr, "R20EMIT meas=%llu li=%llu ti=%llu\n", r20_e_meas, r20_e_meas_li, r20_e_meas_ti);
    fprintf(stderr, "R20EMIT emit=%llu li=%llu ti=%llu\n", r20_e_emit, r20_e_emit_li, r20_e_emit_ti);
    fprintf(stderr, "R20EMIT multi=%llu nb=%llu\n", r20_e_multi, r20_e_multi_nb);
}
'''

# (unique def-head anchor, counter stmts using in-scope params)
TARGETS = [
    ("static void lzmesh_u35_radix_idx(", "r20_e_radix++; r20_e_radix_n += n;"),
    ("static void lzmesh_u35_rank_msort(", "r20_e_msort++; r20_e_msort_n += n;"),
    ("static void lzmesh_u35_rank_assign(", "r20_e_rassign++;"),
    ("static int lzmesh_g1_build(", "r20_e_g1++; r20_e_g1_n += n;"),
    ("static int lzmesh_s3_huff_ord(", "r20_e_hord++; r20_e_hord_n += nsym;"),
    ("static size_t lzmesh_h3_split(", "r20_e_split++; r20_e_split_n += n_real;"),
    ("static int lzmesh_h3_probe(", "r20_e_probe++; r20_e_probe_span += (end - start);"),
    ("static size_t p16_huf_measure(", "r20_e_meas++; r20_e_meas_li += li; r20_e_meas_ti += ti;"),
    ("static size_t p16_huf_emit(", "r20_e_emit++; r20_e_emit_li += li; r20_e_emit_ti += ti;"),
    ("static size_t lzmesh_h3_multi(", "r20_e_multi++; r20_e_multi_nb += nblocks;"),
]

out = []
i = 0
done = set()
glued = False
while i < len(lines):
    ln = lines[i]
    if not glued and ln == "#define LZMESH_U2_EMPTY 0xFFFFFFFFu":
        out.append(ln)
        out.append(GLOBALS)
        glued = True
        i += 1
        continue
    hit = None
    for anc, stmt in TARGETS:
        if anc in ln and anc not in done:
            hit = (anc, stmt)
            break
    out.append(ln)
    i += 1
    if hit:
        anc, stmt = hit
        # copy through the opening brace of the body, then insert counter
        while i < len(lines) and "{" not in lines[i]:
            out.append(lines[i])
            i += 1
        assert i < len(lines), "no body brace for " + anc
        out.append(lines[i])  # the { line
        i += 1
        out.append("    " + stmt + " /* R20-EMIT */")
        done.add(anc)
assert glued, "globals anchor missing"
assert len(done) == len(TARGETS), "missed: %s" % (set(a for a, _ in TARGETS) - done)
open(DST, "w").write("\n".join(out))
print("emit patched OK (%d sites)" % len(done))
