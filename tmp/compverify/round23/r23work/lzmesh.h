/* R12 testlane redrive shim — decls transcribed from the lane decoder's
 * public definitions (allowed read, sibling only). Own-rig. */
#ifndef TESTLANE_LZMESH_H
#define TESTLANE_LZMESH_H
#include <stddef.h>
#include <stdint.h>
size_t lzmesh_decode(uint8_t *dst, size_t dst_capacity, const uint8_t *src,
                     size_t src_size, void *scratch);
size_t lzmesh_decode_scratch_size(void);
size_t lzmesh_decoded_size(const uint8_t *src, size_t src_size);
#endif
