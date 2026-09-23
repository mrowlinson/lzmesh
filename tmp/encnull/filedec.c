/* filedec.c — fresh-process decode of a file, NULL vs explicit scratch.
 * usage: ./filedec <selector_hex> <infile> <expected_len>
 * decodes infile with NULL scratch and with poisoned explicit scratch,
 * prints hashes + match-vs-each-other. Own code.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t fnv1a(const uint8_t *p, size_t n) {
    uint64_t h = 14695981039346656037ULL;
    for (size_t i = 0; i < n; i++) { h ^= p[i]; h *= 1099511628211ULL; }
    return h;
}

int main(int argc, char **argv) {
    if (argc != 4) { fprintf(stderr, "usage: %s <sel> <infile> <explen>\n", argv[0]); return 2; }
    compression_algorithm algo = (compression_algorithm)strtoul(argv[1], NULL, 0);
    size_t explen = (size_t)strtoull(argv[3], NULL, 0);
    FILE *f = fopen(argv[2], "rb");
    if (!f) { printf("ERROR open\n"); return 2; }
    fseek(f, 0, SEEK_END); long n = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *enc = malloc(n > 0 ? n : 1);
    if (n > 0 && fread(enc, 1, n, f) != (size_t)n) { printf("ERROR read\n"); return 2; }
    fclose(f);
    size_t need = compression_decode_scratch_buffer_size(algo);
    size_t cap = explen ? explen : 1;
    uint8_t *d1 = malloc(cap), *d2 = malloc(cap);
    uint8_t *sc = malloc(need ? need : 1);
    memset(sc, 0xAA, need);
    size_t r1 = compression_decode_buffer(d1, cap, enc, n, NULL, algo);
    size_t r2 = compression_decode_buffer(d2, cap, enc, n, sc, algo);
    uint64_t h1 = (r1 && r1 <= cap) ? fnv1a(d1, r1) : 0;
    uint64_t h2 = (r2 && r2 <= cap) ? fnv1a(d2, r2) : 0;
    int same = (r1 == r2) && (r1 == 0 || memcmp(d1, d2, r1) == 0);
    printf("file=%s enclen=%ld r_null=%zu r_expl=%zu fnv_null=%016llx fnv_expl=%016llx same=%d explen_ok=%d\n",
           argv[2], n, r1, r2, (unsigned long long)h1, (unsigned long long)h2, same, (r1 == explen));
    return 0;
}
