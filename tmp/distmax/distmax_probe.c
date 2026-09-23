#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint32_t u32le(const uint8_t *p) {
    return ((uint32_t)p[0]) | ((uint32_t)p[1] << 8) |
           ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}
static uint16_t u16le(const uint8_t *p) {
    return (uint16_t)p[0] | ((uint16_t)p[1] << 8);
}

static uint8_t *read_file(const char *path, size_t *out_len) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror(path); return NULL; }
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0) { fclose(f); return NULL; }
    uint8_t *b = malloc((size_t)n ? (size_t)n : 1);
    if (!b) { fclose(f); return NULL; }
    if (n > 0 && fread(b, 1, (size_t)n, f) != (size_t)n) {
        perror("fread"); free(b); fclose(f); return NULL;
    }
    fclose(f);
    *out_len = (size_t)n;
    return b;
}

static int write_file(const char *path, const uint8_t *b, size_t n) {
    FILE *f = fopen(path, "wb");
    if (!f) { perror(path); return -1; }
    if (n > 0 && fwrite(b, 1, n, f) != n) { perror("fwrite"); fclose(f); return -1; }
    fclose(f);
    return 0;
}

/* Deterministic PRNG (splitmix64) for incompressible test data. */
static uint64_t rng_state;
static uint64_t rng_next(void) {
    uint64_t z = (rng_state += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return z ^ (z >> 31);
}

/* Framing walk per Part A S2.8 (hypothesis under test for structure;
   verified here against Apple output). Returns 0 on clean walk. */
static int walk(const uint8_t *s, size_t n, int verbose,
                size_t *out_sum, int *out_nraw, int *out_ncomp) {
    size_t pos = 0;
    size_t sum = 0;
    int nraw = 0, ncomp = 0;
    while (1) {
        if (pos >= n) {
            if (verbose) printf("WALK-FAIL: ran off end at pos=%zu (no terminator)\n", pos);
            return 1;
        }
        uint8_t tag = s[pos];
        if (tag == 0xFF) {
            if (pos != n - 1) {
                if (verbose) printf("WALK-FAIL: terminator at %zu but size %zu (trailing %zu)\n",
                                    pos, n, n - 1 - pos);
                return 2;
            }
            break;
        } else if (tag == 0x00) {
            if (pos + 5 > n) {
                if (verbose) printf("WALK-FAIL: raw header truncated at %zu\n", pos);
                return 3;
            }
            uint32_t ds = u32le(s + pos + 1);
            if (verbose) printf("  block@%zu raw decoded=%u len=%u\n", pos, ds, 5 + ds);
            if (ds == 0) {
                if (verbose) printf("WALK-FAIL: raw decoded_size==0 at %zu\n", pos);
                return 4;
            }
            sum += ds;
            nraw++;
            pos += 5 + (size_t)ds;
            if (pos > n) {
                if (verbose) printf("WALK-FAIL: raw block overruns end\n");
                return 5;
            }
        } else if (tag == 0x01) {
            if (pos + 9 > n) {
                if (verbose) printf("WALK-FAIL: comp header truncated at %zu\n", pos);
                return 6;
            }
            uint32_t ds = u32le(s + pos + 1);
            uint16_t fo = u16le(s + pos + 7);
            if (verbose) printf("  block@%zu comp decoded=%u footer_off=%u len=%u\n",
                                pos, ds, fo, (unsigned)fo + 10);
            sum += ds;
            ncomp++;
            pos += (size_t)fo + 10;
            if (pos > n) {
                if (verbose) printf("WALK-FAIL: comp block overruns end\n");
                return 7;
            }
        } else {
            if (verbose) printf("WALK-FAIL: bad tag 0x%02x at %zu\n", tag, pos);
            return 8;
        }
    }
    if (out_sum) *out_sum = sum;
    if (out_nraw) *out_nraw = nraw;
    if (out_ncomp) *out_ncomp = ncomp;
    return 0;
}

static int cmd_encode_sel(const char *in, const char *out, int sel) {
    size_t slen = 0;
    uint8_t *src = read_file(in, &slen);
    if (!src) return 1;
    size_t cap = slen + 1048576 + (slen / 100) + 16;
    uint8_t *dst = malloc(cap);
    if (!dst) { perror("malloc"); free(src); return 1; }
    size_t e = compression_encode_buffer(dst, cap, src, slen, NULL, (compression_algorithm)sel);
    printf("encode in=%zu out=%zu\n", slen, e);
    int rc = 0;
    if (e == 0) { printf("encode returned 0 (fail or dst too small cap=%zu)\n", cap); rc = 2; }
    else rc = write_file(out, dst, e);
    free(src); free(dst);
    return rc;
}

static int cmd_decode(const char *in, const char *out, size_t dst_cap) {
    size_t slen = 0;
    uint8_t *src = read_file(in, &slen);
    if (!src) return 1;
    uint8_t *dst = malloc(dst_cap ? dst_cap : 1);
    if (!dst) { perror("malloc"); free(src); return 1; }
    size_t d = compression_decode_buffer(dst, dst_cap, src, slen, NULL, COMPRESSION_LZMESH);
    printf("decode src=%zu cap=%zu ret=%zu\n", slen, dst_cap, d);
    int rc = 0;
    if (out && d > 0) rc = write_file(out, dst, d);
    free(src); free(dst);
    return rc;
}

static int cmd_walk(const char *in) {
    size_t slen = 0;
    uint8_t *src = read_file(in, &slen);
    if (!src) return 1;
    size_t sum = 0; int nr = 0, nc = 0;
    int rc = walk(src, slen, 1, &sum, &nr, &nc);
    printf("walk rc=%d sum=%zu nraw=%d ncomp=%d size=%zu\n", rc, sum, nr, nc, slen);
    free(src);
    return rc;
}

static const char *mode_name(int m) {
    switch (m) {
    case 0: return "RAW";
    case 1: return "REPEAT";
    case 2: return "HUFFMAN";
    default: return "RESERVED";
    }
}

/* Detailed block dump: header + footer + byte-region cursor hypothesis (S3.2). */
static int cmd_dump(const char *in) {
    size_t n = 0;
    uint8_t *s = read_file(in, &n);
    if (!s) return 1;
    size_t pos = 0;
    int bi = 0;
    while (1) {
        if (pos >= n) { printf("dump: off end, no terminator\n"); free(s); return 1; }
        uint8_t tag = s[pos];
        if (tag == 0xFF) {
            printf("end@%zu size=%zu trailing=%zu\n", pos, n, n - 1 - pos);
            break;
        } else if (tag == 0x00) {
            uint32_t ds = u32le(s + pos + 1);
            printf("b%d@%zu raw decoded=%u len=%zu\n", bi, pos, ds, (size_t)5 + ds);
            pos += 5 + (size_t)ds;
        } else if (tag == 0x01) {
            if (pos + 9 > n) { printf("dump: comp hdr trunc\n"); free(s); return 1; }
            uint32_t ds = u32le(s + pos + 1);
            uint16_t bo = u16le(s + pos + 5);
            uint16_t fo = u16le(s + pos + 7);
            size_t remaining = n - pos;
            printf("b%d@%zu comp decoded=%u bit_off=%u foot_off=%u len=%u remaining=%zu\n",
                   bi, pos, ds, bo, fo, (unsigned)fo + 10, remaining);
            /* C1..C7 hypothesis checks */
            int c1 = remaining >= 9, c2 = ds != 0;
            int c3 = ds <= 0x7fffffffu;
            int c4 = bo >= 9, c5 = bo <= fo;
            int c6 = (uint32_t)fo < ds;
            int c7 = (size_t)fo + 10 < remaining;
            printf("  C1=%d C2=%d C3=%d C4=%d C5=%d C6=%d(fo<dec) C7=%d(fo+10<rem)\n",
                   c1, c2, c3, c4, c5, c6, c7);
            if (pos + (size_t)fo + 10 > n) { printf("  footer overruns file\n"); free(s); return 1; }
            const uint8_t *f = s + pos + fo;
            uint16_t flags = u16le(f), tc = u16le(f + 2), lc = u16le(f + 4);
            uint16_t litc = u16le(f + 6), dc = u16le(f + 8);
            int m0 = flags & 7, m1 = (flags >> 3) & 7, m2 = (flags >> 6) & 7, m3 = (flags >> 9) & 7;
            int resv = (flags >> 12) & 15;
            printf("  flags=0x%04x m_lit=%d(%s) m_tok=%d(%s) m_len=%d(%s) m_dis=%d(%s) resv=%d\n",
                   flags, m0, mode_name(m0), m1, mode_name(m1), m2, mode_name(m2), m3, mode_name(m3), resv);
            printf("  counts tok=%u len=%u lit=%u dis=%u\n", tc, lc, litc, dc);
            int c8 = tc != 0;
            int c9 = tc <= ds, c10 = lc <= ds, c11 = litc <= ds, c12 = dc <= tc;
            printf("  C8=%d(tok!=0) C9=%d C10=%d C11=%d C12=%d(dis<=tok)\n", c8, c9, c10, c11, c12);
            size_t byr = (bo >= 9) ? (size_t)(bo - 9) : 0;
            size_t bsl = (fo >= bo) ? (size_t)(fo - bo) : 0;
            printf("  byte_region=%zu bitstream=%zu\n", byr, bsl);
            /* Byte-region cursor hypothesis S3.2 in substream order lit,tok,len,dis */
            size_t cur = 9;
            const char *nm[4] = {"lit", "tok", "len", "dis"};
            int modes[4] = {m0, m1, m2, m3};
            unsigned counts[4] = {litc, tc, lc, dc};
            for (int k = 0; k < 4; k++) {
                if (modes[k] == 0) {
                    printf("  %s RAW cnt=%u file_off=%zu..%zu\n", nm[k], counts[k],
                           pos + cur, counts[k] ? pos + cur + counts[k] - 1 : pos + cur);
                    cur += counts[k];
                } else if (modes[k] == 1) {
                    printf("  %s REPEAT cnt=%u file_off=%zu\n", nm[k], counts[k],
                           counts[k] ? pos + cur : pos + cur);
                    if (counts[k]) cur += 1;
                } else if (modes[k] == 2) {
                    printf("  %s HUFFMAN cnt=%u (no byte_region)\n", nm[k], counts[k]);
                } else {
                    printf("  %s RESERVED(%d) cnt=%u\n", nm[k], modes[k], counts[k]);
                }
            }
            printf("  cursor_end=%zu bitstream_off=%u match=%d\n", cur, bo, cur == bo);
            /* Hex of byte_region head */
            size_t hx = byr < 32 ? byr : 32;
            printf("  byteregion_head:");
            for (size_t i = 0; i < hx; i++) printf(" %02x", s[pos + 9 + i]);
            printf("%s\n", byr > 32 ? " ..." : "");
            if (bsl > 0) {
                printf("  bitstream_tail:");
                size_t st = bsl < 16 ? 0 : bsl - 16;
                for (size_t i = st; i < bsl; i++) printf(" %02x", s[pos + bo + i]);
                printf(" index_bits=%u\n", (unsigned)(s[pos + fo - 1] >> 3));
            }
            pos += (size_t)fo + 10;
        } else {
            printf("dump: bad tag 0x%02x at %zu\n", tag, pos);
            free(s);
            return 1;
        }
        bi++;
        if (bi > 100000) { printf("dump: too many blocks\n"); free(s); return 1; }
    }
    free(s);
    return 0;
}

/* Generate random file with seed. */
static int cmd_genrand(const char *out, size_t len, uint64_t seed) {
    FILE *f = fopen(out, "wb");
    if (!f) { perror(out); return 1; }
    rng_state = seed;
    uint8_t buf[65536];
    size_t w = 0;
    while (w < len) {
        size_t ch = len - w < sizeof buf ? len - w : sizeof buf;
        for (size_t i = 0; i < ch; i += 8) {
            uint64_t v = rng_next();
            size_t k = ch - i < 8 ? ch - i : 8;
            memcpy(buf + i, &v, k);
        }
        if (fwrite(buf, 1, ch, f) != ch) { perror("fwrite"); fclose(f); return 1; }
        w += ch;
    }
    fclose(f);
    printf("genrand %s len=%zu seed=%llu\n", out, len, (unsigned long long)seed);
    return 0;
}

/* Generate duplicate test: total = D+L bytes; bytes [D,D+L) = copy of [0,L).
   Prefix [0,D) and (for baseline=1) suffix independent random; else suffix=copy.
   Seed controls prefix. */
static int cmd_gendup(const char *out, size_t D, size_t L, int baseline, uint64_t seed) {
    size_t total = D + L;
    uint8_t *b = malloc(total ? total : 1);
    if (!b) { perror("malloc"); return 1; }
    rng_state = seed;
    for (size_t i = 0; i < D; i += 8) {
        uint64_t v = rng_next();
        size_t k = D - i < 8 ? D - i : 8;
        memcpy(b + i, &v, k);
    }
    if (baseline) {
        for (size_t i = 0; i < L; i += 8) {
            uint64_t v = rng_next();
            size_t k = L - i < 8 ? L - i : 8;
            memcpy(b + D + i, &v, k);
        }
    } else {
        /* copy prefix [0,L) to [D,D+L); requires L<=D, else cycle */
        for (size_t i = 0; i < L; i++) b[D + i] = b[i % D];
    }
    int rc = write_file(out, b, total);
    printf("gendup %s D=%zu L=%zu baseline=%d total=%zu\n", out, D, L, baseline, total);
    free(b);
    return rc;
}

/* Generate headroom test: [0,A) random, [A,A+D2) random, [A+D2,A+D2+L) = copy of [A,A+L).
   Match distance D2 lands at output dst ~= A+D2. */
static int cmd_gendup3(const char *out, size_t A, size_t D2, size_t L, uint64_t seed) {
    size_t total = A + D2 + L;
    uint8_t *b = malloc(total ? total : 1);
    if (!b) { perror("malloc"); return 1; }
    rng_state = seed;
    size_t pre = A + D2;
    for (size_t i = 0; i < pre; i += 8) {
        uint64_t v = rng_next();
        size_t k = pre - i < 8 ? pre - i : 8;
        memcpy(b + i, &v, k);
    }
    for (size_t i = 0; i < L; i++) b[A + D2 + i] = b[A + (i % D2)];
    int rc = write_file(out, b, total);
    printf("gendup3 %s A=%zu D2=%zu L=%zu total=%zu\n", out, A, D2, L, total);
    free(b);
    return rc;
}

/* Mutate one byte at offset, write to out. */
static int cmd_mutate(const char *in, const char *out, size_t off, unsigned val) {
    size_t n = 0;
    uint8_t *s = read_file(in, &n);
    if (!s) return 1;
    if (off >= n) { printf("mutate: off %zu >= size %zu\n", off, n); free(s); return 1; }
    printf("mutate off=%zu 0x%02x -> 0x%02x size=%zu\n", off, s[off], val & 0xff, n);
    s[off] = (uint8_t)(val & 0xff);
    int rc = write_file(out, s, n);
    free(s);
    return rc;
}

static void usage(const char *a) {
    fprintf(stderr,
        "usage:\n"
        "  %s encode <in> <out>\n"
        "  %s decode <in> <out|-> <dst_cap>\n"
        "  %s walk <enc>\n"
        "  %s dump <enc>\n"
        "  %s genrand <out> <len> <seed>\n"
        "  %s gendup <out> <D> <L> <baseline0/1> <seed>\n"
        "  %s mutate <in> <out> <off> <val>\n"
        "  %s scratch\n", a, a, a, a, a, a, a, a);
}

int main(int argc, char **argv) {
    if (argc < 2) { usage(argv[0]); return 1; }
    if (!strcmp(argv[1], "encode") && argc == 4) return cmd_encode_sel(argv[2], argv[3], 0xE05);
    if (!strcmp(argv[1], "encsel") && argc == 5)
        return cmd_encode_sel(argv[2], argv[3], (int)strtol(argv[4], 0, 0));
    if (!strcmp(argv[1], "decode") && argc == 5) {
        const char *o = !strcmp(argv[3], "-") ? NULL : argv[3];
        return cmd_decode(argv[2], o, strtoull(argv[4], 0, 0));
    }
    if (!strcmp(argv[1], "walk") && argc == 3) return cmd_walk(argv[2]);
    if (!strcmp(argv[1], "dump") && argc == 3) return cmd_dump(argv[2]);
    if (!strcmp(argv[1], "genrand") && argc == 5)
        return cmd_genrand(argv[2], strtoull(argv[3], 0, 0), strtoull(argv[4], 0, 0));
    if (!strcmp(argv[1], "gendup") && argc == 7)
        return cmd_gendup(argv[2], strtoull(argv[3], 0, 0), strtoull(argv[4], 0, 0),
                          atoi(argv[5]), strtoull(argv[6], 0, 0));
    if (!strcmp(argv[1], "gendup3") && argc == 7)
        return cmd_gendup3(argv[2], strtoull(argv[3], 0, 0), strtoull(argv[4], 0, 0),
                           strtoull(argv[5], 0, 0), strtoull(argv[6], 0, 0));
    if (!strcmp(argv[1], "mutate") && argc == 6)
        return cmd_mutate(argv[2], argv[3], strtoull(argv[4], 0, 0), (unsigned)strtoul(argv[5], 0, 0));
    if (!strcmp(argv[1], "scratch") && argc == 2) {
        printf("dec_scratch=%zu enc_scratch=%zu\n",
               compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
               compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
        return 0;
    }
    usage(argv[0]);
    return 1;
}
