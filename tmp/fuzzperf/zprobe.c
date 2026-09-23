/* zprobe.c — minimal zeros-roundtrip probe (frozen port lib + apple). */
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <compression.h>
#include "lzmesh.h"
int main(void) {
    static uint8_t z[65536]; /* zeros */
    static uint8_t blob[131072], dec[65536];
    for (int lv = 0; lv <= 9; lv++) {
        if (lv != 0 && lv != 1 && lv != 5 && lv != 9) continue;
        size_t n = lzmesh_encode(blob, sizeof blob, z, 1024, NULL, lv);
        size_t ds = lzmesh_decoded_size(blob, n);
        size_t m = n ? lzmesh_decode(dec, 1024, blob, n, NULL) : 0;
        size_t am = n ? compression_decode_buffer(dec, 1024, blob, n, NULL, COMPRESSION_LZMESH) : 0;
        printf("L%d encB=%zu sizer=%zu portdec=%zu appledec=%zu head=%02x%02x%02x%02x\n",
               lv, n, ds, m, am, n > 0 ? blob[0] : 0, n > 1 ? blob[1] : 0,
               n > 2 ? blob[2] : 0, n > 3 ? blob[3] : 0);
    }
    /* runs sanity: 512 x 0x41 */
    static uint8_t r[512]; memset(r, 0x41, sizeof r);
    size_t n = lzmesh_encode(blob, sizeof blob, r, sizeof r, NULL, 5);
    size_t m = lzmesh_decode(dec, sizeof r, blob, n, NULL);
    printf("runs512 L5 encB=%zu dec=%zu ok=%d\n", n, m, m == sizeof r && !memcmp(dec, r, sizeof r));
    return 0;
}
