/* t2src probe: OWN harness. dlopen host libcompression, PRNG input, block walk.
 * build: xcrun clang -g -O0 -o t2src_probe t2src_probe.c -ldl
 * usage: ./t2src_probe <n> [seed]        single cell
 *        ./t2src_probe scan <n0> <n1>    nb per n (adjacency hunt)
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t rng;
static uint64_t next64(void) { /* xorshift64* own */
    rng ^= rng >> 12; rng ^= rng << 25; rng ^= rng >> 27;
    return rng * 0x2545F4914F6CDD1DULL;
}

static size_t (*p_enc)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
static size_t (*p_dec)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
static size_t (*p_dsz)(int);
static size_t (*p_esz)(int);

static uint32_t rd32(const uint8_t *p){ return p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24); }
static uint32_t rd16(const uint8_t *p){ return p[0]|(p[1]<<8); }

/* walk blocks. returns nb, fills raws[]/fo[]/bl[]/tags[]; *ok=walk exactness */
static int walk(const uint8_t *e, size_t elen, uint32_t *raws, uint32_t *fo,
                uint32_t *bl, int *tags, int cap, int *ok,
                uint32_t foot[16][5]) {
    size_t o = 0; int nb = 0; *ok = 0;
    while (o < elen && nb < cap) {
        uint8_t t = e[o]; tags[nb] = t;
        if (t == 0xFF) { o++; if (o == elen) *ok = 1; break; }
        if (t == 0x00) {
            if (o + 5 > elen) break;
            uint32_t r = rd32(e + o + 1); raws[nb] = r; fo[nb] = 0; bl[nb] = 0;
            o += 5 + r; nb++;
        } else if (t == 0x01) {
            if (o + 9 > elen) break;
            uint32_t r = rd32(e + o + 1); uint32_t f = rd16(e + o + 5), b = rd16(e + o + 7);
            raws[nb] = r; fo[nb] = f; bl[nb] = b;
            size_t adv = 10 + b;
            if (o + adv > elen) break;
            for (int k = 0; k < 5; k++) foot[nb][k] = rd16(e + o + adv - 10 + 2 * k);
            o += adv; nb++;
        } else break;
    }
    if (o == elen && nb < cap && elen > 0 && e[elen-1] == 0xFF) *ok = 1;
    return nb;
}

static void cell(size_t n, uint64_t seed) {
    uint8_t *in = malloc(n ? n : 1), *enc = malloc(n + 4096), *dec = malloc(n ? n : 1);
    rng = seed;
    for (size_t i = 0; i < n; i++) in[i] = (uint8_t)('A' + next64() % 8);
    size_t el = p_enc(enc, n + 4096, in, n, NULL, 0xE05);
    size_t dl = el ? p_dec(dec, n, enc, el, NULL, 0xE05) : 0;
    int mok = (dl == n && (n == 0 || memcmp(in, dec, n) == 0)) ? 1 : -1;
    uint32_t raws[16] = {0}, fo[16] = {0}, bl[16] = {0}, foot[16][5] = {{0}};
    int tags[16] = {0}, ok = 0, nb = 0;
    if (el) nb = walk(enc, el, raws, fo, bl, tags, 16, &ok, foot);
    printf("CELL n=%zu enc=%zu dec=%zu mok=%d nb=%d walk=%s ds=%zu es=%zu\n",
           n, el, dl, mok, nb, ok ? "OK" : "BAD", p_dsz(0xE05), p_esz(0xE05));
    for (int i = 0; i < nb; i++) {
        if (tags[i] == 0x00) printf("  b%d raw tag00 raw=%u\n", i, raws[i]);
        else printf("  b%d tag%02x raw=%u fo=%u blen=%u modes=%u tok=%u len=%u lit=%u dist=%u\n",
                    i, tags[i], raws[i], fo[i], bl[i], foot[i][0], foot[i][1],
                    foot[i][2], foot[i][3], foot[i][4]);
    }
    fflush(stdout);
    free(in); free(enc); free(dec);
}

int main(int argc, char **argv) {
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s\n", dlerror()); return 2; }
    p_enc = dlsym(h, "compression_encode_buffer");
    p_dec = dlsym(h, "compression_decode_buffer");
    p_dsz = dlsym(h, "compression_decode_scratch_buffer_size");
    p_esz = dlsym(h, "compression_encode_scratch_buffer_size");
    if (!p_enc || !p_dec || !p_dsz || !p_esz) { fprintf(stderr, "dlsym fail\n"); return 2; }
    if (argc >= 2 && !strcmp(argv[1], "scan")) {
        size_t n0 = atoi(argv[2]), n1 = atoi(argv[3]);
        uint64_t seed = argc >= 5 ? strtoull(argv[4], 0, 0) : 0x12345;
        for (size_t n = n0; n <= n1; n++) {
            /* compact: reuse cell but terse */
            uint8_t *in = malloc(n), *enc = malloc(n + 4096);
            rng = seed;
            for (size_t i = 0; i < n; i++) in[i] = (uint8_t)('A' + next64() % 8);
            size_t el = p_enc(enc, n + 4096, in, n, NULL, 0xE05);
            uint32_t raws[16], fo[16], bl[16], foot[16][5]; int tags[16], ok = 0;
            int nb = el ? walk(enc, el, raws, fo, bl, tags, 16, &ok, foot) : -1;
            printf("n=%zu enc=%zu nb=%d ok=%d", n, el, nb, ok);
            for (int i = 0; i < nb && i < 5; i++) printf(" r%d=%u%s", i, raws[i], tags[i] ? "" : "(R)");
            printf("\n");
            free(in); free(enc);
        }
        return 0;
    }
    size_t n = argc >= 2 ? atoi(argv[1]) : 100;
    uint64_t seed = argc >= 3 ? strtoull(argv[2], 0, 0) : 0x12345;
    cell(n, seed);
    return 0;
}
