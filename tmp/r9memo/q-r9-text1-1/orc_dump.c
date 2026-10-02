/* orc_dump.c — oracle bytes to stdout (dlopen public API, p22pmu precedent). */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv) {
    int level = atoi(argv[1]);
    const char *path = argv[2];
    FILE *f = fopen(path, "rb");
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t *in = malloc(n), *out = malloc(n * 2 + 1024);
    fread(in, 1, n, f);
    fclose(f);
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    size_t (*E)(uint8_t *, size_t, const uint8_t *, size_t, void *, int) = dlsym(h, "compression_encode_buffer");
    size_t (*SZ)(int) = dlsym(h, "compression_encode_scratch_buffer_size");
    void *sc = malloc(SZ(0xE00 + level));
    size_t m = E(out, n * 2 + 1024, in, n, sc, 0xE00 + level);
    fwrite(out, 1, m, stdout);
    return 0;
}
