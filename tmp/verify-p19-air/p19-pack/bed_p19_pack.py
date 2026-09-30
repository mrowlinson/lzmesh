#!/usr/bin/env python3
"""P19-pack count beds: B-TOKS0 (toks0 lazy-backup dirty rates + timers) +
B-ESCREFILL (esc/cost fill re-bed vs spanhoist tree).
Usage: bed_p19_pack.py <lzmesh_enc.c>  (patches in place; asserts anchors).
Behavior-null: counters + field-compares + stderr destructor dump only.
Bed build never ships. Base: 332615fa (string anchors, not line numbers).
"""
import sys

HDR = '''
/* P19-PACK BED (counts+timers; behavior-null; bed build only, never ships). */
#include <time.h>
static unsigned long long bed_now(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (unsigned long long)ts.tv_sec * 1000000000ULL + (unsigned long long)ts.tv_nsec;
}
static int bed_tokdiff(const lzmesh_u37_tok *a, const lzmesh_u37_tok *b, size_t n) {
    size_t k; int d = 0;
    for (k = 0u; k < n; k++)
        if (a[k].litrun != b[k].litrun || a[k].mlen != b[k].mlen
            || a[k].dist != b[k].dist || a[k].is_new != b[k].is_new
            || a[k].slot != b[k].slot) d++;
    return d;
}
static unsigned long long bed_f1[4], bed_bkbytes, bed_bkns, bed_bk_t0;
static unsigned long long bed_h3n1, bed_h3nm, bed_fx, bed_reparse;
static unsigned long long bed_conv, bed_nonconv, bed_sp1dirty, bed_sp1clean;
static unsigned long long bed_predirty, bed_preclean, bed_ntokchg;
static unsigned long long bed_rs_fs, bed_rs_fsb, bed_rs_rb, bed_rs_rbb;
static unsigned long long bed_rs_rbnoop, bed_rs_sg, bed_rs_sgb, bed_rs_sgnoop;
static unsigned long long bed_rb_bad, bed_rb_ok, bed_h3need;
static unsigned long long bed_ef_calls, bed_ef_nsum, bed_ef_ns, bed_ef_t0;
static unsigned long long bed_sp_calls[12];
__attribute__((destructor)) static void bed_p19_dump(void) {
    fprintf(stderr, "BED-P19 f1=%llu,%llu,%llu,%llu bkB=%llu bkns=%llu"
            " h3n1=%llu h3nm=%llu fx=%llu reparse=%llu conv=%llu nonconv=%llu"
            " sp1d=%llu sp1c=%llu pred=%llu prec=%llu ntchg=%llu"
            " fs=%llu/%lluB rb=%llu/%lluB/noop=%llu sg=%llu/%lluB/noop=%llu"
            " rbBad=%llu rbOk=%llu h3need=%llu"
            " ef=%llu/nsum=%llu/ns=%llu"
            " spc=%llu,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%llu\\n",
            bed_f1[0], bed_f1[1], bed_f1[2], bed_f1[3], bed_bkbytes, bed_bkns,
            bed_h3n1, bed_h3nm, bed_fx, bed_reparse, bed_conv, bed_nonconv,
            bed_sp1dirty, bed_sp1clean, bed_predirty, bed_preclean,
            bed_ntokchg, bed_rs_fs, bed_rs_fsb, bed_rs_rb, bed_rs_rbb,
            bed_rs_rbnoop, bed_rs_sg, bed_rs_sgb, bed_rs_sgnoop,
            bed_rb_bad, bed_rb_ok, bed_h3need, bed_ef_calls, bed_ef_nsum,
            bed_ef_ns, bed_sp_calls[0], bed_sp_calls[1], bed_sp_calls[2],
            bed_sp_calls[3], bed_sp_calls[4], bed_sp_calls[5], bed_sp_calls[6],
            bed_sp_calls[7], bed_sp_calls[8], bed_sp_calls[9],
            bed_sp_calls[10], bed_sp_calls[11]);
}
'''

EDITS = [
    # 0. HDR after tok typedef
    ('''} lzmesh_u37_tok;
''', '''} lzmesh_u37_tok;
''' + HDR, 1),
    # 1. split-call census at h3_split entry
    ('''    size_t cap = 16u, nb = 0u, i;
''', '''    size_t cap = 16u, nb = 0u, i;
    { int bli = level == 9 ? 3 : (level == 5 ? 2 : (level == 1 ? 1 : 0));
      int bfi = f1mid < 0 ? 0 : (f1mid > 2 ? 2 : f1mid);
      bed_sp_calls[bli * 3 + bfi]++; }
''', 1),
    # 2. esc-fill timer around fill loop
    ('''    for (i = 0u; i < n_real; i++) {
        int nw = toks[i].is_new ? 1 : 0;
        esc[i] = lzmesh_h3_tok_esc(toks[i].litrun, toks[i].mlen, nw);
        cost[i] = 1u + esc[i] + toks[i].litrun
            + (nw ? 5u : 0u);
    }
''', '''    bed_ef_t0 = bed_now();
    for (i = 0u; i < n_real; i++) {
        int nw = toks[i].is_new ? 1 : 0;
        esc[i] = lzmesh_h3_tok_esc(toks[i].litrun, toks[i].mlen, nw);
        cost[i] = 1u + esc[i] + toks[i].litrun
            + (nw ? 5u : 0u);
    }
    bed_ef_calls++; bed_ef_nsum += (unsigned long long)n_real;
    bed_ef_ns += bed_now() - bed_ef_t0;
''', 1),
    # 3. backup timer + fire census
    ('''                memcpy(toks0, toks, ntok * sizeof *toks0);
                ntok0 = ntok;
''', '''                bed_bk_t0 = bed_now();
                memcpy(toks0, toks, ntok * sizeof *toks0);
                bed_bkns += bed_now() - bed_bk_t0;
                { int bli = level == 9 ? 3 : (level == 5 ? 2 : (level == 1 ? 1 : 0));
                  bed_f1[bli]++;
                  bed_bkbytes += (unsigned long long)ntok * sizeof *toks0; }
                ntok0 = ntok;
''', 1),
    # 4. pass-1 split dirty check
    ('''        h3n = lzmesh_h3_split(toks, h3nr, h3tr, size, level, &h3b, f1,
                             &yftwin0);
''', '''        h3n = lzmesh_h3_split(toks, h3nr, h3tr, size, level, &h3b, f1,
                             &yftwin0);
        if (toks0 != NULL) {
            if (bed_tokdiff(toks, toks0, ntok0) == 0) bed_sp1clean++;
            else bed_sp1dirty++;
        }
''', 1),
    # 5. fixpoint entry census
    ('''        if (f1 && h3n > 1u) {
''', '''        if (h3n == 1u) bed_h3n1++; else bed_h3nm++;
        if (f1 && h3n > 1u) {
            bed_fx++;
''', 1),
    # 6. re-parse count
    ('''                    nn = lzmesh_u37_parse(src, size, head, prev, big,
''', '''                    bed_reparse++;
                    nn = lzmesh_u37_parse(src, size, head, prev, big,
''', 1),
    # 7. pre-restore dirty check + conv census + fail-safe bytes
    ('''            if (!conv) {
                ntok = ntok0;
                memcpy(toks, toks0, ntok0 * sizeof *toks);
''', '''            if (toks0 != NULL) {
                if (ntok != ntok0) bed_ntokchg++;
                if (bed_tokdiff(toks, toks0,
                        ntok < ntok0 ? ntok : ntok0) == 0
                    && ntok == ntok0) bed_preclean++;
                else bed_predirty++;
            }
            if (conv) bed_conv++; else bed_nonconv++;
            if (!conv) {
                ntok = ntok0;
                memcpy(toks, toks0, ntok0 * sizeof *toks);
                bed_rs_fs++;
                bed_rs_fsb += (unsigned long long)ntok0 * sizeof *toks;
''', 1),
    # 8. h3need + rep-bad census
    ('''            if (h3need != 0u) {
''', '''            if (h3need != 0u) bed_h3need++;
            if (h3need != 0u) {
''', 1),
    ('''            if (!h3_rep_bad) {
''', '''            if (h3_rep_bad) bed_rb_bad++; else bed_rb_ok++;
            if (!h3_rep_bad) {
''', 1),
    # 9. rep-bad restore: noop check + bytes
    ('''             * global runs (split may have adjusted in place). */
            if (toks0 != NULL) {
                ntok = ntok0;
                memcpy(toks, toks0, ntok0 * sizeof *toks);
            }
''', '''             * global runs (split may have adjusted in place). */
            if (toks0 != NULL) {
                if (bed_tokdiff(toks, toks0, ntok0) == 0
                    && ntok == ntok0) bed_rs_rbnoop++;
                ntok = ntok0;
                memcpy(toks, toks0, ntok0 * sizeof *toks);
                bed_rs_rb++;
                bed_rs_rbb += (unsigned long long)ntok0 * sizeof *toks;
            }
''', 1),
    # 10. single-block restore: noop check + bytes
    ('''             * for uniformity, then free. */
            if (toks0 != NULL) {
                ntok = ntok0;
                memcpy(toks, toks0, ntok0 * sizeof *toks);
            }
''', '''             * for uniformity, then free. */
            if (toks0 != NULL) {
                if (bed_tokdiff(toks, toks0, ntok0) == 0
                    && ntok == ntok0) bed_rs_sgnoop++;
                ntok = ntok0;
                memcpy(toks, toks0, ntok0 * sizeof *toks);
                bed_rs_sg++;
                bed_rs_sgb += (unsigned long long)ntok0 * sizeof *toks;
            }
''', 1),
]

def main():
    path = sys.argv[1]
    src = open(path).read()
    for i, (find, rep, n) in enumerate(EDITS):
        c = src.count(find)
        assert c == n, f"edit {i}: found {c}x, want {n}x: {find[:70]!r}"
        src = src.replace(find, rep)
    open(path, "w").write(src)
    print(f"BED-P19-PATCH-OK {len(EDITS)} edits")

if __name__ == "__main__":
    main()
