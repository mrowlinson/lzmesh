#include <stdio.h>
#include <stdint.h>
// F2 validity brute force: double-shift extract vs mask extract.
int main(void) {
    uint64_t ys[] = {0, 1, 5, 0xFFFFFFFFull, 0x100000000ull, 0xFFFFFFFFFFFFFFFFull,
                     0x123456789ABCDEF0ull, 0x8000000080000001ull, 0x1FFFFFFF1FFFFFFFull};
    long tot = 0, bad = 0;
    for (uint32_t sb = 1; sb <= 31; sb++) {
        for (unsigned yi = 0; yi < sizeof(ys)/sizeof(ys[0]); yi++) {
            uint64_t y = ys[yi];
            uint32_t o = (uint32_t)y & ((1u << sb) - 1u);
            uint32_t f = (uint32_t)(y << (32u - sb)) >> (32u - sb);
            tot++;
            if (o != f) { bad++; if (bad < 5) printf("MISS sb=%u y=%llx o=%x f=%x\n", sb, (unsigned long long)y, o, f); }
        }
    }
    printf("total=%ld bad=%ld => %s\n", tot, bad, bad ? "INVALID" : "VALID");
    return bad != 0;
}
