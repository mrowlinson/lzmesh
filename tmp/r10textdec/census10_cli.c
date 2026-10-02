#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include "lzmesh.h"
void r10c_dump(void);
int main(int argc, char **argv) {
    FILE *f;
    uint8_t *blob = NULL, *dst = NULL;
    size_t cap = 0, n = 0, got = 0, w = 0;
    if (argc != 4) {
        fprintf(stderr, "usage: census10_cli <blob> <cap> <out>\n");
        return 2;
    }
    cap = (size_t)strtoull(argv[2], NULL, 10);
    f = fopen(argv[1], "rb");
    if (f == NULL) { return 2; }
    fseek(f, 0, SEEK_END);
    n = (size_t)ftell(f);
    fseek(f, 0, SEEK_SET);
    blob = (uint8_t *)malloc(n > 0 ? n : 1);
    dst = (uint8_t *)malloc(cap > 0 ? cap : 1);
    if (blob == NULL || dst == NULL) { return 2; }
    got = fread(blob, 1, n, f);
    fclose(f);
    if (got != n) { return 2; }
    w = lzmesh_decode(dst, cap, blob, n, NULL);
    f = fopen(argv[3], "wb");
    if (f == NULL) { return 2; }
    if (w > 0) {
        if (fwrite(dst, 1, w, f) != w) { fclose(f); return 2; }
    }
    fclose(f);
    fprintf(stderr, "WROTE=%lu\n", (unsigned long)w);
    r10c_dump();
    return 0;
}
