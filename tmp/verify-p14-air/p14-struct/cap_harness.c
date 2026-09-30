/* cap_harness.c — p14-struct scratch: encode with EXPLICIT cap.
 * usage: cap_harness <level-hex> <file> <cap> <outfile>
 * prints: "rc=<0|10> len=<n> sha=<hex>" (rc 0 iff len>0). */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "lzmesh.h"

int main(int argc, char **argv) {
    FILE *f;
    uint8_t *src, *dst;
    void *scratch;
    size_t slen, cap, n, scratch_sz;
    int level;
    long fsz;
    unsigned long h = 5381;
    size_t i;
    if (argc != 5)
        return 2;
    level = (int)strtol(argv[1], NULL, 0);
    cap = (size_t)strtoul(argv[3], NULL, 0);
    f = fopen(argv[2], "rb");
    if (!f)
        return 2;
    fseek(f, 0, SEEK_END);
    fsz = ftell(f);
    fseek(f, 0, SEEK_SET);
    slen = fsz < 0 ? 0 : (size_t)fsz;
    src = malloc(slen ? slen : 1);
    if (slen && fread(src, 1, slen, f) != slen)
        return 2;
    fclose(f);
    dst = malloc(cap ? cap : 1);
    scratch_sz = lzmesh_encode_scratch_size(level);
    scratch = malloc(scratch_sz ? scratch_sz : 1);
    if (!dst || !scratch)
        return 2;
    n = lzmesh_encode(dst, cap, src, slen, scratch, level);
    if (n > 0) {
        f = fopen(argv[4], "wb");
        if (!f)
            return 2;
        if (fwrite(dst, 1, n, f) != n)
            return 2;
        fclose(f);
        for (i = 0; i < n; i++)
            h = h * 33 + dst[i];
    }
    printf("rc=%d len=%zu sha=%lx\n", n > 0 ? 0 : 10, n, h);
    return 0;
}
