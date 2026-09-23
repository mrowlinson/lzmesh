/* u34 throwaway re-encode check: vec_*.bin via u35_emit vs gold_*.bin.
 * Also exact pack1-vs-u4 DIF enumeration on TRUE freqs (audit). */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int lzmesh_u35_want(const uint8_t *src, size_t size, int level);
size_t lzmesh_u35_emit(uint8_t *dst, size_t dst_capacity,
    const uint8_t *src, size_t size, int level);
unsigned lzmesh_pack1_lengths(const uint32_t *freq, unsigned nsym,
    unsigned maxlen, uint8_t *lens);
int lzmesh_u4_build(const uint32_t *freq, unsigned nsym, unsigned maxlen,
    unsigned char *lens, unsigned *idx,
    uint32_t *items, unsigned char *sel);

static unsigned char u4lens[256];
static uint8_t p1lens[256];
static unsigned u4idx[256];
static uint32_t u4items[9u * 256u * 10u];
static unsigned char u4sel[2u * 256u * 10u];

static uint8_t *readf(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    uint8_t *b;
    long s;
    if (!f)
        return 0;
    fseek(f, 0, SEEK_END);
    s = ftell(f);
    fseek(f, 0, SEEK_SET);
    b = malloc((size_t)s ? (size_t)s : 1u);
    if (s > 0 && fread(b, 1, (size_t)s, f) != (size_t)s) {
        fclose(f);
        free(b);
        return 0;
    }
    fclose(f);
    *n = (size_t)s;
    return b;
}

int main(int argc, char **argv) {
    int ai;
    for (ai = 1; ai < argc; ai++) {
        char pv[256], pg[256], *nm = argv[ai];
        uint8_t *vec, *gold, *out;
        size_t nv, ng;
        uint32_t freq[256];
        unsigned i, ndif = 0u;
        int w;
        size_t ne;
        snprintf(pv, sizeof pv,
            "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34/vec_%s.bin",
            nm);
        snprintf(pg, sizeof pg,
            "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34/gold_%s.bin",
            nm);
        vec = readf(pv, &nv);
        gold = readf(pg, &ng);
        if (!vec || !gold) {
            printf("%s: MISSING INPUT\n", nm);
            free(vec);
            free(gold);
            continue;
        }
        memset(freq, 0, sizeof freq);
        for (i = 0u; i < nv; i++)
            freq[vec[i]]++;
        memset(p1lens, 0, sizeof p1lens);
        memset(u4lens, 0, sizeof u4lens);
        lzmesh_pack1_lengths(freq, 256u, 10u, p1lens);
        lzmesh_u4_build(freq, 256u, 10u, u4lens, u4idx, u4items, u4sel);
        for (i = 0u; i < 256u; i++)
            if (p1lens[i] != u4lens[i])
                ndif++;
        w = lzmesh_u35_want(vec, nv, 1);
        out = malloc(ng + 64u);
        memset(out, 0xAA, ng + 64u);
        ne = w ? lzmesh_u35_emit(out, ng + 64u, vec, nv, 1) : 0u;
        printf("%s: n=%lu want=%d emit=%lu gold=%lu p1u4-ndif=%u ", nm,
            (unsigned long)nv, w, (unsigned long)ne, (unsigned long)ng,
            ndif);
        if (ne == ng && memcmp(out, gold, ng) == 0) {
            printf("IDENT\n");
        } else if (ne != ng) {
            printf("DIF-len\n");
        } else {
            size_t k, kdif = 0u, first = 0u;
            for (k = 0u; k < ng; k++)
                if (out[k] != gold[k]) {
                    if (kdif == 0u)
                        first = k;
                    kdif++;
                }
            printf("DIF-bytes kdif=%lu first=%lu out=%02x gold=%02x\n",
                (unsigned long)kdif, (unsigned long)first, out[first],
                gold[first]);
        }
        if (ndif > 0u && ndif <= 40u) {
            printf("  p1/u4 difs:");
            for (i = 0u; i < 256u; i++)
                if (p1lens[i] != u4lens[i])
                    printf(" %02x(f%u):%u/%u", i, freq[i], p1lens[i],
                        u4lens[i]);
            printf("\n");
        }
        free(vec);
        free(gold);
        free(out);
    }
    return 0;
}
