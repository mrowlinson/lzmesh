/* gap3 enc stub: gap3_cli runs dec only; satisfy cli_dbg.c link. */
#include <stddef.h>
#include <stdint.h>
size_t lzmesh_encode(uint8_t *dst, size_t cap, const uint8_t *src,
                     size_t len, void *scratch, int level) {
    (void)dst; (void)cap; (void)src; (void)len; (void)scratch; (void)level;
    return 0;
}
size_t lzmesh_encode_scratch_size(int level) {
    (void)level;
    return 1;
}
