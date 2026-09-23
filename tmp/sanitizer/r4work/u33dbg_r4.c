/* pack9 debug: bisect u33 gates on e5 (throwaway). */
#include <stdio.h>
#include <string.h>
#include <stdint.h>

unsigned lzmesh_u2_hash_bits(size_t size, int level);
int lzmesh_u3_take_floor_ok(int level, int is_rep, uint32_t len);
int lzmesh_u3_long_take(uint32_t len);
unsigned lzmesh_u4_mode_trivial(uint32_t n, int all_equal);
int lzmesh_u4_huff_rollback(uint64_t bits, uint32_t n);
unsigned lzmesh_u7_len_escape_write(uint32_t rest, uint8_t *out);
int lzmesh_u12_slots_clean(const uint8_t *s, size_t n, size_t p, int level);
unsigned lzmesh_pack1_lengths(const uint32_t *freq, unsigned nsym,
    unsigned maxlen, uint8_t *lens);
unsigned lzmesh_pack1_bitmap(const uint8_t *lens, uint32_t *bm);
unsigned lzmesh_pack1_gather(const uint8_t *lens, uint32_t bm, uint8_t *vals);
int lzmesh_u33_layout(size_t size, unsigned p1, unsigned p2, size_t m1,
    size_t m2, uint32_t *lenB, uint32_t *lenC, uint32_t *modes,
    uint32_t *bo, uint32_t *fo);
int lzmesh_u7_comp_keep(uint32_t D, uint32_t fo, size_t outpos, size_t n,
    uint32_t ds, uint32_t bo, uint32_t litc, int first_block);

static uint8_t IN[510];

static size_t maxext(const uint8_t *s, size_t n, size_t from, size_t d) {
    size_t m = 0;
    while (from + m < n && s[from + m] == s[from + m - d]) m++;
    return m;
}
static uint64_t Ld(const uint8_t *p, unsigned n) {
    uint64_t w = 0; unsigned i;
    for (i = 0; i < n; i++) w |= (uint64_t)p[i] << (8*i);
    return w;
}
static uint32_t H1(uint64_t w, unsigned hb) {
    return (uint32_t)((w * 0x995D97CB4C1DB100ULL) >> (64u - hb));
}

int main(void) {
    size_t i, e1, e2, P2 = 114, S2 = 70;
    uint32_t freq[256] = {0}, mfreq[11] = {0}, bm = 0;
    uint8_t lens[256], mlens[11], vals[256];
    uint64_t b;
    unsigned used, li = 0, k, en;
    uint8_t lb[16], eb[5];
    int alleq = 1;
    uint32_t lenB, lenC, modes, bo, fo;
    for (i = 0; i < 10; i++) memcpy(IN + i*7, (uint8_t[]){1,2,3,4,5,6,7}, 7);
    for (i = 0; i < 10; i++) {
        size_t j; for (j = 0; j < 44; j++) IN[70 + i*44 + j] = (uint8_t)(j+1);
    }
    e1 = maxext(IN, 510, 7, 7);
    e2 = maxext(IN, 510, P2, 44);
    printf("e1=%u e2=%u stop1=%d end2=%d\n", (unsigned)e1, (unsigned)e2,
        7+(int)e1 < 510, (int)P2+(int)e2 == 510);
    printf("floors=%d,%d long=%d,%d backext=%d\n",
        lzmesh_u3_take_floor_ok(1,0,(uint32_t)e1),
        lzmesh_u3_take_floor_ok(1,0,(uint32_t)e2),
        lzmesh_u3_long_take((uint32_t)e1), lzmesh_u3_long_take((uint32_t)e2),
        IN[P2-1] != IN[S2-1]);
    lb[li++] = 3; en = lzmesh_u7_len_escape_write(68u-31u, eb);
    for (k = 0; k < en; k++) lb[li++] = eb[k];
    lb[li++] = 34; en = lzmesh_u7_len_escape_write(394u-31u, eb);
    for (k = 0; k < en; k++) lb[li++] = eb[k];
    for (i = 1; i < li; i++) if (lb[i] != lb[0]) alleq = 0;
    printf("lenbytes=%u alleq=%d mode=%u\n", li, alleq,
        lzmesh_u4_mode_trivial(li, alleq));
    for (i = 0; i < 44; i++) freq[IN[i < 7 ? i : 70+7+(i-7)]]++;
    printf("pack1lit=%u ", lzmesh_pack1_lengths(freq, 256u, 10u, lens));
    printf("bm=%u ", lzmesh_pack1_bitmap(lens, &bm));
    used = lzmesh_pack1_gather(lens, bm, vals);
    for (i = 0; i < used; i++) mfreq[vals[i]]++;
    printf("used=%u meta=%u ", used, lzmesh_pack1_lengths(mfreq, 11u, 5u, mlens));
    b = 65; for (i = 0; i < used; i++) b += mlens[vals[i]];
    for (i = 0; i < 44; i++) b += lens[i < 7 ? IN[i] : IN[70+7+(i-7)]];
    printf("bits=%u rb=%d\n", (unsigned)b, lzmesh_u4_huff_rollback(b, 44u));
    printf("slots1=%d\n", lzmesh_u12_slots_clean(IN, 510, 7, 1));
    { /* take2 replica L1 h1-only dual-hb */
        unsigned hbv[2]; int hbi, ok = 1;
        hbv[0] = lzmesh_u2_hash_bits(510, 1);
        hbv[1] = lzmesh_u2_hash_bits(510-114, 1);
        printf("hb=%u,%u\n", hbv[0], hbv[1]);
        for (hbi = 0; hbi < 2 && ok; hbi++) {
            uint32_t S = H1(Ld(IN+P2, 7), hbv[hbi]);
            for (i = 0; i < P2; i++) {
                uint32_t T = H1(Ld(IN+i, 7), hbv[hbi]);
                if (T == S && i != S2) {
                    printf("take2 COLLIDE hb=%u i=%u\n", hbv[hbi], (unsigned)i);
                    ok = 0; break;
                }
            }
        }
        printf("take2=%d\n", ok);
    }
    printf("layout=%d ", lzmesh_u33_layout(510, 7, 44, e1, e2, &lenB, &lenC, &modes, &bo, &fo));
    printf("lenB=%u lenC=%u modes=0x%x bo=%u fo=%u\n", lenB, lenC, modes, bo, fo);
    printf("keep=%d\n", lzmesh_u7_comp_keep(510, fo, (size_t)fo+10u, 510, 510, bo, 44, 1));
    return 0;
}
