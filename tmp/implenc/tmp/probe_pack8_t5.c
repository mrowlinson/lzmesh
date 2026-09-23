/* pack8 T5 gate probe (throwaway): which u18_want gate vetoes p=51? */
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <stddef.h>
unsigned lzmesh_u2_hash_bits(size_t size, int level);
int lzmesh_u3_take_floor_ok(int level, int is_rep, uint32_t len);
int lzmesh_u3_long_take(uint32_t len);
int lzmesh_u12_period(const uint8_t *src, size_t size);
int lzmesh_u18_period(const uint8_t *src, size_t size);
int lzmesh_u18_slots_clean(const uint8_t *s, size_t n, size_t p, int level);
int lzmesh_u18_layout(size_t size, unsigned p, uint32_t *lenB,
                      uint32_t *lenC, uint32_t *modes, uint32_t *bo,
                      uint32_t *fo);
int lzmesh_u7_comp_keep(uint32_t D, uint32_t fo, size_t outpos, size_t n,
                        uint32_t ds, uint32_t bo, uint32_t litc,
                        int first_block);
int lzmesh_u18_want(const uint8_t *src, size_t size, int level);

#define C1 0x995D97CB4C1DB100ULL
static uint64_t load7(const uint8_t *p) {
    uint64_t w = 0; unsigned i;
    for (i = 0; i < 7; i++) w |= (uint64_t)p[i] << (8*i);
    return w;
}
static uint32_t h1(uint64_t w, unsigned hb) { return (uint32_t)((w*C1) >> (64-hb)); }

static int hexch(char c) {
    if (c>='0'&&c<='9') return c-'0';
    if (c>='a'&&c<='f') return c-'a'+10;
    return -1;
}

static uint8_t IN[4096];

int main(int argc, char **argv) {
    size_t nn, p = 51, i;
    int level = 1;
    uint32_t lenB, lenC, modes, bo, fo;
    unsigned hb0, hb1;
    (void)argc;
    nn = strlen(argv[1])/2;
    for (i = 0; i < nn; i++)
        IN[i] = (uint8_t)((hexch(argv[1][2*i])<<4)|hexch(argv[1][2*i+1]));
    printf("n=%u u12p=%d u18p=%d floor=%d long=%d slots=%d want=%d\n",
        (unsigned)nn, lzmesh_u12_period(IN,nn), lzmesh_u18_period(IN,nn),
        lzmesh_u3_take_floor_ok(level,0,(uint32_t)nn-51),
        lzmesh_u3_long_take((uint32_t)nn-51),
        lzmesh_u18_slots_clean(IN,nn,p,level),
        lzmesh_u18_want(IN,nn,level));
    hb0 = lzmesh_u2_hash_bits(nn,level);
    hb1 = lzmesh_u2_hash_bits(nn-p,level);
    printf("hb(n)=%u hb(n-p)=%u\n", hb0, hb1);
    /* alias scan detail under both hb (L1 h1-only, bigL=7): */
    for (i = 0; i < 2; i++) {
        unsigned hb = i ? hb1 : hb0;
        uint32_t S = h1(load7(IN+p), hb);
        size_t j; int nalias = 0;
        for (j = 0; j < p; j++) {
            uint32_t T = h1(load7(IN+j), hb);
            if (T == S) {
                int dup = memcmp(IN+j, IN+p, 7) == 0;
                printf("  hb=%u alias i=%u T=S=%08x %s\n", hb, (unsigned)j, S,
                    dup ? "BYTES-DUP" : "hash-only");
                nalias++;
            }
        }
        if (!nalias) printf("  hb=%u: no aliases\n", hb);
    }
    if (lzmesh_u18_layout(nn, 51, &lenB, &lenC, &modes, &bo, &fo))
        printf("layout ok lenB=%u lenC=%u modes=%04x bo=%u fo=%u keep=%d\n",
            lenB, lenC, modes, bo, fo,
            lzmesh_u7_comp_keep((uint32_t)nn, fo, (size_t)fo+10, nn,
                                (uint32_t)nn, bo, 51, 1));
    else
        printf("layout FAIL\n");
    return 0;
}
