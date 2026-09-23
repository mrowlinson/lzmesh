/* R12 testlane redrive: decode each input file, print "<ret> <path>".
 * Usage: redrive_r12 <cap> <outbase> <file>...
 * ret==0: refuse, nothing written. ret>0: ret bytes -> <outbase>.<i>.bin
 * Own-rig, C11, zero oracle/port contact. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh.h"

static int decode_one(const char *path, const char *outbase, int idx,
                      size_t cap) {
    FILE *f = fopen(path, "rb");
    uint8_t *src = NULL;
    uint8_t *dst = NULL;
    size_t n, got, ret;
    long end;
    char outp[1024];
    FILE *o;
    size_t w;
    if (f == NULL) {
        printf("OPENFAIL %s\n", path);
        return 1;
    }
    if (fseek(f, 0, SEEK_END) != 0) {
        fclose(f);
        printf("SEEKFAIL %s\n", path);
        return 1;
    }
    end = ftell(f);
    if (end < 0) {
        fclose(f);
        printf("TELLFAIL %s\n", path);
        return 1;
    }
    n = (size_t)end;
    rewind(f);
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
    if (ret == 0) {
        free(src);
        free(dst);
        return 0;
    }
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
    free(src);
    free(dst);
    if (w != ret) {
        printf("WRITEFAIL %s\n", path);
        return 1;
    }
    return 0;
}

int main(int argc, char **argv) {
    size_t cap;
    int i, rc = 0;
    if (argc < 4) {
        fprintf(stderr, "usage: %s <cap> <outbase> <file>...\n", argv[0]);
        return 2;
    }
    cap = (size_t)strtoul(argv[1], NULL, 10);
    for (i = 3; i < argc; i++) {
        if (decode_one(argv[i], argv[2], i - 3, cap) != 0)
            rc = 1;
    }
    return rc;
}
