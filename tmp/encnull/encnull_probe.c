/* encnull_probe.c — clean-room scratch probe, original code.
 * usage: ./encnull_probe <selector_hex> <input_id> <mode> <out_path>
 * modes enc-*: encode input with scratch variant, write encoded bytes to out_path.
 *   enc-null | enc-zero | enc-poison-aa | enc-poison-55 |
 *   enc-half | enc-double | enc-onebyte | enc-zeromalloc
 * modes dec-*: encode with NULL first, then decode with scratch variant,
 *   write decoded bytes to out_path.
 *   dec-null | dec-zero | dec-poison-aa | dec-half | dec-double | dec-onebyte
 * prints one evidence line (k=v tokens) to stdout.
 * exit 0 = codec call completed (even if codec returned 0).
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define GUARD_SIZE 8192
#define GUARD_BYTE 0xCC

static uint64_t fnv1a(const uint8_t *p, size_t n) {
    uint64_t h = 14695981039346656037ULL;
    for (size_t i = 0; i < n; i++) { h ^= p[i]; h *= 1099511628211ULL; }
    return h;
}

static uint32_t xorshift32(uint32_t *s) {
    uint32_t x = *s; x ^= x << 13; x ^= x >> 17; x ^= x << 5; *s = x; return x;
}

/* deterministic inputs. malloc'd; caller frees. sets *len. NULL on bad id. */
static uint8_t *gen_input(int id, size_t *len) {
    size_t n = 0;
    switch (id) {
        case 0: n = 0; break;
        case 1: n = 1; break;
        case 2: n = 2; break;
        case 3: n = 21; break;
        case 4: n = 22; break;
        case 5: n = 128; break;
        case 6: n = 1024; break;
        case 7: n = 4096; break;
        case 8: n = 16384; break;
        case 9: n = 65536; break;
        case 10: n = 262144; break;
        case 11: n = 1048576; break;
        default: return NULL;
    }
    *len = n;
    uint8_t *b = malloc(n ? n : 1);
    if (!b) return NULL;
    switch (id) {
        case 0: break;
        case 1: b[0] = 'A'; break;
        case 2: b[0] = 'A'; b[1] = 'B'; break;
        case 3: memset(b, 'A', n); break;
        case 4: memset(b, 'A', n); break;
        case 5: for (size_t i = 0; i < n; i++) b[i] = (i & 1) ? 'B' : 'A'; break;
        case 6: memset(b, 0, n); break;
        case 7: { uint32_t s = 0x12345678;
                  for (size_t i = 0; i < n; i++) b[i] = (uint8_t)(xorshift32(&s) & 0xFF); break; }
        case 8: { const char *s = "The quick brown fox jumps over the lazy dog. ";
                  size_t sl = strlen(s);
                  for (size_t i = 0; i < n; i++) b[i] = (uint8_t)s[i % sl]; break; }
        case 9: for (size_t i = 0; i < n; i++) b[i] = (uint8_t)('A' + (i % 16)); break;
        case 10: { memset(b, 0, n / 2); uint32_t s = 0xDEADBEEF;
                   for (size_t i = n / 2; i < n; i++) b[i] = (uint8_t)(xorshift32(&s) & 0xFF); break; }
        case 11: memset(b, 'A', n); break;
    }
    return b;
}

static void hex_prefix(const uint8_t *p, size_t n, char *out, size_t maxb) {
    size_t m = n < maxb ? n : maxb;
    for (size_t i = 0; i < m; i++) sprintf(out + 2 * i, "%02x", p[i]);
    out[2 * m] = 0;
}

static size_t count_diff(const uint8_t *p, size_t n, uint8_t v) {
    size_t c = 0;
    for (size_t i = 0; i < n; i++) if (p[i] != v) c++;
    return c;
}

int main(int argc, char **argv) {
    if (argc != 5) {
        fprintf(stderr, "usage: %s <selector_hex> <input_id> <mode> <out_path>\n", argv[0]);
        return 2;
    }
    unsigned sel = (unsigned)strtoul(argv[1], NULL, 0);
    int iid = atoi(argv[2]);
    const char *mode = argv[3];
    const char *out_path = argv[4];
    compression_algorithm algo = (compression_algorithm)sel;

    size_t src_len = 0;
    uint8_t *src = gen_input(iid, &src_len);
    if (!src) { printf("ERROR bad_input\n"); return 2; }

    size_t enc_need = compression_encode_scratch_buffer_size(algo);
    size_t dec_need = compression_decode_scratch_buffer_size(algo);

    int is_enc = (strncmp(mode, "enc-", 4) == 0);
    int is_dec = (strncmp(mode, "dec-", 4) == 0);
    if (!is_enc && !is_dec) { printf("ERROR bad_mode\n"); return 2; }

    size_t dst_cap = src_len + 65536 + 16;
    if (dst_cap < 65536) dst_cap = 65536;
    uint8_t *dst = malloc(dst_cap);
    if (!dst) return 3;

    /* for dec-*: reference encode with NULL scratch first */
    uint8_t *ref_enc = NULL;
    size_t ref_enc_len = 0;
    int ref_enc_ok = 0;
    if (is_dec) {
        uint8_t *sp = src_len ? src : (uint8_t *)"x";
        ref_enc_len = compression_encode_buffer(dst, dst_cap, sp, src_len, NULL, algo);
        if (ref_enc_len > 0 && ref_enc_len <= dst_cap) {
            ref_enc = malloc(ref_enc_len);
            if (ref_enc) { memcpy(ref_enc, dst, ref_enc_len); ref_enc_ok = 1; }
        } else if (ref_enc_len == 0 && src_len == 0) {
            /* empty input must still produce 1 byte (ff); 0 = failure */
            ref_enc_ok = 0;
        }
    }

    /* scratch setup */
    int use_scratch = 1;
    size_t usable = 0;
    uint8_t poison = 0;
    int zeromalloc = 0;
    if (is_enc) {
        if (strcmp(mode, "enc-null") == 0) use_scratch = 0;
        else if (strcmp(mode, "enc-zero") == 0) { usable = enc_need; poison = 0x00; }
        else if (strcmp(mode, "enc-poison-aa") == 0) { usable = enc_need; poison = 0xAA; }
        else if (strcmp(mode, "enc-poison-55") == 0) { usable = enc_need; poison = 0x55; }
        else if (strcmp(mode, "enc-half") == 0) { usable = enc_need / 2; poison = 0xAA; }
        else if (strcmp(mode, "enc-double") == 0) { usable = enc_need * 2; poison = 0xAA; }
        else if (strcmp(mode, "enc-onebyte") == 0) { usable = 1; poison = 0xCC; }
        else if (strcmp(mode, "enc-zeromalloc") == 0) { zeromalloc = 1; }
        else { printf("ERROR bad_mode\n"); return 2; }
    } else {
        if (strcmp(mode, "dec-null") == 0) use_scratch = 0;
        else if (strcmp(mode, "dec-zero") == 0) { usable = dec_need; poison = 0x00; }
        else if (strcmp(mode, "dec-poison-aa") == 0) { usable = dec_need; poison = 0xAA; }
        else if (strcmp(mode, "dec-half") == 0) { usable = dec_need / 2; poison = 0xAA; }
        else if (strcmp(mode, "dec-double") == 0) { usable = dec_need * 2; poison = 0xAA; }
        else if (strcmp(mode, "dec-onebyte") == 0) { usable = 1; poison = 0xCC; }
        else { printf("ERROR bad_mode\n"); return 2; }
    }

    uint8_t *scratch = NULL;
    uint8_t *guard = NULL;
    uint64_t pre_hash = 0;
    char pre_hex[33] = {0};
    if (zeromalloc) {
        scratch = malloc(0); /* 0-size-nonnull proxy; glibc/macOS return non-null */
        if (!scratch) scratch = (uint8_t *)"z"; /* fallback still non-null */
        /* no guard possible; pre/post meaningless */
    } else if (use_scratch) {
        if (usable == 0) usable = 1; /* degenerateparam guard */
        scratch = malloc(usable + GUARD_SIZE);
        if (!scratch) return 3;
        memset(scratch, poison, usable);
        guard = scratch + usable;
        memset(guard, GUARD_BYTE, GUARD_SIZE);
        pre_hash = fnv1a(scratch, usable);
        hex_prefix(scratch, usable, pre_hex, 16);
    }

    uint64_t src_pre = src_len ? fnv1a(src, src_len) : fnv1a((uint8_t *)"", 0);
    size_t ret = 0;
    uint64_t out_fnv = 0;
    char out_hex[65] = {0};
    int match_same = -1;   /* decode-verify vs original */
    int match_x05 = -1;    /* cross-decode with 0xE05 */
    size_t dec_same_ret = 0, dec_x05_ret = 0;

    if (is_enc) {
        uint8_t *sp = src_len ? src : (uint8_t *)"x";
        ret = compression_encode_buffer(dst, dst_cap, sp, src_len,
                                        zeromalloc ? scratch : (use_scratch ? scratch : NULL),
                                        algo);
        if (ret > 0 && ret <= dst_cap) {
            out_fnv = fnv1a(dst, ret);
            hex_prefix(dst, ret, out_hex, 32);
            FILE *f = fopen(out_path, "wb");
            if (f) { fwrite(dst, 1, ret, f); fclose(f); }
            /* verify: decode with NULL under same selector and under 0xE05 */
            size_t vc = src_len ? src_len : 1;
            uint8_t *vbuf = malloc(vc);
            if (vbuf) {
                dec_same_ret = compression_decode_buffer(vbuf, vc, dst, ret, NULL, algo);
                if (src_len == 0) match_same = (dec_same_ret == 0);
                else match_same = (dec_same_ret == src_len && memcmp(vbuf, src, src_len) == 0);
                dec_x05_ret = compression_decode_buffer(vbuf, vc, dst, ret, NULL,
                                                        (compression_algorithm)0xE05);
                if (src_len == 0) match_x05 = (dec_x05_ret == 0);
                else match_x05 = (dec_x05_ret == src_len && memcmp(vbuf, src, src_len) == 0);
                free(vbuf);
            }
        } else {
            FILE *f = fopen(out_path, "wb");
            if (f) fclose(f);
            out_fnv = 0;
            strcpy(out_hex, "-");
        }
    } else {
        size_t vc = src_len ? src_len : 1;
        uint8_t *vbuf = malloc(vc);
        if (!vbuf) return 3;
        if (ref_enc_ok) {
            ret = compression_decode_buffer(vbuf, vc, ref_enc, ref_enc_len,
                                            use_scratch ? scratch : NULL, algo);
            if (src_len == 0) match_same = (ret == 0);
            else match_same = (ret == src_len && memcmp(vbuf, src, src_len) == 0);
            if (ret > 0 && ret <= vc) {
                out_fnv = fnv1a(vbuf, ret);
                hex_prefix(vbuf, ret, out_hex, 32);
            } else if (ret == 0 && src_len == 0) {
                out_fnv = fnv1a((uint8_t *)"", 0);
                strcpy(out_hex, "(empty)");
            } else {
                strcpy(out_hex, "-");
            }
            FILE *f = fopen(out_path, "wb");
            if (f) { if (ret && ret <= vc) fwrite(vbuf, 1, ret, f); fclose(f); }
            dec_same_ret = ret;
        } else {
            ret = 0;
            strcpy(out_hex, "NOREF");
            FILE *f = fopen(out_path, "wb");
            if (f) fclose(f);
        }
        free(vbuf);
    }

    uint64_t src_post = src_len ? fnv1a(src, src_len) : fnv1a((uint8_t *)"", 0);
    uint64_t post_hash = 0;
    char post_hex[33] = {0};
    long changed = -1;
    long guard_changed = -1;
    if (zeromalloc) {
        /* cannot safely read beyond; report pointer non-null only */
        changed = -2; guard_changed = -2;
    } else if (use_scratch) {
        post_hash = fnv1a(scratch, usable);
        hex_prefix(scratch, usable, post_hex, 16);
        changed = (long)count_diff(scratch, usable, poison);
        guard_changed = (long)count_diff(guard, GUARD_SIZE, GUARD_BYTE);
    }

    printf("sel=0x%X iid=%d in_len=%zu mode=%s enc_need=%zu dec_need=%zu usable=%zu ret=%zu "
           "out_fnv=%016llx out_hex=%s match_same=%d match_x05=%d dec_same_ret=%zu dec_x05_ret=%zu "
           "pre=%016llx post=%016llx pre_hex=%s post_hex=%s changed=%ld guard_changed=%ld ref_enc_len=%zu src_pre=%016llx src_post=%016llx\n",
           sel, iid, src_len, mode, enc_need, dec_need, use_scratch ? usable : 0, ret,
           (unsigned long long)out_fnv, out_hex, match_same, match_x05, dec_same_ret, dec_x05_ret,
           (unsigned long long)pre_hash, (unsigned long long)post_hash,
           use_scratch ? pre_hex : "-",
           (use_scratch && !zeromalloc) ? post_hex : "-",
           changed, guard_changed, ref_enc_len,
           (unsigned long long)src_pre, (unsigned long long)src_post);
    return 0;
}
