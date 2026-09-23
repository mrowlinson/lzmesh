/* trigger.c — fire many codecs to see if _get_default_nthreads/sysctlbyname ever hits. */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(void) {
    size_t n = 1048576;
    uint8_t *in = malloc(n), *enc = malloc(n + 65536);
    const char *lorem = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. ";
    size_t L = strlen(lorem);
    for (size_t i = 0; i < n; i++) in[i] = (uint8_t)lorem[i % L];
    struct { const char *nm; compression_algorithm a; } al[] = {
        {"lzmesh-L1", 0xE01}, {"lzmesh-L5", 0xE05}, {"lzmesh-L9", 0xE09},
        {"zlib", 0x205}, {"lzma", 0x306}, {"lzfse", 0x801}, {"lzvn", 0x802},
        {"lz4", 0x100}, {"lzbitmap", 0x702},
    };
    for (int i = 0; i < 9; i++) {
        size_t e = compression_encode_buffer(enc, n + 65536, in, n, NULL, al[i].a);
        printf("%s enc=%zu\n", al[i].nm, e);
    }
    return 0;
}
