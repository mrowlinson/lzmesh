/* port_cli (decbattery) — decode-only battery shim over lzmesh_decode.
 *
 * CLI contract (tests/battery/README.md):
 *   port_cli enc <selector-hex>   -> exit 10 (no encoder in this lane yet)
 *   port_cli dec <selector-hex>   stdin: coded bytes, stdout: decoded bytes
 *   exit 0 success / 10 codec-returned-0 / 2 harness error.
 *
 * Decode-only cross-test: Apple oracle encodes, this CLI decodes via the
 * port's lzmesh_decode. Selector ignored (one decoder handles all levels).
 * got==0 maps to exit 10, same rule as oracle_probe, so empty-output
 * decodes read as agreement on both sides.
 *
 * Build: cc -O2 -std=c11 -Wall -Wextra -I<portrepo>/include -o port_cli
 *        port_cli.c lzmesh_dec.o
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "lzmesh.h"

#define EXIT_REFUSED 10

static uint8_t *read_all(size_t *len_out) {
    size_t cap = 1 << 16, len = 0;
    uint8_t *b = (uint8_t *)malloc(cap);
    size_t n;
    if (!b) return NULL;
    while ((n = fread(b + len, 1, cap - len, stdin)) > 0) {
        len += n;
        if (len == cap) {
            cap *= 2;
            uint8_t *nb = (uint8_t *)realloc(b, cap);
            if (!nb) { free(b); return NULL; }
            b = nb;
        }
    }
    *len_out = len;
    return b;
}

int main(int argc, char **argv) {
    const char *ds;
    size_t in_len = 0, out_cap, got;
    uint8_t *in, *out;

    if (argc != 3 || (strcmp(argv[1], "enc") && strcmp(argv[1], "dec")))
        return 2;
    if (!strcmp(argv[1], "enc"))
        return EXIT_REFUSED; /* encoder lane still building */

    ds = getenv("DECODE_SIZE");
    if (!ds) { fprintf(stderr, "DECODE_SIZE required for dec\n"); return 2; }
    out_cap = (size_t)strtoull(ds, NULL, 10);
    if (out_cap == 0) out_cap = 1;

    in = read_all(&in_len);
    if (!in) return 2;
    out = (uint8_t *)malloc(out_cap ? out_cap : 1);
    if (!out) { free(in); return 2; }

    got = lzmesh_decode(out, out_cap, in, in_len, NULL);
    free(in);
    if (got == 0) { free(out); return EXIT_REFUSED; }
    if (fwrite(out, 1, got, stdout) != got) { free(out); return 2; }
    free(out);
    return 0;
}
