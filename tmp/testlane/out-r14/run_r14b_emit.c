/* r14 emit dumper: emit stdin bytes via lzmesh_encode (0xE01) to stdout. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include "lzmesh_enc_test.h"
static uint8_t IN[65536], EMIT[131072];
int main(void) {
    size_t nn = fread(IN, 1, sizeof IN, stdin), w;
    if (ferror(stdin)) return 2;
    fprintf(stderr, "selftest_pack1=%u\n", lzmesh_pack1_selftest_pack1());
    w = lzmesh_encode(EMIT, sizeof EMIT, IN, nn, NULL, 0xE01);
    if (w == 0 || fwrite(EMIT, 1, w, stdout) != w) return 1;
    fprintf(stderr, "in=%u emit=%u\n", (unsigned)nn, (unsigned)w);
    return 0;
}
