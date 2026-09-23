#include <stdio.h>
#include "lzmesh_enc.c"
/* per-(q,qm) exact totals: sym solve(q) + meta solve(qm) + bitc + layout.
 * argv1=input. prints: Q q=%u qm=%u data=%llu meta=%llu ctot=%llu tot=%u
 *   maxlen=%u nd=%u | FAIL/DECLINE/DEGEN markers. */
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "rb");
    static uint8_t buf[70000];
    size_t n = fread(buf, 1, sizeof buf, f);
    fclose(f);
    {
        uint32_t freq[256] = {0};
        uint8_t lens[256], codes_ok;
        uint16_t codes[256];
        uint32_t bm;
        uint8_t vals[256];
        unsigned q, qm, u, i;
        size_t j;
        (void)codes_ok;
        for (j = 0; j < n; j++) freq[buf[j]]++;
        for (q = 2; q <= 10; q++) {
            unsigned r = lzmesh_pack1_solve(freq, 256u, q, lens);
            uint64_t data = 0;
            unsigned mx = 0, seen[11] = {0}, nd = 0;
            uint32_t mf[11] = {0};
            unsigned nz = 0;
            if (!r) { printf("Q q=%u FAIL-sym\n", q); continue; }
            for (i = 0; i < 256u; i++) if (lens[i]) {
                data += (uint64_t)freq[i] * lens[i];
                if (lens[i] > mx) mx = lens[i];
                if (!seen[lens[i]]) { seen[lens[i]] = 1; nd++; }
            }
            if (!lzmesh_pack1_canon(lens, 256u, codes, 10u)) {
                printf("Q q=%u FAIL-canon\n", q); continue; }
            if (!lzmesh_pack1_bitmap(lens, &bm)) {
                printf("Q q=%u FAIL-bm\n", q); continue; }
            u = lzmesh_pack1_gather(lens, bm, vals);
            if (u == 0u || u > 256u || (u & 7u) != 0u) {
                printf("Q q=%u FAIL-gather u=%u\n", q, u); continue; }
            for (i = 0; i < u; i++) mf[vals[i]]++;
            for (i = 0; i < 11u; i++) if (mf[i]) nz++;
            if (nz < 2u) { printf("Q q=%u DEGEN nz=%u\n", q, nz); continue; }
            for (qm = 1; qm <= 5; qm++) {
                uint8_t mlens[11];
                uint16_t mcodes[11];
                unsigned bitc[8], k;
                uint64_t tot = 0, mc = 0;
                uint32_t lenB, lenC, modes, bo, fo, isz;
                unsigned laneb[8], idxsz;
                uint8_t idxbuf[24], lenb5[5];
                unsigned rr = lzmesh_pack1_solve(mf, 11u, qm, mlens);
                if (!rr) { printf("Q q=%u qm=%u FAIL-meta\n", q, qm); continue; }
                if (!lzmesh_pack1_canon(mlens, 11u, mcodes, 5u)) {
                    printf("Q q=%u qm=%u FAIL-mcanon\n", q, qm); continue; }
                for (k = 0; k < 8u; k++) bitc[k] = 0u;
                bitc[0] = 33u + 32u;
                for (i = 0; i < u; i++) bitc[i & 7u] += mlens[vals[i]];
                for (j = 0; j < n; j++) bitc[j & 7u] += lens[buf[j]];
                for (k = 0; k < 8u; k++) tot += bitc[k];
                for (i = 0; i < u; i++) mc += mlens[vals[i]];
                isz = 0;
                printf("L q=%u qm=%u S:", q, qm);
                for (i = 0; i < 256u; i++) if (lens[i]) printf(" %u:%u", i, lens[i]);
                printf(" M:");
                for (i = 0; i < 11u; i++) if (mlens[i]) printf(" %u:%u", i, mlens[i]);
                printf("\n");
                if (!lzmesh_u35_layout_inner(n, bitc, &lenB, &lenC, &modes,
                                             &bo, &fo, laneb, idxbuf, 24u,
                                             lenb5, &idxsz, 1, 16393u, 0)) {
                    printf("Q q=%u qm=%u data=%llu meta=%llu ctot=%llu "
                           "DECLINE maxlen=%u nd=%u nz=%u\n", q, qm,
                           (unsigned long long)data, (unsigned long long)mc,
                           (unsigned long long)tot, mx, nd, nz);
                    continue;
                }
                { unsigned kk, padbits = 0u;
                  for (kk = 0u; kk < 8u; kk++) padbits += (8u - (bitc[kk] & 7u)) & 7u;
                printf("Q q=%u qm=%u data=%llu meta=%llu ctot=%llu tot=%u "
                       "maxlen=%u nd=%u nz=%u pads=%u idxsz=%u\n", q, qm,
                       (unsigned long long)data, (unsigned long long)mc,
                       (unsigned long long)tot, (unsigned)(fo + 11u),
                       mx, nd, nz, padbits, idxsz); }
            }
        }
    }
    return 0;
}
