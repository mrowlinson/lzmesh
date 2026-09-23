/* huffmax_probe.c — own harness, live host codec only.
 * Commands:
 *   enc <infile> <outfile> [level]   — encode with COMPRESSION_LZMESH selector
 *   dec <infile> <outfile>            — decode, print result code
 *   info                              — scratch sizes
 * Build: clang -O2 -o huffmax_probe huffmax_probe.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void *readfile(const char *p, size_t *n) {
    FILE *f = fopen(p, "rb");
    if (!f) { perror(p); exit(1); }
    fseek(f, 0, SEEK_END);
    long s = ftell(f);
    fseek(f, 0, SEEK_SET);
    void *b = malloc(s > 0 ? (size_t)s : 1);
    if (s > 0 && fread(b, 1, (size_t)s, f) != (size_t)s) { perror("fread"); exit(1); }
    fclose(f);
    *n = (size_t)(s > 0 ? s : 0);
    return b;
}
static void writefile(const char *p, const void *b, size_t n) {
    FILE *f = fopen(p, "wb");
    if (!f) { perror(p); exit(1); }
    if (n && fwrite(b, 1, n, f) != n) { perror("fwrite"); exit(1); }
    fclose(f);
}

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "usage: %s {enc|dec|info} ...\n", argv[0]);
        return 2;
    }
    if (!strcmp(argv[1], "info")) {
        printf("dec_scratch_E05=%zu\n",
            compression_decode_scratch_buffer_size((compression_algorithm)0xE05));
        printf("enc_scratch_E05=%zu\n",
            compression_encode_scratch_buffer_size((compression_algorithm)0xE05));
        for (int s = 0xE00; s <= 0xE0F; s++) {
            uint8_t in[64], enc[1024];
            memset(in, 'A', sizeof in);
            size_t e = compression_encode_buffer(enc, sizeof enc, in, sizeof in,
                NULL, (compression_algorithm)s);
            printf("enc_probe_%03X=%zu\n", s, e);
        }
        return 0;
    }
    if (!strcmp(argv[1], "enc")) {
        if (argc < 4) { fprintf(stderr, "enc <in> <out> [level]\n"); return 2; }
        int level = (argc >= 5) ? (int)strtol(argv[4], NULL, 0) : 0xE05;
        size_t n; uint8_t *in = readfile(argv[2], &n);
        size_t cap = n + 65536 + 1024;
        uint8_t *out = malloc(cap);
        size_t e = compression_encode_buffer(out, cap, in, n, NULL,
            (compression_algorithm)level);
        fprintf(stderr, "enc in=%zu out=%zu level=0x%X\n", n, e, level);
        writefile(argv[3], out, e);
        printf("%zu\n", e);
        return 0;
    }
    if (!strcmp(argv[1], "dec")) {
        if (argc < 4) { fprintf(stderr, "dec <in> <out>\n"); return 2; }
        size_t n; uint8_t *in = readfile(argv[2], &n);
        /* oversize dst so truncation-vs-reject is distinguishable */
        size_t cap = 64u * 1024u * 1024u;
        /* cap to 32MB to avoid OOM on this box for big tests */
        if (cap > 33554432u) cap = 33554432u;
        uint8_t *out = malloc(cap);
        memset(out, 0xCC, cap);
        size_t d = compression_decode_buffer(out, cap, in, n, NULL,
            (compression_algorithm)0xE05);
        fprintf(stderr, "dec in=%zu out=%zu\n", n, d);
        /* write min(d,cap) bytes for inspection when nonzero */
        if (d > 0 && d <= cap) writefile(argv[3], out, d);
        else if (d > cap) { writefile(argv[3], out, cap); }
        else { writefile(argv[3], out, 0); }
        printf("%zu\n", d);
        return 0;
    }
    fprintf(stderr, "unknown cmd %s\n", argv[1]);
    return 2;
}
