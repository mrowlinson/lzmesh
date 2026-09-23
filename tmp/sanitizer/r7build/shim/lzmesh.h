/* Mechanical build shim for pack7 sweep (stdint/stddef/string + decls only). */
#ifndef PACK7_LZMESH_H
#define PACK7_LZMESH_H
#include <stddef.h>
#include <stdint.h>
size_t lzmesh_encode(uint8_t *dst, size_t dst_capacity,
                     const uint8_t *src, size_t src_size,
                     void *scratch, int level);
unsigned lzmesh_pack1_selftest_pack1(void);
unsigned lzmesh_pack1_lengths(const uint32_t *freq, unsigned nsym,
    unsigned maxlen, uint8_t *lens);
#endif
