/* sfxmicro_f5.c — flex5 first-hand -O2 -S shape screen (base 2-gen vs F1 1-gen vs bic-floor). */
#include <stdint.h>

uint32_t sfx_base(uint64_t w64, uint32_t ssh, uint32_t sb, uint32_t low3) {
    uint32_t s = (uint32_t)(w64 >> ssh) & (((uint32_t)1 << sb) - (uint32_t)1);
    uint32_t base = (uint32_t)8 << (sb & (uint32_t)31);
    return base + (low3 & (uint32_t)7) + (uint32_t)8 * s - (uint32_t)7;
}

uint32_t sfx_f1(uint64_t w64, uint32_t ssh, uint32_t sb, uint32_t low3) {
    uint64_t t = (uint64_t)((uint32_t)8 << (sb & (uint32_t)31));
    uint64_t m = (((w64 >> ssh) << 3) & (t - (uint64_t)8));
    return (uint32_t)t + (low3 & (uint32_t)7) + (uint32_t)m - (uint32_t)7;
}
