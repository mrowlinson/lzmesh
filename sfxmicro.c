// T1 SFX micro-probe: baseline vs F1 (mask+dist fold) vs F2 (double-shift).
// Mirrors dec L2550/L375 exact expressions. Semantic check + -S op census.
#include <stdint.h>
#include <stdio.h>

__attribute__((noinline)) uint32_t sfx_base(uint64_t w64, uint32_t ssh,
                                            uint32_t sb, uint32_t low3) {
    uint32_t suffix =
        (uint32_t)(w64 >> ssh) & (((uint32_t)1 << sb) - (uint32_t)1);
    uint32_t base = (uint32_t)8 << (sb & (uint32_t)31);
    return base + (low3 & (uint32_t)7) + (uint32_t)8 * suffix - (uint32_t)7;
}

__attribute__((noinline)) uint32_t sfx_f1(uint64_t w64, uint32_t ssh,
                                          uint32_t sb, uint32_t low3) {
    uint32_t t = (uint32_t)8 << (sb & (uint32_t)31);
    uint64_t v = w64 >> ssh;
    uint32_t x = (uint32_t)((v << 3) & (uint64_t)(t - (uint32_t)8));
    return t + (low3 & (uint32_t)7) + x - (uint32_t)7;
}

__attribute__((noinline)) uint32_t sfx_f2(uint64_t w64, uint32_t ssh,
                                          uint32_t sb, uint32_t low3) {
    uint32_t v = (uint32_t)(w64 >> ssh);
    uint32_t suffix = (v << (32u - sb)) >> (32u - sb);
    uint32_t base = (uint32_t)8 << (sb & (uint32_t)31);
    return base + (low3 & (uint32_t)7) + (uint32_t)8 * suffix - (uint32_t)7;
}

int main(void) {
    // sb 0..31 x ssh 0..7 x low3 0..7 x 5 w64 patterns (incl wrap-arm sb>=29).
    static const uint64_t pats[5] = {
        0xFEDCBA9876543210ULL, 0xFFFFFFFFFFFFFFFFULL, 0x0000000000000001ULL,
        0x8000000080000001ULL, 0x123456789ABCDEF0ULL,
    };
    unsigned bad1 = 0, bad2 = 0, n = 0;
    for (uint32_t sb = 0; sb <= 31; sb++) {
        for (uint32_t ssh = 0; ssh <= 7; ssh++) {
            for (uint32_t l3 = 0; l3 <= 7; l3++) {
                for (int p = 0; p < 5; p++) {
                    uint32_t b = sfx_base(pats[p], ssh, sb, l3);
                    if (sfx_f1(pats[p], ssh, sb, l3) != b)
                        bad1++;
                    if (sfx_f2(pats[p], ssh, sb, l3) != b)
                        bad2++;
                    n++;
                }
            }
        }
    }
    printf("n=%u f1_mismatch=%u f2_mismatch=%u\n", n, bad1, bad2);
    return 0;
}
