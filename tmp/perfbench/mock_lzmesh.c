// mock_lzmesh.c — zeros mock DUT implementing the lzmesh_ API shape.
// Every output byte is zero; sizes echo input. Wrong on purpose: proves the
// harness times the DUT path end-to-end AND detects byte mismatch.
#include <string.h>

#include "lzmesh.h"

size_t lzmesh_encode(uint8_t *dst, size_t dst_capacity,
                     const uint8_t *src, size_t src_size,
                     void *scratch, int level) {
    (void)src;
    (void)scratch;
    (void)level;
    size_t n = src_size < dst_capacity ? src_size : dst_capacity;
    memset(dst, 0, n);
    return n;
}

size_t lzmesh_decode(uint8_t *dst, size_t dst_capacity,
                     const uint8_t *src, size_t src_size,
                     void *scratch) {
    (void)src;
    (void)scratch;
    size_t n = src_size < dst_capacity ? src_size : dst_capacity;
    memset(dst, 0, n);
    return n;
}

size_t lzmesh_encode_scratch_size(int level) {
    (void)level;
    return 4096;
}

size_t lzmesh_decode_scratch_size(void) {
    return 4096;
}

size_t lzmesh_decoded_size(const uint8_t *src, size_t src_size) {
    (void)src;
    return src_size;
}
