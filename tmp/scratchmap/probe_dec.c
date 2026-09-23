/* scratchmap probe_dec: decode with poisoned scratch, dump pre/post bins.
 * re-derived harness, own code. usage:
 *   probe_dec <enc_file> <poison_hex> <out_prefix>
 * writes: <out_prefix>.scratch_pre.bin, <out_prefix>.scratch_post.bin,
 *         <out_prefix>.dec.bin, prints sizes + return code.
 * marker decode_done() exists for lldb breakpoint (post-dump point).
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

uint8_t *g_scratch = NULL;
size_t g_scratch_size = 0;

__attribute__((noinline)) void decode_done(void) {
    /* lldb breakpoint here: scratch fully written, still live */
    asm volatile("" ::: "memory");
}

static uint32_t rd32le(const uint8_t *p) {
    return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}
static uint16_t rd16le(const uint8_t *p) { return (uint16_t)p[0] | ((uint16_t)p[1] << 8); }

/* block walk per container: sum decoded_size to size dst. returns 0 on bad tag. */
static size_t walk_decoded_total(const uint8_t *src, size_t slen, size_t *nblocks) {
    size_t pos = 0, total = 0, nb = 0;
    while (pos < slen) {
        uint8_t tag = src[pos];
        if (tag == 0xFF) { pos += 1; break; }
        else if (tag == 0x00) {
            if (pos + 5 > slen) return 0;
            uint32_t ds = rd32le(src + pos + 1);
            total += ds; nb++;
            pos += 5 + ds;
        } else if (tag == 0x01) {
            if (pos + 9 > slen) return 0;
            uint32_t ds = rd32le(src + pos + 1);
            uint16_t foff = rd16le(src + pos + 7);
            total += ds; nb++;
            pos += (size_t)foff + 10;
        } else {
            return 0;
        }
        if (pos > slen) return 0;
    }
    if (nblocks) *nblocks = nb;
    return total;
}

static int write_file(const char *path, const uint8_t *data, size_t len) {
    FILE *f = fopen(path, "wb");
    if (!f) { perror(path); return -1; }
    if (len && fwrite(data, 1, len, f) != len) { perror("fwrite"); fclose(f); return -1; }
    fclose(f);
    return 0;
}

static uint8_t *read_file(const char *path, size_t *len_out) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror(path); return NULL; }
    fseek(f, 0, SEEK_END);
    long L = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (L < 0) { fclose(f); return NULL; }
    uint8_t *b = malloc((size_t)L ? (size_t)L : 1);
    if (!b) { fclose(f); return NULL; }
    if (L && fread(b, 1, (size_t)L, f) != (size_t)L) { perror("fread"); free(b); fclose(f); return NULL; }
    fclose(f);
    *len_out = (size_t)L;
    return b;
}

int main(int argc, char **argv) {
    if (argc != 4) {
        fprintf(stderr, "usage: %s <enc_file> <poison_hex> <out_prefix>\n", argv[0]);
        return 2;
    }
    const char *encpath = argv[1];
    unsigned poison = (unsigned)strtoul(argv[2], NULL, 16);
    const char *prefix = argv[3];

    size_t elen = 0;
    uint8_t *enc = read_file(encpath, &elen);
    if (!enc) return 1;

    size_t nblocks = 0;
    size_t total = walk_decoded_total(enc, elen, &nblocks);
    fprintf(stderr, "enc_len=%zu walk_total=%zu nblocks=%zu\n", elen, total, nblocks);
    size_t dst_cap = total ? total : 1;
    /* guard: allow exact-size dst (spec: undersized truncates silently) */
    uint8_t *dst = malloc(dst_cap ? dst_cap : 1);
    if (!dst) { fprintf(stderr, "malloc dst fail\n"); return 1; }
    memset(dst, 0xCC, dst_cap);

    g_scratch_size = compression_decode_scratch_buffer_size((compression_algorithm)0xE05);
    g_scratch = malloc(g_scratch_size ? g_scratch_size : 1);
    if (!g_scratch) { fprintf(stderr, "malloc scratch fail\n"); return 1; }
    memset(g_scratch, (int)(poison & 0xFF), g_scratch_size);

    {
        char p[1024];
        snprintf(p, sizeof p, "%s.scratch_pre.bin", prefix);
        if (write_file(p, g_scratch, g_scratch_size) != 0) return 1;
    }

    size_t d = compression_decode_buffer(dst, dst_cap, enc, elen, g_scratch,
                                         (compression_algorithm)0xE05);
    decode_done();

    fprintf(stderr, "dec_ret=%zu dst_cap=%zu scratch=%zu poison=0x%02x\n",
            d, dst_cap, g_scratch_size, poison & 0xFF);

    {
        char p[1024];
        snprintf(p, sizeof p, "%s.scratch_post.bin", prefix);
        if (write_file(p, g_scratch, g_scratch_size) != 0) return 1;
        snprintf(p, sizeof p, "%s.dec.bin", prefix);
        size_t wlen = d <= dst_cap ? d : dst_cap;
        if (write_file(p, dst, wlen) != 0) return 1;
    }
    free(enc); free(dst);
    /* keep g_scratch live until exit for lldb post-mortem */
    return 0;
}
