// oq12 — Q12 query-owned oracle rig (own transcription of q8 oq8 method).
// Usage: oq12 enc <e00|e01|e05|e09>   (stdin raw -> stdout comp, rc 0/10)
//        oq12 dec [cap]               (stdin comp -> stdout raw, rc 0/10; decode==0 -> rc 10, no output)
// Oracle = Apple LZMESH via public <compression.h> buffer API only.
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int read_all(uint8_t **buf, size_t *len) {
    size_t cap = 1 << 16, n = 0;
    uint8_t *p = malloc(cap);
    if (!p) return -1;
    size_t r;
    while ((r = fread(p + n, 1, cap - n, stdin)) > 0) {
        n += r;
        if (n == cap) { cap *= 2; p = realloc(p, cap); if (!p) return -1; }
    }
    *buf = p; *len = n;
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: oq12 enc <sel>|dec [cap]\n"); return 2; }
    uint8_t *in = NULL; size_t inlen = 0;
    if (read_all(&in, &inlen) != 0) return 2;
    if (!strcmp(argv[1], "enc")) {
        if (argc < 3) return 2;
        long sel = strtol(argv[2] + 1, NULL, 16) | 0xE00; // e05 -> 0xE05
        size_t ocap = inlen + 1024 + 16;
        if (ocap < 1024) ocap = 1024;
        uint8_t *out = malloc(ocap);
        size_t n = compression_encode_buffer(out, ocap, in, inlen, NULL,
                                             (compression_algorithm)sel);
        if (n == 0) return 10;
        fwrite(out, 1, n, stdout);
        return 0;
    } else if (!strcmp(argv[1], "dec")) {
        size_t cap = 70000;
        if (argc >= 3) cap = (size_t)strtoul(argv[2], NULL, 10);
        else { const char *e = getenv("DECODE_SIZE"); if (e) cap = (size_t)strtoul(e, NULL, 10); }
        uint8_t *out = malloc(cap ? cap : 1);
        size_t n = compression_decode_buffer(out, cap, in, inlen, NULL,
                                             (compression_algorithm)0xE05);
        if (n == 0) return 10;
        fwrite(out, 1, n, stdout);
        return 0;
    }
    return 2;
}
