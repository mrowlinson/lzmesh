/* pack9 probe: solver lengths on h1 freqs vs golden (throwaway). */
#include <stdio.h>
#include <string.h>
#include <stdint.h>

unsigned lzmesh_pack1_lengths(const uint32_t *freq, unsigned nsym,
    unsigned maxlen, uint8_t *lens);
int lzmesh_u4_build(const uint32_t *freq, unsigned nsym, unsigned maxlen,
    unsigned char *lens, unsigned *idx, uint32_t *items, unsigned char *sel);
size_t lzmesh_u4_build_items_u32(unsigned nsym, unsigned maxlen);
size_t lzmesh_u4_build_sel_bytes(unsigned nsym, unsigned maxlen);

static const char *INH = "010a040c220404201a0604212b260b09260616032314061b1b0a1a180c1c1011182701050e01050604081d1322231e17260e140f250e12011d2a082526061920070c040d030f191f0a270d131715082b021e061d180717161d010907141a0910081b1e02212428190301120d0d0e05242426172b072a1f041b0b022a0f051a011226011e0a0728080b16100527101b2b23110d22052a14280906101d0e28070d161a27100f0e191e2c1c080a13141b050309200512060413112718072204182619121c24070c1b2909022b09030328210c2b1921020b032a172329230223290501280407131f2a0201232a130c20122508071e02280611072b152c2b04170c051505030323252929081d041403052c050a1f071422262c1a0b060501160f010306181c161f05201c151102031f240b13200f181a1e0b1127020d1301270f020d07060406020429050505110a02150d092c271a23022522261f25192103240615252813181c07100b21051f090311041b29172c2408222b100207191206102c0e0a01262c2505190f02011e15130e1b0f1b111c02111d1e0a2421282b2522290a021403151f080c1801220e1216031f181c101503161d07071a241d060121202a0b1a2a2802250c170617200c140307120e24212303211604021c06041c2701200104070b040f2c062927090717201d2c15290114221e06190d16042a0312";

static int hx(char c) {
    if (c >= '0' && c <= '9') return c - '0';
    return c - 'a' + 10;
}

int main(void) {
    uint32_t freq[256] = { 0 };
    uint8_t pl[256];
    unsigned char ul[256];
    unsigned idx[256];
    uint32_t items[9*10*256];
    unsigned char sel[2*10*256];
    size_t i, n = strlen(INH)/2;
    int pr = 0, ur = 0, pd = 0, ud = 0;
    for (i = 0; i < n; i++) {
        unsigned v = (unsigned)(hx(INH[2*i])*16 + hx(INH[2*i+1]));
        freq[v]++;
    }
    printf("items_u32(256,10)=%u sel_bytes=%u\n",
        (unsigned)lzmesh_u4_build_items_u32(256u, 10u),
        (unsigned)lzmesh_u4_build_sel_bytes(256u, 10u));
    pr = (int)lzmesh_pack1_lengths(freq, 256u, 10u, pl);
    ur = lzmesh_u4_build(freq, 256u, 10u, ul, idx, items, sel);
    printf("pack1=%d u4=%d\n", pr, ur);
    /* golden: 01-07:5, 08-1f:6, 20-2c:5, else 0 */
    for (i = 0; i < 256; i++) {
        unsigned g = 0;
        if (i >= 1 && i <= 7) g = 5;
        else if (i >= 8 && i <= 0x1f) g = 6;
        else if (i >= 0x20 && i <= 0x2c) g = 5;
        if (pr && pl[i] != g) {
            if (pd < 12) printf("pack1 DIF sym%02x got%u want%u\n", (unsigned)i, pl[i], g);
            pd++;
        }
        if (ur && ul[i] != g) {
            if (ud < 12) printf("u4 DIF sym%02x got%u want%u\n", (unsigned)i, ul[i], g);
            ud++;
        }
    }
    printf("pack1 ndif=%d u4 ndif=%d\n", pd, ud);
    return 0;
}
