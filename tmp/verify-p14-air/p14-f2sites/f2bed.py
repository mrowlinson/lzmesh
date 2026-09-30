#!/usr/bin/env python3
"""P14-F2SITES F2 bed: patch a COPY of base lzmesh_enc.c with fire census.

Counts, per site: calls/iters + legs fired (3B/5B/7B guards). Pure
counters; stdout must stay byte-identical to base (bedrun.sh diffs).

Usage: f2bed.py <port-dir>   (patches <port-dir>/src/lzmesh_enc.c in place)
"""
import sys

P = sys.argv[1] + "/src/lzmesh_enc.c"
src = open(P).read()

G = r'''
/* P14-F2SITES bed (bed-only, LZMESH_F2BED=1). */
static int f2bed_on = -1;
static unsigned long f2_d_n = 0, f2_d_f3 = 0, f2_d_f5 = 0, f2_d_f7 = 0;
static unsigned long f2_s_n = 0, f2_s_rx = 0, f2_s_f3 = 0, f2_s_f5j = 0;
static unsigned long f2_s_f5 = 0, f2_s_f7 = 0;
static unsigned long f2_f_n = 0, f2_f_f3 = 0, f2_f_f5 = 0, f2_f_f7 = 0;
static unsigned long f2_k_n = 0, f2_k_f5 = 0, f2_k_f7 = 0;
static void f2bed_dump(void) {
    fprintf(stderr, "F2BED d=%lu/%lu/%lu/%lu s=%lu/%lu/%lu/%lu/%lu/%lu "
            "f=%lu/%lu/%lu/%lu k=%lu/%lu/%lu\n",
            f2_d_n, f2_d_f3, f2_d_f5, f2_d_f7,
            f2_s_n, f2_s_rx, f2_s_f3, f2_s_f5j, f2_s_f5, f2_s_f7,
            f2_f_n, f2_f_f3, f2_f_f5, f2_f_f7,
            f2_k_n, f2_k_f5, f2_k_f7);
}
#define F2BED_INIT() do { \
    if (f2bed_on < 0) { \
        const char *e = getenv("LZMESH_F2BED"); \
        f2bed_on = (e != NULL && atoi(e) != 0); \
        if (f2bed_on) \
            atexit(f2bed_dump); \
    } \
} while (0)
#define F2BED_HIT(c) do { if (f2bed_on > 0) { (c)++; } } while (0)

static void lzmesh_i5_direct(uint32_t *big, uint32_t *small,'''

A1 = 'static void lzmesh_i5_direct(uint32_t *big, uint32_t *small,'
assert src.count(A1) == 1, src.count(A1)
src = src.replace(A1, G)

n = 0
def patch(old, new):
    global src, n
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)
    n += 1

# direct entry + legs (s3 name + single-line load_n disambiguate vs C2 p11 sites)
patch("""                             const unsigned char *i5ts) {
    if (pos + 3u <= size) {""",
      """                             const unsigned char *i5ts) {
    F2BED_INIT(); F2BED_HIT(f2_d_n);
    if (pos + 3u <= size) {""")
patch("""    if (pos + 3u <= size) {
        uint32_t s3 = lzmesh_u2_h3(""",
      """    if (pos + 3u <= size) {
        F2BED_HIT(f2_d_f3);
        uint32_t s3 = lzmesh_u2_h3(""")
patch("""    if (pos + 5u <= size) {
        uint32_t s = lzmesh_u2_h2(lzmesh_u2_load_n(src + pos, 5u), hb);""",
      """    if (pos + 5u <= size) {
        F2BED_HIT(f2_d_f5);
        uint32_t s = lzmesh_u2_h2(lzmesh_u2_load_n(src + pos, 5u), hb);""")
patch("""    if (md->h1 && pos + 7u <= size) {
        uint32_t s1 = lzmesh_u2_h1(lzmesh_u2_load_n(src + pos, 7u), hb);""",
      """    if (md->h1 && pos + 7u <= size) {
        F2BED_HIT(f2_d_f7);
        uint32_t s1 = lzmesh_u2_h1(lzmesh_u2_load_n(src + pos, 7u), hb);""")

# span entry + run exit + legs
patch("""                           const lzmesh_i5_mode *md) {
    if (((md->run) & 2) && lzmesh_i5_isrun(src, size, i))""",
      """                           const lzmesh_i5_mode *md) {
    F2BED_INIT(); F2BED_HIT(f2_s_n);
    if (((md->run) & 2) && lzmesh_i5_isrun(src, size, i))""")
patch("""    if (((md->run) & 2) && lzmesh_i5_isrun(src, size, i))
        return;""",
      """    if (((md->run) & 2) && lzmesh_i5_isrun(src, size, i)) {
        F2BED_HIT(f2_s_rx);
        return;
    }""")
patch("""    if (i + 3u <= size) {
        uint32_t s = lzmesh_u2_h3(""",
      """    if (i + 3u <= size) {
        F2BED_HIT(f2_s_f3);
        uint32_t s = lzmesh_u2_h3(""")
patch("""                if (i + 5u <= size)
                    c2 = big[lzmesh_u2_h2(
                        lzmesh_u2_load_n(src + i, 5u), hb)];""",
      """                if (i + 5u <= size) {
                    F2BED_HIT(f2_s_f5j);
                    c2 = big[lzmesh_u2_h2(
                        lzmesh_u2_load_n(src + i, 5u), hb)];
                }""")
patch("""    if (i + 5u <= size) {
        uint32_t s = lzmesh_u2_h2(lzmesh_u2_load_n(src + i, 5u), hb);""",
      """    if (i + 5u <= size) {
        F2BED_HIT(f2_s_f5);
        uint32_t s = lzmesh_u2_h2(lzmesh_u2_load_n(src + i, 5u), hb);""")
patch("""            if (md->h1 && i + 7u <= size) {
                uint32_t s1 =""",
      """            if (md->h1 && i + 7u <= size) {
                F2BED_HIT(f2_s_f7);
                uint32_t s1 =""")

# flood loop + legs (8-space indent; f5 4th line disambiguates vs skipback)
patch("""    for (i = fup; i < ins; i++) {
        if (i + 3u <= size) {""",
      """    for (i = fup; i < ins; i++) {
        F2BED_INIT(); F2BED_HIT(f2_f_n);
        if (i + 3u <= size) {""")
patch("""        if (i + 3u <= size) {
            uint32_t s = lzmesh_u2_h3(""",
      """        if (i + 3u <= size) {
            F2BED_HIT(f2_f_f3);
            uint32_t s = lzmesh_u2_h3(""")
patch("""        if (i + 5u <= size) {
            uint32_t s = lzmesh_u2_h2(lzmesh_u2_load_n(src + i, 5u),
                                      hb);
            if (big[s] != 0u) {""",
      """        if (i + 5u <= size) {
            F2BED_HIT(f2_f_f5);
            uint32_t s = lzmesh_u2_h2(lzmesh_u2_load_n(src + i, 5u),
                                      hb);
            if (big[s] != 0u) {""")
patch("""        if (md->h1 && i + 7u <= size) {
            uint32_t s = lzmesh_u2_h1(lzmesh_u2_load_n(src + i, 7u),""",
      """        if (md->h1 && i + 7u <= size) {
            F2BED_HIT(f2_f_f7);
            uint32_t s = lzmesh_u2_h1(lzmesh_u2_load_n(src + i, 7u),""")

# skipback loop + legs
patch("""    for (i = lo; i < hi; i++) {
        if (i + 5u <= size) {""",
      """    for (i = lo; i < hi; i++) {
        F2BED_INIT(); F2BED_HIT(f2_k_n);
        if (i + 5u <= size) {""")
patch("""        if (i + 5u <= size) {
            uint32_t s = lzmesh_u2_h2(lzmesh_u2_load_n(src + i, 5u),
                                      hb);
            if (md->ho_trh)""",
      """        if (i + 5u <= size) {
            F2BED_HIT(f2_k_f5);
            uint32_t s = lzmesh_u2_h2(lzmesh_u2_load_n(src + i, 5u),
                                      hb);
            if (md->ho_trh)""")
patch("""        if (i + 7u <= size) {
            uint32_t s = lzmesh_u2_h1(lzmesh_u2_load_n(src + i, 7u),""",
      """        if (i + 7u <= size) {
            F2BED_HIT(f2_k_f7);
            uint32_t s = lzmesh_u2_h1(lzmesh_u2_load_n(src + i, 7u),""")

open(P, "w").write(src)
print("f2bed: globals + %d patches applied" % n)
