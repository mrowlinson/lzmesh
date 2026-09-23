/* pack6f C runner (throwaway): oracle re-green + solver vectors + header seam.
 * Companions: tmp/shim/lzmesh.h (mechanical stdint shim, build-only).
 * Extern decls below mirror the PACK1 enc-tail region (read-allowed). */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

struct lzmesh_pack1_lanes {
    uint8_t b[8][32];
    unsigned nbits[8];
};

extern unsigned lzmesh_pack1_selftest_pack1(void);
extern unsigned lzmesh_pack1_lengths(const uint32_t *freq, unsigned nsym,
    unsigned maxlen, uint8_t *lens);
extern unsigned lzmesh_pack1_kraft_ok(const uint8_t *lens, unsigned nsym);
extern unsigned lzmesh_pack1_header(const uint8_t *lens,
    struct lzmesh_pack1_lanes *out);

static void print_lens(const char *tag, const uint8_t *lens, unsigned n)
{
    unsigned i;
    printf("%s", tag);
    for (i = 0u; i < n; i++)
        printf("%s%u", i ? "," : " ", lens[i]);
    printf("\n");
}

static uint32_t lcg_next(uint32_t *s)
{
    *s = *s * 1664525u + 1013904223u;
    return *s >> 8;
}

int main(int argc, char **argv)
{
    uint32_t f[256];
    uint8_t lens[256];
    unsigned ok;
    unsigned i;
    unsigned cost;
    struct lzmesh_pack1_lanes lanes;

    if (argc > 1) {
        /* FUZZ mode: argv[1]=seed, 200 random cases. */
        static const unsigned NN[5] = { 8u, 16u, 32u, 64u, 128u };
        uint32_t st = (uint32_t)atoi(argv[1]);
        unsigned t;
        for (t = 0u; t < 200u; t++) {
            unsigned N = NN[lcg_next(&st) % 5u];
            unsigned cap = N < 64u ? N : 64u;
            unsigned n = 2u + lcg_next(&st) % (cap - 1u);
            for (i = 0u; i < 256u; i++)
                f[i] = 0u;
            for (i = 0u; i < n; i++)
                f[i] = 1u + lcg_next(&st) % 50u;
            ok = lzmesh_pack1_lengths(f, N, 10u, lens);
            printf("FUZZ %u N=%u n=%u ok=%u kraft=%u freq=", t, N, n, ok,
                lzmesh_pack1_kraft_ok(lens, N));
            for (i = 0u; i < n; i++)
                printf("%s%u", i ? "," : "", f[i]);
            printf(" lens=");
            for (i = 0u; i < n; i++)
                printf("%s%u", i ? "," : "", lens[i]);
            printf("\n");
        }
        return 0;
    }

    printf("SELFTEST %u\n", lzmesh_pack1_selftest_pack1());

    /* h6 T5: syms 1-7 x2, 8-44 x1 */
    for (i = 0u; i < 256u; i++)
        f[i] = 0u;
    for (i = 1u; i <= 7u; i++)
        f[i] = 2u;
    for (i = 8u; i <= 44u; i++)
        f[i] = 1u;
    ok = lzmesh_pack1_lengths(f, 256u, 10u, lens);
    cost = 0u;
    for (i = 0u; i < 256u; i++)
        cost += f[i] * lens[i];
    printf("H6 ok=%u cost=%u kraft=%u\n", ok, cost,
        lzmesh_pack1_kraft_ok(lens, 256u));
    print_lens("H6LEN", lens + 1, 44u);

    /* uniform44: 11 each */
    for (i = 0u; i < 256u; i++)
        f[i] = 0u;
    for (i = 1u; i <= 44u; i++)
        f[i] = 11u;
    ok = lzmesh_pack1_lengths(f, 256u, 10u, lens);
    cost = 0u;
    for (i = 0u; i < 256u; i++)
        cost += f[i] * lens[i];
    printf("U44 ok=%u cost=%u kraft=%u\n", ok, cost,
        lzmesh_pack1_kraft_ok(lens, 256u));
    print_lens("U44LEN", lens + 1, 44u);

    /* h1-meta: {0:4, 5:20, 6:24} over 11 */
    for (i = 0u; i < 256u; i++)
        f[i] = 0u;
    f[0] = 4u;
    f[5] = 20u;
    f[6] = 24u;
    ok = lzmesh_pack1_lengths(f, 11u, 5u, lens);
    printf("META ok=%u kraft=%u\n", ok, lzmesh_pack1_kraft_ok(lens, 11u));
    print_lens("METALEN", lens, 11u);

    /* edges: used0 decline, used1 degenerate, 257+ decline, over-cap decline */
    for (i = 0u; i < 256u; i++)
        f[i] = 0u;
    printf("EDGE0 %u\n", lzmesh_pack1_lengths(f, 256u, 10u, lens));
    f[9] = 7u;
    ok = lzmesh_pack1_lengths(f, 256u, 10u, lens);
    printf("EDGE1 %u len9=%u\n", ok, lens[9]);
    for (i = 0u; i < 256u; i++)
        f[i] = 1u;
    f[0] = 1u;
    /* nsym=300 with 300 nonzero over maxlen10: solve declines >256 */
    {
        static uint32_t f300[300];
        static uint8_t l300[300];
        for (i = 0u; i < 300u; i++)
            f300[i] = 1u;
        printf("EDGE257 %u\n", lzmesh_pack1_lengths(f300, 300u, 10u, l300));
    }
    {
        static uint32_t f33[33];
        static uint8_t l33[33];
        for (i = 0u; i < 33u; i++)
            f33[i] = 1u;
        printf("EDGE33 %u\n", lzmesh_pack1_lengths(f33, 33u, 5u, l33));
    }

    /* h1 header seam: lens 1-7:5, 8-31:6, 32-44:5 */
    for (i = 0u; i < 256u; i++)
        lens[i] = 0u;
    for (i = 1u; i <= 7u; i++)
        lens[i] = 5u;
    for (i = 8u; i <= 31u; i++)
        lens[i] = 6u;
    for (i = 32u; i <= 44u; i++)
        lens[i] = 5u;
    ok = lzmesh_pack1_header(lens, &lanes);
    printf("HDR ok=%u\n", ok);
    for (i = 0u; i < 8u; i++) {
        unsigned j;
        unsigned nb = (lanes.nbits[i] + 7u) / 8u;
        printf("LANE %u nbits=%u hex=", i, lanes.nbits[i]);
        for (j = 0u; j < nb; j++)
            printf("%02x", lanes.b[i][j]);
        printf("\n");
    }
    return 0;
}
