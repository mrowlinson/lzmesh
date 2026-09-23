/* scratch_probe.c — print enc/dec scratch sizes per selector. Usage: scratch_probe <selhex>... */
#include <compression.h>
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv) {
    for (int i = 1; i < argc; i++) {
        unsigned sel = 0;
        if (sscanf(argv[i], "%x", &sel) != 1) { printf("%s: bad\n", argv[i]); continue; }
        size_t e = compression_encode_scratch_buffer_size((compression_algorithm)sel);
        size_t d = compression_decode_scratch_buffer_size((compression_algorithm)sel);
        printf("sel=0x%x enc_scratch=%zu dec_scratch=%zu\n", sel, e, d);
    }
    return 0;
}
