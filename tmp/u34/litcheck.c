/* u34 lit-substream verify: pack1(freq) vs transmitted lens + p1u4 ties. */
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

static uint8_t p1[256], tl[256];
static unsigned char u4[256];
static unsigned ui[256];
static uint32_t uit[9u * 256u * 10u];
static unsigned char us[2u * 256u * 10u];

int main(int argc, char **argv) {
    int ai;
    for (ai = 1; ai < argc; ai++) {
        char a[256], b[256];
        FILE *f;
        uint8_t *lit;
        size_t n, i;
        uint32_t freq[256];
        unsigned d1 = 0u, d4 = 0u;
        snprintf(a, sizeof a,
            "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34/lit_%s.bin",
            argv[ai]);
        snprintf(b, sizeof b,
            "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34/lens_%s.bin",
            argv[ai]);
        f = fopen(a, "rb");
        if (!f) {
            printf("%s: MISSING\n", argv[ai]);
            continue;
        }
        fseek(f, 0, SEEK_END);
        n = (size_t)ftell(f);
        fseek(f, 0, SEEK_SET);
        lit = malloc(n);
        if (fread(lit, 1, n, f) != n) {
            printf("%s: READFAIL\n", argv[ai]);
            fclose(f);
            free(lit);
            continue;
        }
        fclose(f);
        f = fopen(b, "rb");
        if (!f || fread(tl, 1, 256, f) != 256) {
            printf("%s: NOLENS\n", argv[ai]);
            if (f)
                fclose(f);
            free(lit);
            continue;
        }
        fclose(f);
        memset(freq, 0, sizeof freq);
        for (i = 0u; i < n; i++)
            freq[lit[i]]++;
        free(lit);
        memset(p1, 0, sizeof p1);
        memset(u4, 0, sizeof u4);
        lzmesh_pack1_lengths(freq, 256u, 10u, p1);
        lzmesh_u4_build(freq, 256u, 10u, u4, ui, uit, us);
        for (i = 0u; i < 256u; i++) {
            if (p1[i] != tl[i])
                d1++;
            if (p1[i] != u4[i])
                d4++;
        }
        printf("%s: n=%lu pack1-vs-transmit=%u p1u4-ndif=%u kraft_tx=%u\n",
            argv[ai], (unsigned long)n, d1, d4,
            lzmesh_pack1_kraft_ok(tl, 256u));
    }
    return 0;
}
