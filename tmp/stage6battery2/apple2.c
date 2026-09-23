/* apple2.c — own Apple harness (public compression.h only). MEASURED via Apple oracle. */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint8_t *readfile(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror("fopen"); exit(1); }
    fseek(f, 0, SEEK_END); long s = ftell(f); fseek(f, 0, SEEK_SET);
    if (s < 0) s = 0;
    uint8_t *b = malloc(s ? s : 1);
    if (s && fread(b, 1, s, f) != (size_t)s) { perror("fread"); exit(1); }
    fclose(f); *n = s; return b;
}
static void writefile(const char *p, uint8_t *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror("fopen out"); exit(1); }
    if (n && fwrite(b, 1, n, f) != n) { perror("fwrite"); exit(1); }
    fclose(f);
}
static void usage(void) {
    fprintf(stderr, "usage: apple2 enc <selhex> <in> <out> [cap]\n");
    fprintf(stderr, "       apple2 dec <selhex> <in> <out> <cap>\n");
    fprintf(stderr, "       apple2 decfull <selhex> <in> <out> <capmax>\n");
    fprintf(stderr, "       apple2 escratch <selhex>\n");
    fprintf(stderr, "       apple2 dscratch <selhex>\n");
    exit(2);
}
int main(int argc, char **argv) {
    if (argc < 2) usage();
    if (!strcmp(argv[1], "escratch") && argc == 3) {
        compression_algorithm a = (compression_algorithm)strtoul(argv[2], 0, 0);
        printf("%zu\n", compression_encode_scratch_buffer_size(a));
        return 0;
    }
    if (!strcmp(argv[1], "dscratch") && argc == 3) {
        compression_algorithm a = (compression_algorithm)strtoul(argv[2], 0, 0);
        printf("%zu\n", compression_decode_scratch_buffer_size(a));
        return 0;
    }
    if (!strcmp(argv[1], "enc") && (argc == 5 || argc == 6)) {
        compression_algorithm a = (compression_algorithm)strtoul(argv[2], 0, 0);
        size_t sn; uint8_t *src = readfile(argv[3], &sn);
        size_t cap = (argc == 6) ? strtoul(argv[5], 0, 0) : (sn + 65536 + 16);
        if (cap == 0) cap = 1; /* avoid zero-malloc edge; still pass 0 size */
        size_t passcap = (argc == 6) ? strtoul(argv[5], 0, 0) : (sn + 65536 + 16);
        uint8_t *dst = malloc(passcap ? passcap : 1);
        memset(dst, 0xA5, passcap ? passcap : 1);
        size_t r = compression_encode_buffer(dst, passcap, src, sn, NULL, a);
        (void)cap;
        writefile(argv[4], dst, r);
        printf("%zu\n", r);
        return 0;
    }
    if (!strcmp(argv[1], "dec") && argc == 6) {
        compression_algorithm a = (compression_algorithm)strtoul(argv[2], 0, 0);
        size_t sn; uint8_t *src = readfile(argv[3], &sn);
        size_t cap = strtoul(argv[5], 0, 0);
        uint8_t *dst = malloc(cap ? cap : 1);
        memset(dst, 0xA5, cap ? cap : 1);
        size_t r = compression_decode_buffer(dst, cap, src, sn, NULL, a);
        writefile(argv[4], dst, r);
        printf("%zu\n", r);
        return 0;
    }
    if (!strcmp(argv[1], "decfull") && argc == 6) {
        compression_algorithm a = (compression_algorithm)strtoul(argv[2], 0, 0);
        size_t sn; uint8_t *src = readfile(argv[3], &sn);
        size_t cap = strtoul(argv[5], 0, 0);
        uint8_t *dst = malloc(cap ? cap : 1);
        memset(dst, 0xA5, cap ? cap : 1);
        size_t r = compression_decode_buffer(dst, cap, src, sn, NULL, a);
        writefile(argv[4], dst, r);
        printf("%zu\n", r);
        return 0;
    }
    usage();
    return 2;
}
