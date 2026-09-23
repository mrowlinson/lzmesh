/* u6x attempt-7 redrive shim lzmesh.h — decls transcribed from
 * tmp/impldec/lzmesh_dec.c public definitions (allowed read). Zero
 * portrepo contact: this file shadows "lzmesh.h" on the include path. */
#ifndef U6X_REDRIVE_LZMESH_H
#define U6X_REDRIVE_LZMESH_H
#include <stddef.h>
#include <stdint.h>
size_t lzmesh_decode(uint8_t *dst, size_t dst_capacity, const uint8_t *src,
                     size_t src_size, void *scratch);
size_t lzmesh_decode_scratch_size(void);
size_t lzmesh_decoded_size(const uint8_t *src, size_t src_size);
#endif
