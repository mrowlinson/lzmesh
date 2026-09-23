// dcprobe.c — own minimal harness (link -lcompression). Spins decode for lldb attach.
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint8_t in[1 << 20], enc[1 << 21], dec[1 << 20];
int main(int argc, char **argv) {
    int spin = argc > 1 ? atoi(argv[1]) : 1;
    size_t n = sizeof in;
    memset(in, 'A', n);
    for (int i = 0; i < n; i += 97) in[i] = (uint8_t)(i * 31 + 7);
    size_t e = compression_encode_buffer(enc, sizeof enc, in, n, NULL, COMPRESSION_LZMESH);
    if (!e) { fprintf(stderr, "enc0\n"); return 1; }
    for (int s = 0; s < spin; s++) {
        size_t d = compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH);
        if (d != n || memcmp(in, dec, n)) { fprintf(stderr, "mismatch s=%d d=%zu\n", s, d); return 1; }
    }
    fprintf(stderr, "ok enc=%zu spin=%d\n", e, spin);
    if (getenv("DC_SPIN")) { for (;;) { compression_decode_buffer(dec, sizeof dec, enc, e, NULL, COMPRESSION_LZMESH); } }
    return 0;
}
