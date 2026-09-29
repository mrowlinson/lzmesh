#!/usr/bin/env python3
"""P12-W8 census injector (ship-off; scratch builds only, never port/).

Inserts counters + probe-Huffman + vector harvest into a COPY of
port/src/lzmesh_enc.c @e89f3a11.
Usage: python3 census_w8_inject.py lzmesh_enc.c
Dump: LZMESH_CENSUS=1 stderr counters; =2 also harvests freq vectors
to $W8_HARVEST (default /tmp/p12-w8/vec.bin).
"""
import sys

HDR = r'''
/* P12-W8 census (ship-off instrument; behavior-neutral counters). */
static unsigned long long w8_calls, w8_ok, w8_lim10, w8_lim5, w8_limoth;
static unsigned long long w8_hfit, w8_hbind, w8_hmax_hist[33];
static unsigned long long w8_n_hist[9];
static unsigned long long w8_tryq, w8_h3sym;
static unsigned long long w8_direct, w8_span, w8_loadn, w8_heq;
static unsigned w8_h_max;
static FILE *w8_vf;
static unsigned long long w8_vn;
static unsigned w8_h_lens[256];
/* Probe Huffman: O(n^2) two-min, lowest-index ties. Returns maxlen. */
static unsigned w8_huff(const uint32_t *freq, unsigned nsym) {
    uint32_t w[512];
    int par[512];
    unsigned char alive[512];
    unsigned i, n = 0u;
    unsigned mx = 0u;
    static unsigned idx[256];
    if (freq == 0 || nsym == 0u || nsym > 256u)
        return 99u;
    for (i = 0u; i < nsym; i++)
        w8_h_lens[i] = 0u;
    for (i = 0u; i < nsym; i++) {
        if (freq[i] != 0u) {
            w[n] = freq[i];
            idx[n] = i;
            par[n] = -1;
            alive[n] = 1u;
            n++;
        }
    }
    if (n < 2u)
        return 0u;
    {
        unsigned nn = n;
        unsigned a, b, m;
        for (m = 0u; m + 1u < n; m++) {
            unsigned bi1 = 0xFFFFu, bi2 = 0xFFFFu;
            for (i = 0u; i < nn; i++) {
                if (alive[i]) {
                    if (bi1 == 0xFFFFu || w[i] < w[bi1]) {
                        bi2 = bi1;
                        bi1 = i;
                    } else if (bi2 == 0xFFFFu || w[i] < w[bi2]) {
                        bi2 = i;
                    }
                }
            }
            a = bi1;
            b = bi2;
            par[a] = (int)nn;
            par[b] = (int)nn;
            alive[a] = 0u;
            alive[b] = 0u;
            w[nn] = w[a] + w[b];
            par[nn] = -1;
            alive[nn] = 1u;
            nn++;
        }
    }
    for (i = 0u; i < n; i++) {
        unsigned d = 0u;
        int p = (int)i;
        while (par[p] >= 0) {
            d++;
            p = par[p];
        }
        w8_h_lens[idx[i]] = d;
        if (d > mx)
            mx = d;
    }
    return mx;
}
static void w8_entry(const uint32_t *freq, unsigned nsym, unsigned limit) {
    unsigned n = 0u, i, b;
    unsigned hm;
    w8_calls++;
    if (limit == 10u)
        w8_lim10++;
    else if (limit == 5u)
        w8_lim5++;
    else
        w8_limoth++;
    if (freq != 0)
        for (i = 0u; i < nsym && i < 256u; i++)
            if (freq[i] != 0u)
                n++;
    b = (n <= 2u) ? 0u : (n <= 4u) ? 1u : (n <= 8u) ? 2u : (n <= 16u) ? 3u : (n <= 32u) ? 4u : (n <= 64u) ? 5u : (n <= 128u) ? 6u : (n <= 256u) ? 7u : 8u;
    w8_n_hist[b]++;
    hm = w8_huff(freq, nsym);
    w8_h_max = hm;
    if (hm <= 32u)
        w8_hmax_hist[hm]++;
    if (hm <= limit)
        w8_hfit++;
    else
        w8_hbind++;
    if (getenv("LZMESH_CENSUS") != 0 && atoi(getenv("LZMESH_CENSUS")) >= 2) {
        if (w8_vf == 0) {
            const char *p = getenv("W8_HARVEST");
            w8_vf = fopen(p != 0 ? p : "/tmp/p12-w8/vec.bin", "wb");
        }
        if (w8_vf != 0 && w8_vn < 400000u && freq != 0 && nsym <= 256u) {
            uint32_t hdr[2];
            hdr[0] = nsym;
            hdr[1] = limit;
            fwrite(hdr, 4u, 2u, w8_vf);
            fwrite(freq, 4u, nsym, w8_vf);
            w8_vn++;
        }
    }
}
__attribute__((destructor)) static void w8_dump(void) {
    const char *e = getenv("LZMESH_CENSUS");
    unsigned i;
    if (e == 0)
        return;
    fprintf(stderr, "W8 calls=%llu ok=%llu lim10=%llu lim5=%llu limoth=%llu\n",
        w8_calls, w8_ok, w8_lim10, w8_lim5, w8_limoth);
    fprintf(stderr, "W8 hfit=%llu hbind=%llu\n", w8_hfit, w8_hbind);
    fprintf(stderr, "W8 hmax:");
    for (i = 0u; i <= 32u; i++)
        if (w8_hmax_hist[i] != 0u)
            fprintf(stderr, " %u=%llu", i, w8_hmax_hist[i]);
    fprintf(stderr, "\nW8 nbuckets:");
    for (i = 0u; i < 9u; i++)
        fprintf(stderr, " %llu", w8_n_hist[i]);
    fprintf(stderr, "\nW8 tryq=%llu h3sym=%llu direct=%llu span=%llu loadn=%llu heq=%llu\n",
        w8_tryq, w8_h3sym, w8_direct, w8_span, w8_loadn, w8_heq);
    if (w8_vf != 0) {
        fclose(w8_vf);
        fprintf(stderr, "W8 harvested=%llu\n", w8_vn);
    }
}
'''

# (lineno_1based, mode, expected_substr, payload)
EDITS = [
    (17, 'after', '#endif', HDR),
    (225, 'after', 'unsigned n) {', '    w8_loadn++;'),
    (6983, 'after', 'unsigned n = 0u;', '    w8_entry(freq, nsym, limit);'),
    (7093, 'before', 'return 1u;', '    w8_ok++;'),
    (8459, 'after', 'uint64_t tot = 0u, dbits = 0u;', '    w8_tryq++;'),
    (13858, 'after', 'qq = (unsigned)(((uint32_t)n >> wbound) + 1u);', '    w8_h3sym++;'),
    (11586, 'after', 'size_t i, unsigned hd) {', '    w8_heq++;'),
    (11890, 'before', 'if (pos + 3u <= size) {', '    w8_direct++;'),
    (11994, 'before', 'if (((md->run) & 2)', '    w8_span++;'),
]

def main():
    path = sys.argv[1]
    with open(path) as f:
        lines = f.readlines()
    for ln, mode, exp, pay in EDITS:
        cur = lines[ln - 1]
        assert exp in cur, f"anchor @{ln}: {exp!r} not in {cur!r}"
        if mode == 'after':
            lines[ln - 1] = cur + pay + '\n'
        else:
            lines[ln - 1] = pay + '\n' + cur
    with open(path, 'w') as f:
        f.writelines(lines)
    print(f"injected {len(EDITS)} edits into {path}")

main()
