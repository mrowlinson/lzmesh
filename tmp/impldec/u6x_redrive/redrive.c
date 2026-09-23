/* u6x attempt-7 lane-decoder redrive: feed real .bins to lzmesh_decode.
 * Usage: redrive <cap> <file>... ; prints "<ret> <file>" per row.
 * ret 0 = refuse, else bytes written. C11 -Wall -Wextra clean. */
#include <stdio.h>
#include <stdlib.h>
#include "lzmesh.h"

static int run_one(const char *path, size_t cap) {
    FILE *f;
    uint8_t *src = NULL;
    uint8_t *dst = NULL;
    size_t n = 0;
    size_t got;
    size_t ret;
    f = fopen(path, "rb");
    if (f == NULL) {
        printf("OPENFAIL %s\n", path);
        return 1;
    }
    {
        long tell_n;
        if (fseek(f, 0, SEEK_END) != 0) {
            fclose(f);
            printf("SEEKFAIL %s\n", path);
            return 1;
        }
        tell_n = ftell(f);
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
    {
        size_t i;
        for (i = 0; i < cap; i++) {
            dst[i] = (uint8_t)0xA5;
        }
    }
    ret = lzmesh_decode(dst, cap, src, n, NULL);
    printf("%lu %s\n", (unsigned long)ret, path);
    free(src);
    free(dst);
    return 0;
}

int main(int argc, char **argv) {
    size_t cap;
    int i;
    int rc = 0;
    if (argc < 3) {
        fprintf(stderr, "usage: %s <cap> <file>...\n", argv[0]);
        return 2;
    }
    cap = (size_t)strtoul(argv[1], NULL, 10);
    for (i = 2; i < argc; i++) {
        if (run_one(argv[i], cap) != 0) {
            rc = 1;
        }
    }
    return rc;
}
