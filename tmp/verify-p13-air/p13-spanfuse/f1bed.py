#!/usr/bin/env python3
"""P13-SPANFUSE F1 bed: patch a COPY of base lzmesh_enc.c with co-fire census.

Counts, per i5_catchup (L9/L5 path): span h2 big-stores, win2 big-stores,
and co-fires (win2 re-stores same slot+value span wrote this catchup).
Pure counters; stdout must stay byte-identical to base (bedrun.sh diffs).

Usage: f1bed.py <port-dir>   (patches <port-dir>/src/lzmesh_enc.c in place)
"""
import sys

P = sys.argv[1] + "/src/lzmesh_enc.c"
src = open(P).read()

G = r'''
/* P13-SPANFUSE F1 bed (bed-only, LZMESH_SPANBED=1). */
static int spanbed_on = -1;
static unsigned spanbed_cur = 0;
static unsigned long spanbed_ncu = 0, spanbed_sw = 0;
static unsigned long spanbed_ww = 0, spanbed_co = 0;
static uint32_t *spanbed_gen = NULL;
static void spanbed_dump(void) {
    fprintf(stderr, "SPANBED ncu=%lu spanw=%lu win2w=%lu cofire=%lu\n",
            spanbed_ncu, spanbed_sw, spanbed_ww, spanbed_co);
}
#define SPANBED_BEGIN() do { \
    if (spanbed_on < 0) { \
        const char *e = getenv("LZMESH_SPANBED"); \
        spanbed_on = (e != NULL && atoi(e) != 0); \
        if (spanbed_on) { \
            spanbed_gen = (uint32_t *)calloc(1u << 21, 4u); \
            atexit(spanbed_dump); \
        } \
    } \
    if (spanbed_on) { \
        if (++spanbed_cur == 0u) { \
            memset(spanbed_gen, 0, (size_t)(1u << 21) * 4u); \
            spanbed_cur = 1u; \
        } \
        spanbed_ncu++; \
    } \
} while (0)
#define SPANBED_W(s) do { \
    if (spanbed_on > 0 && hb <= 21u && spanbed_gen != NULL) { \
        spanbed_gen[(s)] = spanbed_cur; spanbed_sw++; \
    } \
} while (0)
#define SPANBED_C(s, i, big) do { \
    if (spanbed_on > 0) spanbed_ww++; \
    if (spanbed_on > 0 && hb <= 21u && spanbed_gen != NULL \
        && spanbed_gen[(s)] == spanbed_cur && (big)[(s)] == (uint32_t)(i)) \
        spanbed_co++; \
} while (0)

static void lzmesh_i5_span(uint32_t *big, uint32_t *small,'''

A1 = 'static void lzmesh_i5_span(uint32_t *big, uint32_t *small,'
assert src.count(A1) == 1, src.count(A1)
src = src.replace(A1, G)

A2 = '''            if (md->ho_trh)
                lzmesh_i5_tr(s, i, "span");
            big[s] = (uint32_t)i;'''
assert src.count(A2) == 1, src.count(A2)
src = src.replace(A2, A2.replace('big[s] = (uint32_t)i;',
                                 'SPANBED_W(s); big[s] = (uint32_t)i;'))

A3 = '''                if (md->ho_trh)
                    lzmesh_i5_tr(s, i, "win2");
                big[s] = (uint32_t)i;'''
assert src.count(A3) == 1, src.count(A3)
src = src.replace(A3, A3.replace('big[s] = (uint32_t)i;',
                                 'SPANBED_C(s, i, big); big[s] = (uint32_t)i;'))

A4 = '''    for (i = span_lo; i < end; i++) {
        if (level == 1) {
            lzmesh_s2_mx_link(head, prev, src, size, i, hb); /* S2 */'''
assert src.count(A4) == 1, src.count(A4)
src = src.replace(A4, '    SPANBED_BEGIN();\n' + A4)

open(P, "w").write(src)
print("f1bed: 4/4 patches applied")
