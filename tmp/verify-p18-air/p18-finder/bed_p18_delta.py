#!/usr/bin/env python3
"""B-L9DELTA bed patch (p18-finder): counters-only, zero behavior change.

Injects static counters + atexit dump (env BED_DELTA=1) into a COPY of
port/src/lzmesh_enc.c. No timers: per-call timer overhead exceeds block
cost at O(n) call frequency (flood/direct fire per skip-walk/pos);
volumes route, sample ranges attribute time (TRIAGE range rule).

Usage: bed_p18_delta.py <src/lzmesh_enc.c>   (patches in place; copy first)
Gates: patch applies (every anchor x1) + 0 build warnings +
       bed==base IDENT bytes (12/12 smoke) before any verdict.
"""
import sys

HDR = r'''
/* === B-L9DELTA bed (p18-finder; bed-only, counters, no behavior change) === */
static unsigned long long B_parse9, B_parse5;
static unsigned long long B_flood_it, B_flood_calls, B_flood_h1st;
static unsigned long long B_span_it, B_span_h1st;
static unsigned long long B_win_it, B_win_st;
static unsigned long long B_sb_it, B_sb_calls, B_sb_h1st;
static unsigned long long B_direct, B_direct_h1st;
static unsigned long long B_t4peek, B_t4skip, B_t4take, B_t4ent;
static unsigned long long B_walks, B_step1, B_stepsum;
static unsigned long long B_lazy;
static unsigned long long B_best, B_rep_tot, B_slot_tot;
static unsigned long long B_n1rep, B_n1slot, B_n2rep9, B_n2rep5;
static unsigned long long B_h1t, B_h1win, B_h1veto;
static unsigned long long B_h2t, B_h2win, B_h2veto;
static unsigned long long B_h3t, B_h3win, B_h3veto, B_h3decl;
static unsigned long long B_w9walk, B_w9win, B_w9veto;
static void bdelta_dump(void) {
    if (getenv("BED_DELTA") == NULL)
        return;
#define BPR(n) fprintf(stderr, "BDELTA %s=%llu\n", #n, (unsigned long long)B_##n)
    BPR(parse9); BPR(parse5);
    BPR(flood_it); BPR(flood_calls); BPR(flood_h1st);
    BPR(span_it); BPR(span_h1st);
    BPR(win_it); BPR(win_st);
    BPR(sb_it); BPR(sb_calls); BPR(sb_h1st);
    BPR(direct); BPR(direct_h1st);
    BPR(t4peek); BPR(t4skip); BPR(t4take); BPR(t4ent);
    BPR(walks); BPR(step1); BPR(stepsum);
    BPR(lazy);
    BPR(best); BPR(rep_tot); BPR(slot_tot);
    BPR(n1rep); BPR(n1slot); BPR(n2rep9); BPR(n2rep5);
    BPR(h1t); BPR(h1win); BPR(h1veto);
    BPR(h2t); BPR(h2win); BPR(h2veto);
    BPR(h3t); BPR(h3win); BPR(h3veto); BPR(h3decl);
    BPR(w9walk); BPR(w9win); BPR(w9veto);
#undef BPR
}
__attribute__((constructor)) static void bdelta_reg(void) {
    atexit(bdelta_dump);
}
/* === end B-L9DELTA === */
'''

# (anchor, replacement); anchor must occur exactly once.
P = [
 # 0. header before rep_best (first instrumented function)
 ("static int lzmesh_u37_rep_best(const uint8_t *src, size_t size, size_t pos,",
  HDR + "\nstatic int lzmesh_u37_rep_best(const uint8_t *src, size_t size, size_t pos,"),
 # 1. slot_best entry total
 ("const unsigned char *ywin) {\n    uint32_t q;",
  "const unsigned char *ywin) {\n    B_slot_tot++;\n    uint32_t q;"),
 # 2. rep_best entry total
 ("                               int relax) {\n    unsigned j;",
  "                               int relax) {\n    B_rep_tot++;\n    unsigned j;"),
 # 3. h1 test (head_eq-open-brace disambiguates slot_best from i4_tier mirror)
 ("    if (pos + 7u <= size) {\n        q = big[lzmesh_u2_h1(p11_fused ? (p11_w8 & 0xFFFFFFFFFFFFFFull)\n                                       : lzmesh_u2_load_n(src + pos, 7u),\n                             hb)];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 7u)) {",
  "    if (pos + 7u <= size) {\n        B_h1t++;\n        q = big[lzmesh_u2_h1(p11_fused ? (p11_w8 & 0xFFFFFFFFFFFFFFull)\n                                       : lzmesh_u2_load_n(src + pos, 7u),\n                             hb)];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 7u)) {"),
 # 4. h1 veto (strict return-0)
 ("            if (ln < 7u || !lzmesh_u37_loss_ok(ln, dist, 0))\n                return 0; /* strict: winner fail = miss */",
  "            if (ln < 7u || !lzmesh_u37_loss_ok(ln, dist, 0)) {\n                B_h1veto++;\n                return 0; /* strict: winner fail = miss */\n            }"),
 # 5. h1 win
 ("            *blen = ln;\n            *bdist = dist;\n            return 1;\n        }\n    }\n    if (pos + 5u <= size) {",
  "            B_h1win++;\n            *blen = ln;\n            *bdist = dist;\n            return 1;\n        }\n    }\n    if (pos + 5u <= size) {"),
 # 6. h2 test (as patch 3)
 ("    if (pos + 5u <= size) {\n        q = big[lzmesh_u2_h2(p11_fused ? (p11_w8 & 0xFFFFFFFFFFull)\n                                       : lzmesh_u2_load_n(src + pos, 5u),\n                             hb)];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 5u)) {",
  "    if (pos + 5u <= size) {\n        B_h2t++;\n        q = big[lzmesh_u2_h2(p11_fused ? (p11_w8 & 0xFFFFFFFFFFull)\n                                       : lzmesh_u2_load_n(src + pos, 5u),\n                             hb)];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 5u)) {"),
 # 7. h2 veto
 ("            if (ln < 5u || !lzmesh_u37_loss_ok(ln, dist, 0))\n                return 0; /* strict: winner fail = miss */",
  "            if (ln < 5u || !lzmesh_u37_loss_ok(ln, dist, 0)) {\n                B_h2veto++;\n                return 0; /* strict: winner fail = miss */\n            }"),
 # 8. h2 win
 ("            *blen = ln;\n            *bdist = dist;\n            return 1;\n        }\n    }\n    if (pos + 3u <= size) {",
  "            B_h2win++;\n            *blen = ln;\n            *bdist = dist;\n            return 1;\n        }\n    }\n    if (pos + 3u <= size) {"),
 # 9. h3 test (small[s] read)
 ("        q = small[s];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 3u)) {",
  "        B_h3t++;\n        q = small[s];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos\n            && lzmesh_u2_head_eq(src + pos, src + q, 3u)) {"),
 # 10. h3 main veto (youngest q)
 ("                                            3u);\n            if (ln < 3u || !lzmesh_u37_loss_ok(ln, dist, 0))\n                return 0;",
  "                                            3u);\n            if (ln < 3u || !lzmesh_u37_loss_ok(ln, dist, 0)) {\n                B_h3veto++;\n                return 0;\n            }"),
 # 11. h3 YF decline
 ("                /* never-touched S: decline (fall to walk/dump/miss). */",
  "                B_h3decl++;\n                /* never-touched S: decline (fall to walk/dump/miss). */"),
 # 12. h3 main win
 ("                *blen = ln;\n                *bdist = dist;\n                return 1;\n            }\n        }\n        /* W9: youngest present",
  "                B_h3win++;\n                *blen = ln;\n                *bdist = dist;\n                return 1;\n            }\n        }\n        /* W9: youngest present"),
 # 13. W9 walk entry
 ("            uint32_t c = sprev[q];\n            size_t steps = 0u;",
  "            B_w9walk++;\n            uint32_t c = sprev[q];\n            size_t steps = 0u;"),
 # 14. W9 veto
 ("                                                   (size_t)c, 3u);\n                    if (ln < 3u || !lzmesh_u37_loss_ok(ln, dist, 0))\n                        return 0;",
  "                                                   (size_t)c, 3u);\n                    if (ln < 3u || !lzmesh_u37_loss_ok(ln, dist, 0)) {\n                        B_w9veto++;\n                        return 0;\n                    }"),
 # 15. W9 win
 ("                    *blen = ln;\n                    *bdist = dist;\n                    if (lzmesh_w9_taketrace_on())",
  "                    B_w9win++;\n                    *blen = ln;\n                    *bdist = dist;\n                    if (lzmesh_w9_taketrace_on())"),
 # 16. cur query (u37_best, single caller)
 ("    unsigned nrep = (level == 1) ? 1u : 3u;",
  "    B_best++;\n    unsigned nrep = (level == 1) ? 1u : 3u;"),
 # 17. n1 rep
 ("            r0have = lzmesh_u37_rep_best(src, size, pos + 1u, recent, 1u,",
  "            B_n1rep++;\n            r0have = lzmesh_u37_rep_best(src, size, pos + 1u, recent, 1u,"),
 # 18. n1 slot (braceless else: open brace; closer 18b below)
 ("            else\n                hhave = lzmesh_u37_slot_best(src, size, pos + 1u, big,",
  "            else {\n                B_n1slot++;\n                hhave = lzmesh_u37_slot_best(src, size, pos + 1u, big,"),
 # 18b. n1 slot closer
 ("                                             qlink, level, i5v,\n                                             i5md.ycon, i5md.ywin);",
  "                                             qlink, level, i5v,\n                                             i5md.ycon, i5md.ywin);\n            }"),
 # 19. n2 rep L9 (outer-if entry; inner call unconditional there)
 ("            if (level == 9 && lzmesh_m4_on() && !chal_win) {",
  "            if (level == 9 && lzmesh_m4_on() && !chal_win) {\n                B_n2rep9++;"),
 # 20. n2 rep L5 (outer-if entry; inner call unconditional there)
 ("            if (level == 5 && !chal_win) {",
  "            if (level == 5 && !chal_win) {\n                B_n2rep5++;"),
 # 21. lazy runs
 ("            && lzmesh_u3_lazy_on(level) && !j4_hit) {",
  "            && lzmesh_u3_lazy_on(level) && !j4_hit) {\n            B_lazy++;"),
 # 22. parse entry per level
 ("    size_t pos = 1u, ntok = 0u, ins = 1u;",
  "    if (level == 9) B_parse9++; else if (level == 5) B_parse5++;\n    size_t pos = 1u, ntok = 0u, ins = 1u;"),
 # 23. skip-walk step (after clamp, at litrun commit)
 ("            litrun += (uint32_t)step;",
  "            B_walks++; B_stepsum += (unsigned long long)step; if (step == 1u) B_step1++;\n            litrun += (uint32_t)step;"),
 # 24. flood call
 ("                if (ins > i5_fup)\n                    i5_fup = lzmesh_i5_flood(big, small, src, size,",
  "                if (ins > i5_fup) {\n                    B_flood_calls++;\n                    i5_fup = lzmesh_i5_flood(big, small, src, size,"),
 # 25. flood iters
 ("    for (i = fup; i < ins; i++) {",
  "    for (i = fup; i < ins; i++) {\n        B_flood_it++;"),
 # 26. flood h1 store
 ('                    lzmesh_i5_tr(s, i, "flood1");\n                big[s] = (uint32_t)i;',
  '                    lzmesh_i5_tr(s, i, "flood1");\n                B_flood_h1st++;\n                big[s] = (uint32_t)i;'),
 # 27. span-loop iters (i5 arm)
 ("    for (i = span_lo; i < end; i++) {\n        if (level == 1) {\n            lzmesh_s2_mx_link(head, prev, src, size, i, hb); /* S2 */\n        } else {\n            lzmesh_i5_span(",
  "    for (i = span_lo; i < end; i++) {\n        B_span_it++;\n        if (level == 1) {\n            lzmesh_s2_mx_link(head, prev, src, size, i, hb); /* S2 */\n        } else {\n            lzmesh_i5_span("),
 # 28. span h1 store
 ("                big[s1] = (uint32_t)i;",
  "                B_span_h1st++;\n                big[s1] = (uint32_t)i;"),
 # 29. window-walk iters (i5 arm, win2 tail disambiguates)
 ("    for (i = m; i > ins;) {\n        --i;\n        if (vis[i])\n            nextv = i;\n        else if (nextv - i <= (size_t)(w - 1u)) {\n            if (level == 1) {\n                lzmesh_s2_mx_link(head, prev, src, size, i, hb); /* S2 */\n            } else if (i + 5u <= size) {",
  "    for (i = m; i > ins;) {\n        B_win_it++;\n        --i;\n        if (vis[i])\n            nextv = i;\n        else if (nextv - i <= (size_t)(w - 1u)) {\n            if (level == 1) {\n                lzmesh_s2_mx_link(head, prev, src, size, i, hb); /* S2 */\n            } else if (i + 5u <= size) {"),
 # 30. window h2 store
 ('                    lzmesh_i5_tr(s, i, "win2");\n                big[s] = (uint32_t)i;',
  '                    lzmesh_i5_tr(s, i, "win2");\n                B_win_st++;\n                big[s] = (uint32_t)i;'),
 # 31. skipback call
 ("                if (step > 1u)\n                    lzmesh_i5_skipback(big, src, size, pos + 1u,",
  "                if (step > 1u) {\n                    B_sb_calls++;\n                    lzmesh_i5_skipback(big, src, size, pos + 1u,"),
 # 32. skipback iters
 ("    for (i = lo; i < hi; i++) {",
  "    for (i = lo; i < hi; i++) {\n        B_sb_it++;"),
 # 33. skipback h1 store
 ('                lzmesh_i5_tr(s, i, "skip1");\n            big[s] = (uint32_t)i;',
  '                lzmesh_i5_tr(s, i, "skip1");\n            B_sb_h1st++;\n            big[s] = (uint32_t)i;'),
 # 34. direct calls
 ("    if (pos + 3u <= size) {\n        uint32_t s3 = lzmesh_u2_h3(",
  "    B_direct++;\n    if (pos + 3u <= size) {\n        uint32_t s3 = lzmesh_u2_h3("),
 # 35. direct h1 store
 ("        big[s1] = (uint32_t)pos;",
  "        B_direct_h1st++;\n        big[s1] = (uint32_t)pos;"),
 # 36. T4 drain entries
 ("    size_t k;\n    lzmesh_t4_in_drain = 1;",
  "    size_t k;\n    B_t4ent += (unsigned long long)q->n;\n    lzmesh_t4_in_drain = 1;"),
 # 37. T4 peek site
 ("                && lzmesh_t4_peekdrain_on())\n                lzmesh_t4_drain(head, prev, big, small, vis, src,",
  "                && lzmesh_t4_peekdrain_on()) {\n                B_t4peek++;\n                lzmesh_t4_drain(head, prev, big, small, vis, src,"),
 # 38. T4 skip site
 ("            if (level == 9 && lzmesh_t4_lag_on())\n                lzmesh_t4_drain(head, prev, big, small, vis, src,",
  "            if (level == 9 && lzmesh_t4_lag_on()) {\n                B_t4skip++;\n                lzmesh_t4_drain(head, prev, big, small, vis, src,"),
 # 39. T4 take site (braceless if: open brace; closer 39b below)
 ("                if (!cis_rep)\n                    lzmesh_t4_drain(head, prev, big, small, vis, src,",
  "                if (!cis_rep) {\n                    B_t4take++;\n                    lzmesh_t4_drain(head, prev, big, small, vis, src,"),
 # 39b. T4 take closer (36sp cont, distinct from peek/skip 32sp)
 ("                                    &t4q);",
  "                                    &t4q);\n                }"),
]

# closers for braces opened in 24/31/37/38: each opens "if (...) {"
# followed by the single call statement ending "i5m, i5ts);" / "&t4q);".
# Close them by anchoring the full call tails.
CLOSE = [
 # 24. flood call tail
 ("""                    i5_fup = lzmesh_i5_flood(big, small, src, size,
                                             i5_fup, ins, hb, &i5md,
                                             i5m, i5ts);""",
  """                    i5_fup = lzmesh_i5_flood(big, small, src, size,
                                             i5_fup, ins, hb, &i5md,
                                             i5m, i5ts);
                }"""),
 # 31. skipback call tail
 ("""                    lzmesh_i5_skipback(big, src, size, pos + 1u,
                                       pos + step, hb, &i5md);""",
  """                    lzmesh_i5_skipback(big, src, size, pos + 1u,
                                       pos + step, hb, &i5md);
                }"""),
 # 37/38. t4_drain call tail (2 sites share it; close both)
 ("""lzmesh_t4_drain(head, prev, big, small, vis, src,
                                size, hb, level, i5v, i5m, &i5md,
                                &t4q);""",
  """lzmesh_t4_drain(head, prev, big, small, vis, src,
                                size, hb, level, i5v, i5m, &i5md,
                                &t4q);
                }""", 2),
]


def main():
    path = sys.argv[1]
    src = open(path).read()
    for i, (a, b) in enumerate(P):
        n = src.count(a)
        assert n == 1, f"patch {i}: anchor x{n}\n{a[:120]}"
        src = src.replace(a, b, 1)
    for j, item in enumerate(CLOSE):
        a, b = item[0], item[1]
        want = item[2] if len(item) > 2 else 1
        n = src.count(a)
        assert n == want, f"close {j}: anchor x{n} want x{want}\n{a[:120]}"
        src = src.replace(a, b)
    open(path, "w").write(src)
    print(f"B-L9DELTA patched {len(P)}+{len(CLOSE)} sites OK")


if __name__ == "__main__":
    main()
