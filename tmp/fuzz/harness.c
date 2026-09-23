// lzmesh_fuzz harness — clean-room, own walk + roundtrip check.
// Provenance: walk derived from KICKOFF-CLEANROOM.md black-box block-walk
// paragraph [MEASURED] + docs/02 S2.8 pseudocode (Part A, allowed lines).
// API signatures from Apple SDK compression.h [APPLE-DOC].
// No other LZMESH sources consulted.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <compression.h>

#define ALGO ((compression_algorithm)0xE05)

static uint32_t rd32le(const uint8_t *p) {
    return (uint32_t)p[0] | ((uint32_t)p[1] << 8) |
           ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}
static uint32_t rd16le(const uint8_t *p) {
    return (uint32_t)p[0] | ((uint32_t)p[1] << 8);
}

// Walk result codes
typedef struct {
    int ok;              // 1 pass
    char reason[128];    // fail reason
    size_t blocks;
    size_t raw_blocks;
    size_t comp_blocks;
    size_t sum;
    size_t term_pos;     // position of FF
} walk_t;

// Own block walk. Returns ok=1 iff:
// - tags in {00,01,FF}, advances exactly, sum==orig_len,
// - FF lands on final byte, zero trailing.
static walk_t walk_exact(const uint8_t *s, size_t n, const uint8_t *orig,
                         size_t orig_len) {
    walk_t w;
    memset(&w, 0, sizeof w);
    size_t pos = 0, sum = 0, blocks = 0, raws = 0, comps = 0;
    if (n == 0) {
        w.ok = 0;
        snprintf(w.reason, sizeof w.reason, "empty-stream");
        return w;
    }
    while (1) {
        if (pos >= n) {
            snprintf(w.reason, sizeof w.reason, "overrun pos=%zu n=%zu",
                     pos, n);
            return w;
        }
        uint8_t tag = s[pos];
        if (tag == 0xFF) {
            w.term_pos = pos;
            if (pos != n - 1) {
                snprintf(w.reason, sizeof w.reason,
                         "FF-not-final pos=%zu n=%zu", pos, n);
                return w;
            }
            if (sum != orig_len) {
                snprintf(w.reason, sizeof w.reason,
                         "sum-mismatch sum=%zu orig=%zu", sum, orig_len);
                return w;
            }
            w.ok = 1;
            w.blocks = blocks;
            w.raw_blocks = raws;
            w.comp_blocks = comps;
            w.sum = sum;
            return w;
        } else if (tag == 0x00) {
            if (pos + 5 > n) {
                snprintf(w.reason, sizeof w.reason,
                         "raw-trunc-hdr pos=%zu n=%zu", pos, n);
                return w;
            }
            uint32_t raw = rd32le(s + pos + 1);
            if (raw == 0) {
                snprintf(w.reason, sizeof w.reason,
                         "raw-zero-size pos=%zu", pos);
                return w;
            }
            if (pos + 5 + (size_t)raw + 1 > n) {
                snprintf(w.reason, sizeof w.reason,
                         "raw-overrun pos=%zu raw=%u n=%zu", pos, raw, n);
                return w;
            }
            // stored payload byte-identical to corresponding input slice
            if (sum + (size_t)raw > orig_len) {
                snprintf(w.reason, sizeof w.reason,
                         "raw-sum-overflow sum=%zu raw=%u orig=%zu", sum,
                         raw, orig_len);
                return w;
            }
            if (orig != NULL && orig_len > 0) {
                if (memcmp(s + pos + 5, orig + sum, raw) != 0) {
                    snprintf(w.reason, sizeof w.reason,
                             "raw-payload-mismatch pos=%zu", pos);
                    return w;
                }
            }
            sum += (size_t)raw;
            pos += 5 + (size_t)raw;
            blocks++;
            raws++;
        } else if (tag == 0x01) {
            if (pos + 9 > n) {
                snprintf(w.reason, sizeof w.reason,
                         "comp-trunc-hdr pos=%zu n=%zu", pos, n);
                return w;
            }
            uint32_t dec = rd32le(s + pos + 1);
            uint32_t bit_off = rd16le(s + pos + 5);
            uint32_t foot_off = rd16le(s + pos + 7);
            if (dec == 0) {
                snprintf(w.reason, sizeof w.reason,
                         "comp-zero-dec pos=%zu", pos);
                return w;
            }
            if (bit_off < 9) {
                snprintf(w.reason, sizeof w.reason,
                         "comp-bit_off<9 pos=%zu v=%u", pos, bit_off);
                return w;
            }
            if (bit_off > foot_off) {
                snprintf(w.reason, sizeof w.reason,
                         "comp-bit>foot pos=%zu b=%u f=%u", pos, bit_off,
                         foot_off);
                return w;
            }
            if ((size_t)foot_off >= (size_t)dec) {
                snprintf(w.reason, sizeof w.reason,
                         "comp-foot>=dec pos=%zu f=%u dec=%u", pos,
                         foot_off, dec);
                return w;
            }
            // strict <: at least one byte must follow footer
            if (pos + (size_t)foot_off + 10 >= n + 0u) {
                // careful: need pos+foot+10 < n
                snprintf(w.reason, sizeof w.reason,
                         "comp-foot-overrun pos=%zu f=%u n=%zu", pos,
                         foot_off, n);
                return w;
            }
            if (sum + (size_t)dec > orig_len + 0u &&
                orig_len > 0) {
                // sum may exceed orig only if encoder is wrong; flag
                // (allow equal-or-less here; final equality checked at FF)
                // Actually sum exceeding orig early is already a mismatch.
                snprintf(w.reason, sizeof w.reason,
                         "comp-sum-overflow sum=%zu dec=%u orig=%zu",
                         sum, dec, orig_len);
                return w;
            }
            if (sum + (size_t)dec > orig_len && orig_len == 0) {
                snprintf(w.reason, sizeof w.reason,
                         "comp-nonempty-for-empty pos=%zu", pos);
                return w;
            }
            sum += (size_t)dec;
            pos += (size_t)foot_off + 10;
            blocks++;
            comps++;
        } else {
            snprintf(w.reason, sizeof w.reason, "bad-tag %02x pos=%zu",
                     tag, pos);
            return w;
        }
        if (blocks > 100000) {
            snprintf(w.reason, sizeof w.reason, "too-many-blocks");
            return w;
        }
    }
}

static uint8_t *read_file(const char *path, size_t *out_len) {
    FILE *f = fopen(path, "rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) {
        fclose(f);
        return NULL;
    }
    uint8_t *b = (uint8_t *)malloc((size_t)n > 0 ? (size_t)n : 1);
    if (!b) {
        fclose(f);
        return NULL;
    }
    if (n > 0 && fread(b, 1, (size_t)n, f) != (size_t)n) {
        free(b);
        fclose(f);
        return NULL;
    }
    fclose(f);
    *out_len = (size_t)n;
    return b;
}

// mode: sweep <orig_path>
// does: enc1, enc2 (determinism), walk, decode roundtrip.
// stdout: single line RESULT ...
// exit 0 pass, 1 anomaly/fail, 2 usage/io error
static int mode_sweep(const char *orig_path) {
    size_t orig_len = 0;
    uint8_t *orig = read_file(orig_path, &orig_len);
    if (!orig && orig_len != 0) {
        printf("RESULT status=io-error detail=read-orig\n");
        return 2;
    }
    if (orig == NULL) {
        // empty file may return malloc(1) with len 0; treat NULL as error
        // only if file missing. read_file returns non-NULL for empty.
        printf("RESULT status=io-error detail=read-orig-null\n");
        return 2;
    }
    size_t enc_cap = orig_len + 256;
    if (enc_cap < 64) enc_cap = 64;
    uint8_t *enc1 = (uint8_t *)malloc(enc_cap);
    uint8_t *enc2 = (uint8_t *)malloc(enc_cap);
    if (!enc1 || !enc2) {
        printf("RESULT status=io-error detail=oom\n");
        return 2;
    }
    size_t e1 =
        compression_encode_buffer(enc1, enc_cap, orig, orig_len, NULL, ALGO);
    size_t e2 =
        compression_encode_buffer(enc2, enc_cap, orig, orig_len, NULL, ALGO);
    if (e1 == 0) {
        printf("RESULT status=anomaly kind=encode-zero orig=%zu\n", orig_len);
        free(orig);
        free(enc1);
        free(enc2);
        return 1;
    }
    if (e2 != e1 || memcmp(enc1, enc2, e1) != 0) {
        printf("RESULT status=anomaly kind=nondeterministic orig=%zu e1=%zu "
               "e2=%zu\n",
               orig_len, e1, e2);
        free(orig);
        free(enc1);
        free(enc2);
        return 1;
    }
    walk_t w = walk_exact(enc1, e1, orig, orig_len);
    if (!w.ok) {
        printf("RESULT status=anomaly kind=walk-fail orig=%zu enc=%zu "
               "detail=%s\n",
               orig_len, e1, w.reason);
        free(orig);
        free(enc1);
        free(enc2);
        return 1;
    }
    // roundtrip
    if (orig_len == 0) {
        uint8_t tmp[16];
        memset(tmp, 0xA5, sizeof tmp);
        size_t d = compression_decode_buffer(tmp, sizeof tmp, enc1, e1, NULL,
                                             ALGO);
        if (d != 0) {
            printf("RESULT status=anomaly kind=empty-decode-nonzero "
                   "orig=0 enc=%zu dec=%zu\n",
                   e1, d);
            free(orig);
            free(enc1);
            free(enc2);
            return 1;
        }
    } else {
        uint8_t *dec = (uint8_t *)malloc(orig_len);
        if (!dec) {
            printf("RESULT status=io-error detail=oom-dec\n");
            return 2;
        }
        size_t d = compression_decode_buffer(dec, orig_len, enc1, e1, NULL,
                                             ALGO);
        if (d != orig_len) {
            printf("RESULT status=anomaly kind=roundtrip-len orig=%zu "
                   "enc=%zu dec=%zu\n",
                   orig_len, e1, d);
            free(dec);
            free(orig);
            free(enc1);
            free(enc2);
            return 1;
        }
        if (memcmp(dec, orig, orig_len) != 0) {
            size_t bad = 0;
            while (bad < orig_len && dec[bad] == orig[bad]) bad++;
            printf("RESULT status=anomaly kind=roundtrip-bytes orig=%zu "
                   "enc=%zu firstdiff=%zu\n",
                   orig_len, e1, bad);
            free(dec);
            free(orig);
            free(enc1);
            free(enc2);
            return 1;
        }
        free(dec);
    }
    printf("RESULT status=ok orig=%zu enc=%zu blocks=%zu raw=%zu comp=%zu "
           "sum=%zu\n",
           orig_len, e1, w.blocks, w.raw_blocks, w.comp_blocks, w.sum);
    free(orig);
    free(enc1);
    free(enc2);
    return 0;
}

// mode: dec <comp_path> <dst_len>
// decodes, prints verdict. Used for mutation phase.
// exit 0 always (unless io error -> 2); verdict in stdout.
static int mode_dec(const char *comp_path, size_t dst_len) {
    size_t comp_len = 0;
    uint8_t *comp = read_file(comp_path, &comp_len);
    if (!comp) {
        printf("RESULT status=io-error detail=read-comp\n");
        return 2;
    }
    size_t cap = dst_len > 0 ? dst_len : 16;
    uint8_t *dst = (uint8_t *)malloc(cap);
    if (!dst) {
        printf("RESULT status=io-error detail=oom\n");
        return 2;
    }
    memset(dst, 0xA5, sizeof(uint8_t) * cap);
    size_t d = compression_decode_buffer(dst, dst_len, comp, comp_len, NULL,
                                         ALGO);
    // verdict classes: zero | len (==dst_len, dst_len>0) | partial/other
    const char *v = "other";
    if (d == 0) v = "zero";
    else if (dst_len > 0 && d == dst_len) v = "len";
    else if (dst_len == 0 && d == 0) v = "zero";
    printf("RESULT status=ok verdict=%s dec=%zu dst=%zu comp=%zu\n", v, d,
           dst_len, comp_len);
    free(comp);
    free(dst);
    return 0;
}

// mode: decchk <comp_path> <orig_path>
// decodes comp into dst_len=orig_len, compares bytes when verdict==len.
// stdout: RESULT status=ok verdict=zero|len|other dec=.. match=same|diff|n/a
static int mode_decchk(const char *comp_path, const char *orig_path) {
    size_t comp_len = 0, orig_len = 0;
    uint8_t *comp = read_file(comp_path, &comp_len);
    uint8_t *orig = read_file(orig_path, &orig_len);
    if (!comp || !orig) {
        printf("RESULT status=io-error detail=read\n");
        if (comp) free(comp);
        if (orig) free(orig);
        return 2;
    }
    size_t cap = orig_len > 0 ? orig_len : 16;
    uint8_t *dst = (uint8_t *)malloc(cap);
    if (!dst) {
        printf("RESULT status=io-error detail=oom\n");
        free(comp);
        free(orig);
        return 2;
    }
    memset(dst, 0xA5, cap);
    size_t d = compression_decode_buffer(dst, orig_len, comp, comp_len, NULL,
                                         ALGO);
    const char *v = "other";
    const char *m = "n/a";
    if (d == 0) {
        v = "zero";
    } else if (orig_len > 0 && d == orig_len) {
        v = "len";
        m = (memcmp(dst, orig, orig_len) == 0) ? "same" : "diff";
    }
    printf("RESULT status=ok verdict=%s dec=%zu dst=%zu comp=%zu match=%s\n",
           v, d, orig_len, comp_len, m);
    free(comp);
    free(orig);
    free(dst);
    return 0;
}

// mode: encdump <orig_path> <out_path>
// encode once, write bytes. Helper for mutation corpus collection.
static int mode_encdump(const char *orig_path, const char *out_path) {
    size_t orig_len = 0;
    uint8_t *orig = read_file(orig_path, &orig_len);
    if (!orig) {
        fprintf(stderr, "read fail\n");
        return 2;
    }
    size_t enc_cap = orig_len + 256;
    if (enc_cap < 64) enc_cap = 64;
    uint8_t *enc = (uint8_t *)malloc(enc_cap);
    if (!enc) return 2;
    size_t e =
        compression_encode_buffer(enc, enc_cap, orig, orig_len, NULL, ALGO);
    if (e == 0) {
        fprintf(stderr, "encode-zero\n");
        return 1;
    }
    FILE *f = fopen(out_path, "wb");
    if (!f) return 2;
    if (fwrite(enc, 1, e, f) != e) {
        fclose(f);
        return 2;
    }
    fclose(f);
    printf("enc=%zu orig=%zu\n", e, orig_len);
    free(orig);
    free(enc);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr,
                "usage: %s sweep <orig> | dec <comp> <dst_len> | decchk "
                "<comp> <orig> | encdump <orig> <out>\n",
                argv[0]);
        return 2;
    }
    if (strcmp(argv[1], "sweep") == 0 && argc == 3)
        return mode_sweep(argv[2]);
    if (strcmp(argv[1], "dec") == 0 && argc == 4)
        return mode_dec(argv[2], (size_t)strtoul(argv[3], NULL, 10));
    if (strcmp(argv[1], "decchk") == 0 && argc == 4)
        return mode_decchk(argv[2], argv[3]);
    if (strcmp(argv[1], "encdump") == 0 && argc == 4)
        return mode_encdump(argv[2], argv[3]);
    fprintf(stderr, "bad args\n");
    return 2;
}
