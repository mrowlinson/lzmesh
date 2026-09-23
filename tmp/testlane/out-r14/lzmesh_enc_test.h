/* R14-FULL testlane shim — encode decls transcribed from the lane
 * encoder's public definitions (sibling only, pack9-state). Own-rig. */
#ifndef R14B_LZMESH_ENC_TEST_H
#define R14B_LZMESH_ENC_TEST_H
#include <stddef.h>
#include <stdint.h>
size_t lzmesh_encode(uint8_t *dst, size_t dst_capacity,
                     const uint8_t *src, size_t src_size,
                     void *scratch, int level);
unsigned lzmesh_pack1_selftest_pack1(void);
#endif
