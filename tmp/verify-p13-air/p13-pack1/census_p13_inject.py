#!/usr/bin/env python3
"""P13-PACK1 census injector (ship-off; scratch builds only, never port/).

Usage: python3 census_p13_inject.py lzmesh_enc.c
Dump: LZMESH_CENSUS=1 stderr counters.
Sites: 0=unknown 1=u35_tryq 2=g1 3=u33-lit 4=u33-meta 5=header-meta.
"""
import sys

HDR_TOP = r'''
/* P13 census (ship-off instrument; behavior-neutral counters). */
static unsigned long long p13_cmp, p13_c0;
static unsigned long long p13_calls, p13_ok, p13_lim10, p13_lim5, p13_limoth;
static unsigned long long p13_n_hist[9], p13_n2, p13_nsum, p13_tiesum;
static unsigned long long p13_solsite[6], p13_lensite[6];
static unsigned long long p13_cmp_base, p13_cmp_lv, p13_lv, p13_lvnsum;
static unsigned long long p13_lastnn, p13_lastn;
static unsigned long long p13_tryq, p13_g1;
static unsigned long long p13_rank, p13_rankn, p13_ranksh;
static unsigned long long p13_s1grow, p13_s2it, p13_s2trip;
static unsigned p13_site;
static void p13_entry(const uint32_t *freq, unsigned nsym, unsigned limit) {
    unsigned n = 0u, i, b;
    p13_calls++;
    if (p13_site <= 5u)
        p13_solsite[p13_site]++;
    if (limit == 10u)
        p13_lim10++;
    else if (limit == 5u)
        p13_lim5++;
    else
        p13_limoth++;
    if (freq != 0)
        for (i = 0u; i < nsym && i < 256u; i++)
            if (freq[i] != 0u)
                n++;
    if (n == 2u)
        p13_n2++;
    b = (n <= 2u) ? 0u : (n <= 4u) ? 1u : (n <= 8u) ? 2u : (n <= 16u) ? 3u : (n <= 32u) ? 4u : (n <= 64u) ? 5u : (n <= 128u) ? 6u : (n <= 256u) ? 7u : 8u;
    p13_n_hist[b]++;
}
__attribute__((destructor)) static void p13_dump(void) {
    const char *e = getenv("LZMESH_CENSUS");
    unsigned i;
    if (e == 0)
        return;
    fprintf(stderr, "P13 calls=%llu ok=%llu lim10=%llu lim5=%llu limoth=%llu\n",
        p13_calls, p13_ok, p13_lim10, p13_lim5, p13_limoth);
    fprintf(stderr, "P13 nbuckets:");
    for (i = 0u; i < 9u; i++)
        fprintf(stderr, " %llu", p13_n_hist[i]);
    fprintf(stderr, "\nP13 n2=%llu nsum=%llu tiesum=%llu\n",
        p13_n2, p13_nsum, p13_tiesum);
    fprintf(stderr, "P13 solsite:");
    for (i = 0u; i < 6u; i++)
        fprintf(stderr, " %llu", p13_solsite[i]);
    fprintf(stderr, "\nP13 lensite:");
    for (i = 0u; i < 6u; i++)
        fprintf(stderr, " %llu", p13_lensite[i]);
    fprintf(stderr, "\nP13 cmp=%llu base=%llu lv=%llu rounds=%llu lvn=%llu lastnn=%llu lastn=%llu\n",
        p13_cmp, p13_cmp_base, p13_cmp_lv, p13_lv, p13_lvnsum,
        p13_lastnn, p13_lastn);
    fprintf(stderr, "P13 tryq=%llu g1=%llu rank=%llu rankn=%llu ranksh=%llu\n",
        p13_tryq, p13_g1, p13_rank, p13_rankn, p13_ranksh);
    fprintf(stderr, "P13 s1grow=%llu s2it=%llu s2trip=%llu\n",
        p13_s1grow, p13_s2it, p13_s2trip);
}
'''

HDR_PM = r'''
/* P13: adjacent-equal weights after base sort (qq-floor tie mass). */
static unsigned long long p13_ties(const struct lzmesh_pack1_pmnode *pool,
    const uint16_t *cur, unsigned n)
{
    unsigned long long t = 0u;
    unsigned i;
    for (i = 0u; i + 1u < n; i++)
        if (pool[cur[i]].w == pool[cur[i + 1u]].w)
            t++;
    return t;
}
'''

def idx_first(lines, sub, start=0):
    for i in range(start, len(lines)):
        if sub in lines[i]:
            return i
    raise AssertionError(f"anchor not found: {sub!r}")

def main():
    path = sys.argv[1]
    with open(path) as f:
        lines = f.readlines()

    def after_first(anchor, payload):
        i = idx_first(lines, anchor)
        lines.insert(i + 1, payload + "\n")

    def before_first(anchor, payload):
        i = idx_first(lines, anchor)
        lines.insert(i, payload + "\n")

    def after_all(anchor, payload):
        idxs = [i for i, l in enumerate(lines) if anchor in l]
        assert idxs, f"anchor not found: {anchor!r}"
        for i in reversed(idxs):
            lines.insert(i + 1, payload + "\n")
        print(f"after_all {anchor!r}: {len(idxs)} sites")

    def func_after(func, inner, payload):
        fi = idx_first(lines, func)
        ii = idx_first(lines, inner, fi)
        lines.insert(ii + 1, payload + "\n")

    # 1. headers
    after_first("#include <stdlib.h>", HDR_TOP)
    after_first("#define LZMESH_PACK1_PM_MAXLIST 512u", HDR_PM)
    # 2. pm_cmp counter (hot; bed-only)
    before_first("if (pool[a].w < pool[b].w)", "    p13_cmp++;")
    # 3. solve entry + ok
    func_after("static unsigned lzmesh_pack1_solve(const uint32_t *freq, unsigned nsym,",
               "unsigned n = 0u;", "    p13_entry(freq, nsym, limit);")
    fi = idx_first(lines, "static unsigned lzmesh_pack1_solve(const uint32_t *freq, unsigned nsym,")
    faili = idx_first(lines, "fail:", fi)
    assert "return 1u;" in lines[faili - 1], lines[faili - 1]
    lines.insert(faili - 1, "    p13_ok++;\n")
    # 4. lengths entries by site
    func_after("unsigned lzmesh_pack1_lengths(const uint32_t *freq, unsigned nsym,",
               "unsigned used = 0u;", "    if (p13_site <= 5u) p13_lensite[p13_site]++;")
    # 5. sort wraps
    before_first("lzmesh_pack1_pm_sort(pool, n, cur, ncur);", "    p13_c0 = p13_cmp;")
    after_first("lzmesh_pack1_pm_sort(pool, n, cur, ncur);",
                "    p13_cmp_base += p13_cmp - p13_c0; p13_tiesum += p13_ties(pool, cur, ncur); p13_nsum += ncur;")
    before_first("lzmesh_pack1_pm_msort(pool, n, nxt, cur, nnxt);", "        p13_c0 = p13_cmp;")
    after_first("lzmesh_pack1_pm_msort(pool, n, nxt, cur, nnxt);",
                "        p13_cmp_lv += p13_cmp - p13_c0; p13_lvnsum += nnxt; p13_lv++; if (lv == limit - 1u) { p13_lastnn += nnxt; p13_lastn += n; }")
    # 6. site setters
    before_first("if (lzmesh_s3_huff(qfreq, 256u, lens) == 0", "            p13_site = 1; p13_tryq++;")
    before_first("if (lzmesh_s3_huff(qfreq, 256u, h->lens) == 0", "            p13_site = 2; p13_g1++;")
    before_first("if (!lzmesh_pack1_lengths(freq, 256u, 10u, lens))", "    p13_site = 3;")
    before_first("if (!lzmesh_pack1_lengths(mfreq, 11u, 5u, mlens))", "    p13_site = 4;")
    before_first("if (lzmesh_pack1_lengths(mfreq, 11u, 5u, mlens) == 0u)", "    p13_site = 5;")
    # 7. rank_assign
    before_first("insertion sort by (freq desc, sym desc)", "    p13_rank++; p13_rankn += n;")
    before_first("order[j] = order[j - 1u];", "            p13_ranksh++;")
    # 8. S1 growth x2
    after_all("size_t nc = cap * 2u + 2u;", "p13_s1grow++;")
    # 9. S2 bound checks x2 (replace if+return pair)
    s2 = [i for i, l in enumerate(lines) if "if (cpos >= off + bs || li >= bufcap)" in l]
    assert len(s2) == 2, f"S2 sites: {len(s2)}"
    for i in reversed(s2):
        assert lines[i + 1].strip() == "return 0;", repr(lines[i + 1])
        indent = lines[i][:len(lines[i]) - len(lines[i].lstrip())]
        lines[i:i + 2] = [indent + "p13_s2it++;\n",
                          indent + "if (cpos >= off + bs || li >= bufcap) { p13_s2trip++; return 0; }\n"]
        print(f"S2 replaced @{i + 1}")
    with open(path, "w") as f:
        f.writelines(lines)
    print(f"injected into {path}")

main()
