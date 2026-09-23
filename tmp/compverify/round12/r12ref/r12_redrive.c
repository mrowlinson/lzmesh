/* R12 redrive harness: decode stdin-hex with byte cap.
 * Decoded bytes -> stdout; "ret=N" -> stderr. scratch=NULL (lib allocs).
 * Built twice: vs impldec/lzmesh_dec.c (lane) and vs scratch-tree dec (B).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "lzmesh.h"

static int hxval(int c)
{
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    if (c >= 'A' && c <= 'F') return c - 'A' + 10;
    return -1;
}

int main(int argc, char **argv)
{
    size_t cap, n = 0;
    unsigned char *in, *out;
    char *hex;
    size_t hn = 0, hcap = 1 << 20;
    int c, ret;
    if (argc != 2) { fprintf(stderr, "usage: r12_redrive CAP < hex\n"); return 2; }
    cap = (size_t)strtoul(argv[1], NULL, 10);
    hex = malloc(hcap);
    if (!hex) return 3;
    while ((c = getchar()) != EOF) {
        if (c == ' ' || c == '\n' || c == '\t' || c == '\r') continue;
        if (hxval(c) < 0) { fprintf(stderr, "badhex\n"); return 4; }
        if (hn + 1 >= hcap) { hcap *= 2; hex = realloc(hex, hcap); if (!hex) return 3; }
        hex[hn++] = (char)c;
    }
    if (hn % 2) { fprintf(stderr, "oddhex\n"); return 4; }
    n = hn / 2;
    in = malloc(n ? n : 1);
    if (!in) return 3;
    for (size_t i = 0; i < n; i++)
        in[i] = (unsigned char)((hxval(hex[2 * i]) << 4) | hxval(hex[2 * i + 1]));
    free(hex);
    out = malloc(cap ? cap : 1);
    if (!out) return 3;
    ret = (int)lzmesh_decode(out, cap, in, n, NULL);
    if (ret > 0) {
        if (fwrite(out, 1, (size_t)ret, stdout) != (size_t)ret) return 5;
    }
    fprintf(stderr, "ret=%d\n", ret);
    free(in);
    free(out);
    return 0;
}
