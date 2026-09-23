#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc, char **argv) {
    unsigned sel; sscanf(argv[1], "%x", &sel);
    FILE *f = fopen(argv[2], "rb");
    fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *in = malloc(n?n:1);
    if (n) fread(in,1,n,f); fclose(f);
    size_t cap = n + 131072;
    uint8_t *enc = malloc(cap);
    size_t e = compression_encode_buffer(enc, cap, in, n, NULL, (compression_algorithm)sel);
    fwrite(enc,1,e,stdout);
    return 0;
}
