/* u34 e5 self-consistency: u33 want/emit L1/5/9 on reconstructed input.
 * Filed params (GAPLOG-pack9): 80B tag01 ds510 bo64 fo69 modes0x0008
 * tc2 lc8 litc44 dc2. No golden bytes in-wall (Q15 walled) -> checks
 * are self-consistency + filed-param match, NOT oracle-identity. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int lzmesh_u33_want(const uint8_t *src, size_t size, int level);
size_t lzmesh_u33_emit(uint8_t *dst, size_t dst_capacity,
    const uint8_t *src, size_t size);

int main(void) {
    static const int lv[3] = { 1, 5, 9 };
    FILE *f;
    uint8_t *v, o[3][128];
    size_t n, ne[3];
    int w[3], k, bad = 0;
    f = fopen("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34/vec_e5r.bin",
        "rb");
    if (!f) {
        printf("e5r: MISSING\n");
        return 1;
    }
    fseek(f, 0, SEEK_END);
    n = (size_t)ftell(f);
    fseek(f, 0, SEEK_SET);
    v = malloc(n);
    if (fread(v, 1, n, f) != n) {
        printf("e5r: READFAIL\n");
        fclose(f);
        free(v);
        return 1;
    }
    fclose(f);
    for (k = 0; k < 3; k++) {
        w[k] = lzmesh_u33_want(v, n, lv[k]);
        memset(o[k], 0xAA, sizeof o[k]);
        ne[k] = w[k] ? lzmesh_u33_emit(o[k], sizeof o[k], v, n) : 0u;
        printf("L%d: want=%d emit=%lu\n", lv[k], w[k],
            (unsigned long)ne[k]);
        if (!w[k] || ne[k] != 80u)
            bad = 1;
    }
    if (ne[0] == 80u) {
        uint32_t ds = (uint32_t)o[0][1] | ((uint32_t)o[0][2] << 8)
            | ((uint32_t)o[0][3] << 16) | ((uint32_t)o[0][4] << 24);
        unsigned bo = (unsigned)o[0][5] | ((unsigned)o[0][6] << 8);
        unsigned fo = (unsigned)o[0][7] | ((unsigned)o[0][8] << 8);
        unsigned modes = (unsigned)o[0][fo] | ((unsigned)o[0][fo + 1] << 8);
        unsigned tc = (unsigned)o[0][fo + 2] | ((unsigned)o[0][fo + 3] << 8);
        unsigned lc = (unsigned)o[0][fo + 4] | ((unsigned)o[0][fo + 5] << 8);
        unsigned litc = (unsigned)o[0][fo + 6]
            | ((unsigned)o[0][fo + 7] << 8);
        unsigned dc = (unsigned)o[0][fo + 8] | ((unsigned)o[0][fo + 9] << 8);
        int ok = (o[0][0] == 0x01 && ds == 510u && bo == 64u && fo == 69u
            && modes == 0x0008u && tc == 2u && lc == 8u && litc == 44u
            && dc == 2u && o[0][79] == 0xff);
        printf("params: tag=%02x ds=%u bo=%u fo=%u modes=%04x tc=%u lc=%u "
               "litc=%u dc=%u end=%02x %s\n",
            o[0][0], ds, bo, fo, modes, tc, lc, litc, dc, o[0][79],
            ok ? "FILED-MATCH" : "MISMATCH");
        if (!ok)
            bad = 1;
    }
    if (ne[0] == 80u && ne[1] == 80u && ne[2] == 80u) {
        int e15 = memcmp(o[0], o[1], 80) == 0;
        int e19 = memcmp(o[0], o[2], 80) == 0;
        printf("level-bytes: L1==L5 %s, L1==L9 %s\n",
            e15 ? "yes" : "NO", e19 ? "yes" : "NO");
        if (!e15 || !e19)
            bad = 1;
    }
    printf("e5r: %s\n", bad ? "BAD" : "SELF-CONSISTENT");
    free(v);
    return bad;
}
