#include <stdio.h>
#include <stdint.h>
// F1 validity brute force: orig vs fused, u32 semantics, sb 1..31
int main(void) {
    uint64_t ys[] = {0, 1, 5, 0xFFFFFFFFull, 0x100000000ull, 0xFFFFFFFFFFFFFFFFull,
                     0x123456789ABCDEF0ull, 0x8000000080000001ull, 0x1FFFFFFF1FFFFFFFull};
    long tot = 0, bad = 0;
    for (uint32_t sb = 1; sb <= 31; sb++) {
        for (unsigned yi = 0; yi < sizeof(ys)/sizeof(ys[0]); yi++) {
            for (uint32_t low3 = 0; low3 < 8; low3++) {
                uint64_t y = ys[yi];
                uint32_t suffix = (uint32_t)y & ((1u << sb) - 1u);
                uint32_t base = 8u << (sb & 31u);
                uint32_t d_orig = base + (low3 & 7u) + 8u * suffix - 7u;
                uint32_t t = 8u << sb;
                uint32_t d_fused = t + low3 + (uint32_t)(((y << 3) & (uint64_t)(t - 8u))) - 7u;
                tot++;
                if (d_orig != d_fused) { bad++; if (bad < 5) printf("MISS sb=%u y=%llx lo=%u o=%x f=%x\n", sb, (unsigned long long)y, low3, d_orig, d_fused); }
            }
        }
    }
    printf("total=%ld bad=%ld => %s\n", tot, bad, bad ? "INVALID" : "VALID");
    return bad != 0;
}
