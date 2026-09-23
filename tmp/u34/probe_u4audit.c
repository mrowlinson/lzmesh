/* u34 Task-1 U4-AUDIT probe: pack1_lengths vs u4_build tie cases.
 * Throwaway. Links lzmesh_enc.c (stub lzmesh.h). No oracle, no goldens
 * beyond GAPLOG-pack9-quoted h1 meta vectors (allow-listed text). */
#include <stdint.h>
#include <stdio.h>
#include <string.h>

unsigned lzmesh_pack1_lengths(const uint32_t *freq, unsigned nsym,
    unsigned maxlen, uint8_t *lens);
unsigned lzmesh_pack1_kraft_ok(const uint8_t *lens, unsigned nsym);
unsigned lzmesh_u4_w23(unsigned nsym, unsigned maxlen);
int lzmesh_u4_build(const uint32_t *freq, unsigned nsym, unsigned maxlen,
    unsigned char *lens, unsigned *idx,
    uint32_t *items, unsigned char *sel);
uint32_t lzmesh_u4_kraft16(const unsigned char *lens, unsigned nsym);

static unsigned char u4lens[256];
static uint8_t p1lens[256];
static unsigned u4idx[256];
static uint32_t u4items[9u * 256u * 10u];
static unsigned char u4sel[2u * 256u * 10u];

static uint64_t cost(const uint32_t *f, const uint8_t *l, unsigned n) {
    uint64_t c = 0u;
    unsigned i;
    for (i = 0u; i < n; i++)
        c += (uint64_t)f[i] * (uint64_t)l[i];
    return c;
}

static void run(const char *name, const uint32_t *freq, unsigned nsym,
    unsigned maxlen, const uint8_t *gold, unsigned goldn) {
    unsigned i, ndif = 0u, p1g = 0u, u4g = 0u;
    int u4ok;
    unsigned p1ok;
    uint64_t c1, c4;
    memset(p1lens, 0, sizeof p1lens);
    memset(u4lens, 0, sizeof u4lens);
    p1ok = lzmesh_pack1_lengths(freq, nsym, maxlen, p1lens);
    u4ok = lzmesh_u4_build(freq, nsym, maxlen, u4lens, u4idx, u4items, u4sel);
    for (i = 0u; i < nsym; i++)
        if (p1lens[i] != u4lens[i])
            ndif++;
    if (gold)
        for (i = 0u; i < goldn && i < nsym; i++) {
            if (p1lens[i] != gold[i])
                p1g++;
            if (u4lens[i] != gold[i])
                u4g++;
        }
    c1 = cost(freq, p1lens, nsym);
    c4 = cost(freq, (const uint8_t *)u4lens, nsym);
    printf("%s: p1ok=%u u4ok=%d ndif=%u cost_p1=%llu cost_u4=%llu\n", name,
        p1ok, u4ok, ndif, (unsigned long long)c1,
        (unsigned long long)c4);
    printf("  kraft p1=%u u4=%08x w23=%u\n",
        lzmesh_pack1_kraft_ok(p1lens, nsym),
        lzmesh_u4_kraft16(u4lens, nsym), lzmesh_u4_w23(nsym, maxlen));
    if (gold)
        printf("  vsGOLDEN ndif_p1=%u ndif_u4=%u\n", p1g, u4g);
    if (ndif > 0u && ndif <= 48u) {
        printf("  difs(sym:p1/u4):");
        for (i = 0u; i < nsym; i++)
            if (p1lens[i] != u4lens[i])
                printf(" %u:%u/%u", i, p1lens[i], u4lens[i]);
        printf("\n");
    }
    /* length-multiset compare (assignment-only vs structural?) */
    {
        unsigned h1[33], h4[33];
        memset(h1, 0, sizeof h1);
        memset(h4, 0, sizeof h4);
        for (i = 0u; i < nsym; i++) {
            if (p1lens[i] < 33u)
                h1[p1lens[i]]++;
            if (u4lens[i] < 33u)
                h4[u4lens[i]]++;
        }
        printf("  multiset_same=%d\n", memcmp(h1, h4, sizeof h1) == 0);
    }
}

int main(void) {
    /* V1: h1 meta mfreq (GAPLOG-pack9: 48 vals, 0:4 5:20 6:24).
     * Golden meta lens quoted: meta[2,0,0,0,0,2,1,0..]. */
    static const uint32_t mf[11] = { 4u, 0u, 0u, 0u, 0u, 20u, 24u, 0u, 0u,
        0u, 0u };
    static const uint8_t mg[11] = { 2u, 0u, 0u, 0u, 0u, 2u, 1u, 0u, 0u, 0u,
        0u };
    static uint32_t f[256];
    unsigned i;
    run("V1-h1meta", mf, 11u, 5u, mg, 11u);
    /* V2: uniform44-ish tie storm: syms 1..44, 26x12 + 18x11 = 510. */
    memset(f, 0, sizeof f);
    for (i = 1u; i <= 44u; i++)
        f[i] = (i <= 26u) ? 12u : 11u;
    run("V2-u44tie", f, 256u, 10u, NULL, 0u);
    /* V3: pure uniform 8x10. */
    memset(f, 0, sizeof f);
    for (i = 0u; i < 8u; i++)
        f[i] = 10u;
    run("V3-u8", f, 8u, 10u, NULL, 0u);
    /* V4: 3 equal (meta-like tiny). */
    memset(f, 0, sizeof f);
    f[0] = 16u;
    f[1] = 16u;
    f[2] = 16u;
    run("V4-u3", f, 11u, 5u, NULL, 0u);
    /* V5: skewed with ties [5,5,5,5,20,20]. */
    memset(f, 0, sizeof f);
    f[0] = 5u;
    f[1] = 5u;
    f[2] = 5u;
    f[3] = 5u;
    f[4] = 20u;
    f[5] = 20u;
    run("V5-skewtie", f, 6u, 10u, NULL, 0u);
    /* V6: dyadic exact (no ties expected): 32,16,8,8. */
    memset(f, 0, sizeof f);
    f[0] = 32u;
    f[1] = 16u;
    f[2] = 8u;
    f[3] = 8u;
    run("V6-dyadic", f, 4u, 10u, NULL, 0u);
    return 0;
}
