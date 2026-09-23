/* ENC-VERIFY-R1 lane probe (own file): feed golden-raw byte freqs through
 * lane pack6f solver+header seam, dump lane bytes. Scope note: lane has no
 * full-block emission (payload rides parse, pack6f gap 4); this exercises
 * the header seam only. No verdict implied. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

struct lzmesh_pack1_lanes {
    uint8_t b[8][32];
    unsigned nbits[8];
};

extern unsigned lzmesh_pack1_lengths(const uint32_t *freq, unsigned nsym,
    unsigned maxlen, uint8_t *lens);
extern unsigned lzmesh_pack1_header(const uint8_t *lens,
    struct lzmesh_pack1_lanes *out);

int main(int argc, char **argv)
{
    /* argv: rawfile outfile */
    FILE *f;
    long n;
    uint8_t *buf;
    uint32_t freq[256] = { 0 };
    uint8_t lens[256] = { 0 };
    struct lzmesh_pack1_lanes lanes;
    unsigned ok1, ok2, k, j;
    long i;

    if (argc != 3)
        return 2;
    f = fopen(argv[1], "rb");
    if (!f)
        return 3;
    fseek(f, 0, SEEK_END);
    n = ftell(f);
    fseek(f, 0, SEEK_SET);
    buf = malloc((size_t)(n > 0 ? n : 1));
    if (n > 0 && fread(buf, 1, (size_t)n, f) != (size_t)n)
        return 4;
    fclose(f);
    for (i = 0; i < n; i++)
        freq[buf[i]]++;
    free(buf);

    ok1 = lzmesh_pack1_lengths(freq, 256u, 10u, lens);
    printf("SOLVE ok=%u n=%ld\n", ok1, n);
    if (!ok1)
        return 0;
    ok2 = lzmesh_pack1_header(lens, &lanes);
    printf("HDR ok=%u\n", ok2);
    if (!ok2)
        return 0;
    f = fopen(argv[2], "wb");
    if (!f)
        return 5;
    for (k = 0; k < 8u; k++) {
        unsigned nb = (lanes.nbits[k] + 7u) / 8u;
        printf("LANE %u nbits=%u\n", k, lanes.nbits[k]);
        fwrite(lanes.b[k], 1, nb, f);
    }
    fclose(f);
    (void)j;
    return 0;
}
