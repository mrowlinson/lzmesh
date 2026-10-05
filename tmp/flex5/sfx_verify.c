/* sfx_verify.c — flex5 first-hand F1 differential re-brute (sb0..31 x ssh0..7 x low3-0..7 x 5 w64 = 10240). */
#include <stdint.h>
#include <stdio.h>

static uint32_t d_base(uint32_t sb, uint32_t low3, uint32_t s) {
    uint32_t base = (uint32_t)8 << (sb & 31u);
    return base + (low3 & 7u) + (uint32_t)8 * s - (uint32_t)7;
}
/* F1 fused: t=(8<<sb); d=t+low3+((u32)(((u64)(w64>>ssh)<<3)&(t-8)))-7 */
static uint32_t d_f1(uint32_t sb, uint32_t low3, uint64_t w64, uint32_t ssh) {
    uint64_t t = (uint64_t)((uint32_t)8 << (sb & 31u));
    uint64_t m = ((((w64 >> ssh) << 3) & (t - (uint64_t)8)));
    return (uint32_t)t + (low3 & 7u) + (uint32_t)m - (uint32_t)7;
}

int main(void) {
    static const uint64_t pats[5] = {0x0000000000000000ULL, 0xFFFFFFFFFFFFFFFFULL,
                                     0xAAAAAAAAAAAAAAAAULL, 0x123456789ABCDEF0ULL,
                                     0x00000000FFFFFFFFULL};
    long n = 0, bad = 0;
    uint32_t sb, ssh, low3;
    int p;
    for (sb = 0; sb < 32; sb++)
        for (ssh = 0; ssh < 8; ssh++)
            for (low3 = 0; low3 < 8; low3++)
                for (p = 0; p < 5; p++) {
                    uint64_t w = pats[p];
                    uint32_t s = (uint32_t)(w >> ssh) & (((uint32_t)1 << sb) - 1u);
                    /* note: sb=0 -> mask 0 -> s=0 (matches guarded tip: suffix init 0) */
                    uint32_t a = d_base(sb, low3, s);
                    uint32_t b = d_f1(sb, low3, w, ssh);
                    n++;
                    if (a != b) {
                        if (bad < 10)
                            printf("MISS sb=%u ssh=%u low3=%u pat=%d: base=%08x f1=%08x\n",
                                   sb, ssh, low3, p, a, b);
                        bad++;
                    }
                }
    printf("n=%ld bad=%ld\n", n, bad);
    return bad != 0;
}
