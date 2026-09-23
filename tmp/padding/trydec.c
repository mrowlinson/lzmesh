// trydec: decode enc file, compare to raw file. exit 0=match,1=mismatch/fail
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint8_t *readfile(const char *path, size_t *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
    if (n < 0) n = 0;
    uint8_t *p = (uint8_t*)malloc((n? (size_t)n:1));
    if (n && fread(p,1,(size_t)n,f)!=(size_t)n) { fclose(f); free(p); return NULL; }
    fclose(f); *out_n = (size_t)n; return p;
}
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr,"usage: trydec enc raw [selhex]\n"); return 2; }
    int sel = 0xE05;
    if (argc >= 4) sel = (int)strtol(argv[3], NULL, 16);
    size_t en=0, rn=0;
    uint8_t *enc = readfile(argv[1], &en);
    uint8_t *raw = readfile(argv[2], &rn);
    if (!enc || !raw) { printf("READFAIL\n"); return 1; }
    uint8_t *dec = (uint8_t*)malloc(rn?rn:1);
    size_t d = compression_decode_buffer(dec, rn, enc, en, NULL, (compression_algorithm)sel);
    if (d != rn) { printf("LEN d=%zu raw=%zu enc=%zu\n", d, rn, en); return 1; }
    if (memcmp(dec, raw, rn)!=0) {
        size_t i=0; while(i<rn && dec[i]==raw[i]) i++;
        printf("CONTENT firstdiff=%zu d=%zu raw=%zu\n", i, d, rn);
        return 1;
    }
    printf("OK d=%zu\n", d);
    return 0;
}
