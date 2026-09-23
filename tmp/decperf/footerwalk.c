/* footerwalk — per-block footer mode census. Container knowledge from
 * Part A S2.3/S2.5 only (offsets, footer layout, flag bit fields). Black-box.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);

static uint64_t rng_state;
static uint64_t rng_next(void) {
    uint64_t x = rng_state;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    rng_state = x;
    return x * 0x2545F4914F6CDD1DULL;
}
static void gen_random(uint8_t *b, size_t n, uint64_t seed) {
    rng_state = seed;
    size_t i = 0;
    while (i + 8 <= n) { uint64_t v = rng_next(); memcpy(b + i, &v, 8); i += 8; }
    if (i < n) { uint64_t v = rng_next(); memcpy(b + i, &v, n - i); }
}
static const char *WORDS[] = {
    "the","quick","brown","fox","jumps","over","lazy","dog","apple","codec",
    "stream","block","token","distance","length","window","scratch","buffer",
    "encode","decode","huffman","match","literal","entropy","parser","lazy",
    "header","footer","lane","substream","payload","offset","header","table",
    "compress","decompress","algorithm","throughput","latency","measure","probe",
    "black","white","red","green","blue","seven","eight","nine","zero","north"
};
#define NWORDS (sizeof WORDS / sizeof WORDS[0])
static void gen_text(uint8_t *b, size_t n) {
    size_t pos = 0;
    unsigned long lineno = 0, w = 0;
    while (pos < n) {
        char line[256];
        int L = snprintf(line, sizeof line, "%06lu ", lineno);
        int nw = 6 + (int)(lineno % 9);
        for (int i = 0; i < nw; i++)
            L += snprintf(line + L, sizeof line - (size_t)L, "%s%c",
                           WORDS[(w + i * 7 + lineno) % NWORDS], (i == nw - 1) ? '\n' : ' ');
        w += 3; lineno++;
        size_t take = (size_t)L < n - pos ? (size_t)L : n - pos;
        memcpy(b + pos, line, take);
        pos += take;
    }
}
static void gen_mixed(uint8_t *b, size_t n) {
    uint8_t *tmp = malloc(n);
    gen_text(tmp, n);
    gen_random(b, n, 0xC0FFEE123456789ULL);
    for (size_t off = 0; off < n; off += 8192) {
        size_t take = n - off < 4096 ? n - off : 4096;
        memcpy(b + off, tmp + off, take);
    }
    free(tmp);
}

static uint16_t rd16(const uint8_t *p) { return (uint16_t)(p[0] | (p[1] << 8)); }
static uint32_t rd32(const uint8_t *p) {
    return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}

static const char *MNAMES[] = {"lit", "tok", "len", "dst"};

static void census(enc_fn enc, int lv, size_t n, int corpus, const char *cname) {
    uint8_t *in = malloc(n), *cb = malloc(n + 64);
    if (corpus == 0) gen_text(in, n);
    else if (corpus == 1) memset(in, 0, n);
    else gen_mixed(in, n);
    size_t e = enc(cb, n + 64, in, n, NULL, lv);
    printf("== 0x%X %zu %s enc=%zu ==\n", lv, n, cname, e);
    /* walk */
    size_t pos = 0;
    long mode_hist[4][8]; memset(mode_hist, 0, sizeof mode_hist);
    unsigned long long sum_cnt[4]; memset(sum_cnt, 0, sizeof sum_cnt);
    long nblocks = 0, nraw = 0;
    while (pos < e) {
        uint8_t tag = cb[pos];
        if (tag == 0xFF) break;
        if (tag == 0x00) { pos += 5 + rd32(cb + pos + 1); nblocks++; nraw++; continue; }
        if (tag != 0x01) { printf("BADTAG\n"); break; }
        uint16_t fo = rd16(cb + pos + 7);
        const uint8_t *f = cb + pos + fo;
        uint16_t flags = rd16(f);
        uint16_t cnt[4];
        cnt[1] = rd16(f + 2); cnt[2] = rd16(f + 4);
        cnt[0] = rd16(f + 6); cnt[3] = rd16(f + 8);
        for (int s = 0; s < 4; s++) {
            int m = (flags >> (3 * s)) & 7;
            mode_hist[s][m]++;
            sum_cnt[s] += cnt[s];
        }
        nblocks++;
        pos += (size_t)fo + 10;
    }
    printf("blocks=%ld raw=%ld comp=%ld\n", nblocks, nraw, nblocks - nraw);
    printf("sum_counts lit=%llu tok=%llu len=%llu dst=%llu\n",
           sum_cnt[0], sum_cnt[1], sum_cnt[2], sum_cnt[3]);
    for (int s = 0; s < 4; s++)
        printf("modes-%s RAW=%ld REPEAT=%ld HUFF=%ld other=%ld\n", MNAMES[s],
               mode_hist[s][0], mode_hist[s][1], mode_hist[s][2],
               mode_hist[s][3] + mode_hist[s][4] + mode_hist[s][5] + mode_hist[s][6] + mode_hist[s][7]);
    free(in); free(cb);
}

int main(void) {
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail\n"); return 2; }
    enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
    census(enc, 0xE05, 1048576, 0, "text");
    census(enc, 0xE05, 1048576, 2, "mixed");
    census(enc, 0xE05, 1048576, 1, "zeros");
    census(enc, 0xE00, 1048576, 0, "text");
    census(enc, 0xE05, 16777216, 0, "text16M");
    dlclose(h);
    return 0;
}
