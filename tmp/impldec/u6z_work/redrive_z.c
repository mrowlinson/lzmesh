/* u6y lane-decoder redrive: decode files, write outputs, print verdicts.
 * Usage: redrive_y <cap> <outfile> <infile>... ; per row prints
 *   "<ret> <outlen> <infile>"
 * ret 0 = refuse (no output written); else <ret> bytes -> <outfile>.<i>.bin
 * C11 -Wall -Wextra clean. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "lzmesh.h"

static int run_one(const char *path, const char *outbase, int idx, size_t cap) {
    FILE *f;
    uint8_t *src = NULL;
    uint8_t *dst = NULL;
    size_t n = 0;
    size_t got;
    size_t ret;
    char outp[1024];
    f = fopen(path, "rb");
    if (f == NULL) {
        printf("OPENFAIL %s\n", path);
        return 1;
    }
    if (fseek(f, 0, SEEK_END) != 0) {
        fclose(f);
        printf("SEEKFAIL %s\n", path);
        return 1;
    }
    {
        long tell_n = ftell(f);
        if (tell_n < 0) {
            fclose(f);
            printf("TELLFAIL %s\n", path);
            return 1;
        }
        n = (size_t)tell_n;
        rewind(f);
    }
    src = (uint8_t *)malloc(n > 0 ? n : 1);
    dst = (uint8_t *)malloc(cap > 0 ? cap : 1);
    if (src == NULL || dst == NULL) {
        fclose(f);
        free(src);
        free(dst);
        printf("MEMFAIL %s\n", path);
        return 1;
    }
    got = fread(src, 1, n, f);
    fclose(f);
    if (got != n) {
        free(src);
        free(dst);
        printf("READFAIL %s\n", path);
        return 1;
    }
    memset(dst, 0xA5, cap);
    ret = lzmesh_decode(dst, cap, src, n, NULL);
    printf("%lu %s\n", (unsigned long)ret, path);
    if (ret > 0) {
        FILE *o;
        size_t w;
        if (snprintf(outp, sizeof outp, "%s.%d.bin", outbase, idx) < 0) {
            free(src);
            free(dst);
            printf("NAMEFAIL %s\n", path);
            return 1;
        }
        o = fopen(outp, "wb");
        if (o == NULL) {
            free(src);
            free(dst);
            printf("OUTFAIL %s\n", path);
            return 1;
        }
        w = fwrite(dst, 1, ret, o);
        fclose(o);
        if (w != ret) {
            free(src);
            free(dst);
            printf("WRITEFAIL %s\n", path);
            return 1;
        }
    }
    free(src);
    free(dst);
    return 0;
}

int main(int argc, char **argv) {
    size_t cap;
    int i;
    int rc = 0;
    if (argc < 4) {
        fprintf(stderr, "usage: %s <cap> <outbase> <file>...\n", argv[0]);
        return 2;
    }
    cap = (size_t)strtoul(argv[1], NULL, 10);
    for (i = 3; i < argc; i++) {
        if (run_one(argv[i], argv[2], i - 3, cap) != 0) {
            rc = 1;
        }
    }
    return rc;
}
