/* u34 exact tie audit on TRUE freqs: ok/kraft/cost/multiset both solvers. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

unsigned lzmesh_pack1_lengths(const uint32_t *freq, unsigned nsym,
    unsigned maxlen, uint8_t *lens);
unsigned lzmesh_pack1_kraft_ok(const uint8_t *lens, unsigned nsym);
int lzmesh_u4_build(const uint32_t *freq, unsigned nsym, unsigned maxlen,
    unsigned char *lens, unsigned *idx,
    uint32_t *items, unsigned char *sel);
uint32_t lzmesh_u4_kraft16(const unsigned char *lens, unsigned nsym);

static unsigned char u4lens[256];
static uint8_t p1lens[256];
static unsigned u4idx[256];
static uint32_t u4items[9u * 256u * 10u];
static unsigned char u4sel[2u * 256u * 10u];

int main(int argc, char **argv) {
    int ai;
    for (ai = 1; ai < argc; ai++) {
        char pv[256];
        FILE *f;
        uint8_t *vec;
        size_t nv;
        uint32_t freq[256];
        unsigned i, ndif = 0u, h1[33], h4[33];
        int u4ok;
        unsigned p1ok;
        uint64_t c1 = 0u, c4 = 0u;
        snprintf(pv, sizeof pv,
            "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34/vec_%s.bin",
            argv[ai]);
        f = fopen(pv, "rb");
        if (!f) {
            printf("%s: MISSING\n", argv[ai]);
            continue;
        }
        fseek(f, 0, SEEK_END);
        nv = (size_t)ftell(f);
        fseek(f, 0, SEEK_SET);
        vec = malloc(nv);
        if (fread(vec, 1, nv, f) != nv) {
            printf("%s: READFAIL\n", argv[ai]);
            fclose(f);
            free(vec);
            continue;
        }
        fclose(f);
        memset(freq, 0, sizeof freq);
        for (i = 0u; i < nv; i++)
            freq[vec[i]]++;
        free(vec);
        memset(p1lens, 0, sizeof p1lens);
        memset(u4lens, 0, sizeof u4lens);
        p1ok = lzmesh_pack1_lengths(freq, 256u, 10u, p1lens);
        u4ok = lzmesh_u4_build(freq, 256u, 10u, u4lens, u4idx, u4items,
            u4sel);
        memset(h1, 0, sizeof h1);
        memset(h4, 0, sizeof h4);
        for (i = 0u; i < 256u; i++) {
            if (p1lens[i] != u4lens[i])
                ndif++;
            c1 += (uint64_t)freq[i] * p1lens[i];
            c4 += (uint64_t)freq[i] * u4lens[i];
            h1[p1lens[i] < 33u ? p1lens[i] : 32u]++;
            h4[u4lens[i] < 33u ? u4lens[i] : 32u]++;
        }
        printf("%s: p1ok=%u u4ok=%d kraft1=%u kraft4=%08x cost=%llu/%llu "
               "ndif=%u multiset_same=%d\n",
            argv[ai], p1ok, u4ok, lzmesh_pack1_kraft_ok(p1lens, 256u),
            lzmesh_u4_kraft16(u4lens, 256u), (unsigned long long)c1,
            (unsigned long long)c4, ndif, memcmp(h1, h4, sizeof h1) == 0);
    }
    return 0;
}
