// lzpack: tiny tar+compress CLI on SYSTEM libcompression COMPRESSION_LZBITMAP.
// System API only (<compression.h> buffer API, macOS 12+); no vendored sources.
// Chunked streaming: input is split into <=1MiB chunks, each encoded with
// compression_encode_buffer(..., COMPRESSION_LZBITMAP) as an independent frame.
//
// Usage:
//   lzpack c <srcdir> <out.tlz>   pack dir (tar | LZBITMAP) into bundle
//   lzpack x <in.tlz> <dstdir>     unpack bundle into dir
//   lzpack t                       selftest: roundtrip + ratio + MB/s both ways
//
// .tlz format (all integers little-endian):
//   header: magic "TLZ1" u32 chunk_max u32 flags u64 total_raw
//   frames: u32 comp_len u32 raw_len payload[comp_len] ... (raw_len bit31 = stored raw)
//   end:    u32 0 u32 0
// total_raw is patched in at close (output is a regular file); 0 = unknown.

#include <compression.h>
#include <errno.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <time.h>

#define LZPACK_MAGIC "TLZ1"
#define LZPACK_CHUNK_MAX (1u << 20) /* 1 MiB raw per frame */
#define LZPACK_RAW_BIT 0x80000000u
#define LZPACK_HDR_SIZE 20

static void put_u32le(uint8_t *p, uint32_t v) {
    p[0] = (uint8_t)v;
    p[1] = (uint8_t)(v >> 8);
    p[2] = (uint8_t)(v >> 16);
    p[3] = (uint8_t)(v >> 24);
}

static void put_u64le(uint8_t *p, uint64_t v) {
    for (int i = 0; i < 8; i++) p[i] = (uint8_t)(v >> (8 * i));
}

static uint32_t get_u32le(const uint8_t *p) {
    return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) |
           ((uint32_t)p[3] << 24);
}

static uint64_t get_u64le(const uint8_t *p) {
    uint64_t v = 0;
    for (int i = 7; i >= 0; i--) v = (v << 8) | p[i];
    return v;
}

static double now_s(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (double)ts.tv_sec + (double)ts.tv_nsec * 1e-9;
}

/* Encode one chunk. Returns 1 + sets *raw_store=0 on compressed output,
 * 1 + *raw_store=1 when the payload must be stored raw (encode failed or
 * grew the data), 0 + errno message on allocation failure. */
static int encode_chunk(const uint8_t *src, size_t srclen, uint8_t **buf,
                        size_t *cap, size_t *outlen, int *raw_store) {
    *raw_store = 1;
    *outlen = srclen;
    if (srclen == 0) return 1;
    size_t need = srclen + (srclen >> 4) + 4096;
    if (need < 65536) need = 65536;
    if (*cap < need) {
        uint8_t *nb = realloc(*buf, need);
        if (!nb) {
            fprintf(stderr, "lzpack: out of memory\n");
            return 0;
        }
        *buf = nb;
        *cap = need;
    }
    size_t n = compression_encode_buffer(*buf, *cap, src, srclen, NULL,
                                         COMPRESSION_LZBITMAP);
    if (n == 0 || n >= srclen) return 1; /* store raw */
    *raw_store = 0;
    *outlen = n;
    return 1;
}

/* Writer: frames appended to FILE* out; header patched with total at close. */
typedef struct {
    FILE *f;
    uint64_t total_raw;
    uint64_t total_enc;
    uint8_t *cbuf;
    size_t ccap;
} writer_t;

static int writer_open(writer_t *w, const char *path) {
    memset(w, 0, sizeof *w);
    w->f = fopen(path, "wb");
    if (!w->f) {
        fprintf(stderr, "lzpack: cannot open %s: %s\n", path, strerror(errno));
        return 0;
    }
    uint8_t hdr[LZPACK_HDR_SIZE];
    memcpy(hdr, LZPACK_MAGIC, 4);
    put_u32le(hdr + 4, LZPACK_CHUNK_MAX);
    put_u32le(hdr + 8, 0); /* flags */
    put_u64le(hdr + 12, 0); /* total_raw patched at close */
    if (fwrite(hdr, 1, sizeof hdr, w->f) != sizeof hdr) {
        fprintf(stderr, "lzpack: write %s: %s\n", path, strerror(errno));
        fclose(w->f);
        return 0;
    }
    return 1;
}

static int writer_chunk(writer_t *w, const uint8_t *src, size_t len) {
    if (len == 0) return 1; /* empty input = header + end marker only */
    size_t outlen = 0;
    int raw_store = 1;
    if (!encode_chunk(src, len, &w->cbuf, &w->ccap, &outlen, &raw_store))
        return 0;
    const uint8_t *payload = raw_store ? src : w->cbuf;
    uint8_t fh[8];
    put_u32le(fh, (uint32_t)outlen);
    put_u32le(fh + 4, (uint32_t)len | (raw_store ? LZPACK_RAW_BIT : 0u));
    if (fwrite(fh, 1, 8, w->f) != 8 ||
        (outlen > 0 && fwrite(payload, 1, outlen, w->f) != outlen)) {
        fprintf(stderr, "lzpack: write failed: %s\n", strerror(errno));
        return 0;
    }
    w->total_raw += len;
    w->total_enc += 8 + outlen;
    return 1;
}

static int writer_close(writer_t *w, const char *path) {
    int ok = 1;
    uint8_t end[8] = {0, 0, 0, 0, 0, 0, 0, 0};
    if (fwrite(end, 1, 8, w->f) != 8) {
        fprintf(stderr, "lzpack: write trailer: %s\n", strerror(errno));
        ok = 0;
    }
    if (fseek(w->f, 12, SEEK_SET) == 0) {
        uint8_t t[8];
        put_u64le(t, w->total_raw);
        if (fwrite(t, 1, 8, w->f) != 8) ok = 0;
    } /* non-seekable output keeps total_raw=0; decoder tolerates it */
    if (fclose(w->f) != 0) {
        fprintf(stderr, "lzpack: close %s: %s\n", path, strerror(errno));
        ok = 0;
    }
    free(w->cbuf);
    return ok;
}

/* Reader: sequential frame decode; calls sink(ptr,len,ctx) per raw span. */
static int reader_run(FILE *f, const char *path,
                      int (*sink)(const uint8_t *, size_t, void *), void *ctx,
                      uint64_t *total_raw_out, uint64_t *total_enc_out) {
    uint8_t hdr[LZPACK_HDR_SIZE];
    if (fread(hdr, 1, sizeof hdr, f) != sizeof hdr) {
        fprintf(stderr, "lzpack: %s: short header\n", path);
        return 0;
    }
    if (memcmp(hdr, LZPACK_MAGIC, 4) != 0) {
        fprintf(stderr, "lzpack: %s: bad magic\n", path);
        return 0;
    }
    uint64_t want_total = get_u64le(hdr + 12);
    uint64_t got_raw = 0, got_enc = LZPACK_HDR_SIZE;
    uint8_t *cbuf = NULL, *rbuf = NULL;
    size_t ccap = 0, rcap = 0;
    int ok = 0;
    for (;;) {
        uint8_t fh[8];
        if (fread(fh, 1, 8, f) != 8) {
            fprintf(stderr, "lzpack: %s: truncated frame header\n", path);
            break;
        }
        uint32_t clen = get_u32le(fh);
        uint32_t rfield = get_u32le(fh + 4);
        if (clen == 0 && rfield == 0) { got_enc += 8; ok = 1; break; }
        uint32_t rlen = rfield & ~LZPACK_RAW_BIT;
        if (rlen == 0 || rlen > (64u << 20) || clen == 0 || clen > (64u << 20)) {
            fprintf(stderr, "lzpack: %s: corrupt frame (clen=%u rlen=%u)\n",
                    path, clen, rlen);
            break;
        }
        if (ccap < clen) {
            uint8_t *nb = realloc(cbuf, clen);
            if (!nb) { fprintf(stderr, "lzpack: out of memory\n"); break; }
            cbuf = nb;
            ccap = clen;
        }
        if (fread(cbuf, 1, clen, f) != clen) {
            fprintf(stderr, "lzpack: %s: truncated payload\n", path);
            break;
        }
        got_enc += 8 + clen;
        const uint8_t *span = NULL;
        if (rfield & LZPACK_RAW_BIT) {
            if (clen != rlen) {
                fprintf(stderr, "lzpack: %s: bad raw frame\n", path);
                break;
            }
            span = cbuf;
        } else {
            if (rcap < rlen) {
                uint8_t *nb = realloc(rbuf, rlen);
                if (!nb) { fprintf(stderr, "lzpack: out of memory\n"); break; }
                rbuf = nb;
                rcap = rlen;
            }
            size_t n = compression_decode_buffer(rbuf, rlen, cbuf, clen, NULL,
                                                 COMPRESSION_LZBITMAP);
            if (n != rlen) {
                fprintf(stderr, "lzpack: %s: decode failed at raw~%" PRIu64 "\n",
                        path, got_raw);
                break;
            }
            span = rbuf;
        }
        if (!sink(span, rlen, ctx)) break;
        got_raw += rlen;
    }
    free(cbuf);
    free(rbuf);
    if (ok && want_total != 0 && want_total != got_raw) {
        fprintf(stderr, "lzpack: %s: size mismatch (want %" PRIu64 " got %" PRIu64
                ")\n", path, want_total, got_raw);
        ok = 0;
    }
    if (total_raw_out) *total_raw_out = got_raw;
    if (total_enc_out) *total_enc_out = got_enc;
    return ok;
}

/* Single-quote a path for sh: ' -> '\'' . Returns 0 if dst too small. */
static int sh_quote(const char *s, char *dst, size_t cap) {
    size_t o = 0;
    if (o + 1 >= cap) return 0;
    dst[o++] = '\'';
    for (; *s; s++) {
        if (*s == '\'') {
            if (o + 4 >= cap) return 0;
            memcpy(dst + o, "'\\''", 4);
            o += 4;
        } else {
            if (o + 1 >= cap) return 0;
            dst[o++] = *s;
        }
    }
    if (o + 1 >= cap) return 0;
    dst[o++] = '\'';
    dst[o] = '\0';
    return 1;
}

static int mkdir_p(const char *path) {
    char tmp[4096];
    size_t n = strlen(path);
    if (n == 0 || n >= sizeof tmp) return 0;
    memcpy(tmp, path, n + 1);
    for (char *p = tmp + 1; *p; p++) {
        if (*p == '/') {
            *p = '\0';
            if (mkdir(tmp, 0755) != 0 && errno != EEXIST) return 0;
            *p = '/';
        }
    }
    if (mkdir(tmp, 0755) != 0 && errno != EEXIST) return 0;
    return 1;
}

static int cmd_pack(const char *srcdir, const char *outpath) {
    struct stat st;
    if (stat(srcdir, &st) != 0 || !S_ISDIR(st.st_mode)) {
        fprintf(stderr, "lzpack: %s: not a directory\n", srcdir);
        return 1;
    }
    char qdir[4096], cmd[8192];
    if (!sh_quote(srcdir, qdir, sizeof qdir)) {
        fprintf(stderr, "lzpack: path too long\n");
        return 1;
    }
    if (snprintf(cmd, sizeof cmd, "tar -c -f - -C %s .", qdir) >= (int)sizeof cmd) {
        fprintf(stderr, "lzpack: command too long\n");
        return 1;
    }
    FILE *tar = popen(cmd, "r");
    if (!tar) {
        fprintf(stderr, "lzpack: popen tar: %s\n", strerror(errno));
        return 1;
    }
    writer_t w;
    if (!writer_open(&w, outpath)) {
        pclose(tar);
        return 1;
    }
    uint8_t *in = malloc(LZPACK_CHUNK_MAX);
    if (!in) {
        fprintf(stderr, "lzpack: out of memory\n");
        pclose(tar);
        fclose(w.f);
        return 1;
    }
    double t0 = now_s();
    int ok = 1;
    size_t n;
    while ((n = fread(in, 1, LZPACK_CHUNK_MAX, tar)) > 0) {
        if (!writer_chunk(&w, in, n)) { ok = 0; break; }
    }
    if (ferror(tar)) {
        fprintf(stderr, "lzpack: tar read error\n");
        ok = 0;
    }
    free(in);
    int prc = pclose(tar);
    if (prc != 0) {
        fprintf(stderr, "lzpack: tar exited %d\n", prc);
        ok = 0;
    }
    double dt = now_s() - t0;
    if (ok) ok = writer_close(&w, outpath);
    else { fclose(w.f); free(w.cbuf); }
    if (ok) {
        double ratio = w.total_raw ? (double)w.total_enc / (double)w.total_raw : 0;
        printf("pack: raw=%" PRIu64 " enc=%" PRIu64 " ratio=%.3f %.1f MB/s\n",
               w.total_raw, w.total_enc + 8 + LZPACK_HDR_SIZE, ratio,
               dt > 0 ? (double)w.total_raw / dt / 1e6 : 0);
    }
    return ok ? 0 : 1;
}

struct pipe_sink {
    FILE *tar;
    int failed;
};

static int pipe_sink_fn(const uint8_t *span, size_t len, void *ctx) {
    struct pipe_sink *p = ctx;
    if (p->failed) return 0;
    if (len > 0 && fwrite(span, 1, len, p->tar) != len) {
        fprintf(stderr, "lzpack: tar write failed: %s\n", strerror(errno));
        p->failed = 1;
        return 0;
    }
    return 1;
}

static int cmd_unpack(const char *inpath, const char *dstdir) {
    FILE *f = fopen(inpath, "rb");
    if (!f) {
        fprintf(stderr, "lzpack: cannot open %s: %s\n", inpath, strerror(errno));
        return 1;
    }
    if (!mkdir_p(dstdir)) {
        fprintf(stderr, "lzpack: cannot mkdir %s: %s\n", dstdir, strerror(errno));
        fclose(f);
        return 1;
    }
    char qdir[4096], cmd[8192];
    if (!sh_quote(dstdir, qdir, sizeof qdir)) {
        fprintf(stderr, "lzpack: path too long\n");
        fclose(f);
        return 1;
    }
    if (snprintf(cmd, sizeof cmd, "tar -x -f - -C %s", qdir) >= (int)sizeof cmd) {
        fprintf(stderr, "lzpack: command too long\n");
        fclose(f);
        return 1;
    }
    FILE *tar = popen(cmd, "w");
    if (!tar) {
        fprintf(stderr, "lzpack: popen tar: %s\n", strerror(errno));
        fclose(f);
        return 1;
    }
    struct pipe_sink ps = {tar, 0};
    double t0 = now_s();
    uint64_t got_raw = 0, got_enc = 0;
    int ok = reader_run(f, inpath, pipe_sink_fn, &ps, &got_raw, &got_enc);
    fclose(f);
    if (fflush(tar) != 0) { ok = 0; ps.failed = 1; }
    int prc = pclose(tar);
    if (prc != 0) {
        fprintf(stderr, "lzpack: tar exited %d\n", prc);
        ok = 0;
    }
    double dt = now_s() - t0;
    if (ok) {
        printf("unpack: raw=%" PRIu64 " enc=%" PRIu64 " %.1f MB/s\n",
               got_raw, got_enc, dt > 0 ? (double)got_raw / dt / 1e6 : 0);
    }
    return ok ? 0 : 1;
}

/* xorshift64* deterministic filler */
static uint64_t rng_next(uint64_t *s) {
    uint64_t x = *s;
    x ^= x >> 12;
    x ^= x << 25;
    x ^= x >> 27;
    *s = x;
    return x * 0x2545F4914F6CDD1Dull;
}

struct mem_sink {
    uint8_t *dst;
    size_t cap;
    size_t len;
    int failed;
};

static int mem_sink_fn(const uint8_t *span, size_t len, void *ctx) {
    struct mem_sink *m = ctx;
    if (m->failed || m->len + len > m->cap) { m->failed = 1; return 0; }
    memcpy(m->dst + m->len, span, len);
    m->len += len;
    return 1;
}

/* Roundtrip one synthetic case through the frame layer (tmpfile). */
static int selftest_case(const char *name, uint8_t *raw, size_t len, int *allok,
                         double *enc_mb_s, double *dec_mb_s, double *ratio) {
    FILE *tf = tmpfile();
    if (!tf) { fprintf(stderr, "lzpack: tmpfile: %s\n", strerror(errno)); return 0; }
    writer_t w;
    memset(&w, 0, sizeof w);
    w.f = tf;
    uint8_t hdr[LZPACK_HDR_SIZE];
    memcpy(hdr, LZPACK_MAGIC, 4);
    put_u32le(hdr + 4, LZPACK_CHUNK_MAX);
    put_u32le(hdr + 8, 0);
    put_u64le(hdr + 12, 0);
    if (fwrite(hdr, 1, sizeof hdr, tf) != sizeof hdr) { fclose(tf); return 0; }
    double t0 = now_s();
    size_t off = 0;
    while (off < len) {
        size_t n = len - off > LZPACK_CHUNK_MAX ? LZPACK_CHUNK_MAX : len - off;
        if (!writer_chunk(&w, raw + off, n)) { fclose(tf); return 0; }
        off += n;
    }
    double tenc = now_s() - t0;
    uint8_t end[8] = {0, 0, 0, 0, 0, 0, 0, 0};
    if (fwrite(end, 1, 8, tf) != 8) { fclose(tf); return 0; }
    long enc_bytes = ftell(tf);
    rewind(tf);
    uint8_t *back = malloc(len ? len : 1);
    if (!back) { fclose(tf); return 0; }
    struct mem_sink ms = {back, len, 0, 0};
    double t1 = now_s();
    int okr = reader_run(tf, "<selftest>", mem_sink_fn, &ms, NULL, NULL);
    double tdec = now_s() - t1;
    fclose(tf);
    int match = okr && !ms.failed && ms.len == len &&
                  (len == 0 || memcmp(raw, back, len) == 0);
    free(back);
    free(w.cbuf);
    if (!match) *allok = 0;
    *enc_mb_s = tenc > 0 ? (double)len / tenc / 1e6 : 0;
    *dec_mb_s = tdec > 0 ? (double)len / tdec / 1e6 : 0;
    *ratio = len ? (double)enc_bytes / (double)len : 0;
    printf("selftest %-10s size=%7zu enc=%7ld ratio=%.3f enc=%7.1f MB/s dec=%7.1f MB/s %s\n",
           name, len, enc_bytes, *ratio, *enc_mb_s, *dec_mb_s,
           match ? "OK" : "MISMATCH");
    return 1;
}

static int cmd_selftest(void) {
    int allok = 1;
    double e, d, r;
    /* text-like: compressible */
    size_t n1 = 1 << 20;
    uint8_t *b1 = malloc(n1);
    if (!b1) return 1;
    uint64_t s = 0x12345678u;
    for (size_t i = 0; i < n1; i++) {
        uint64_t v = rng_next(&s);
        b1[i] = (uint8_t)((v & 0xff) < 0xe0 ? "etaoin shrdlu"[v % 12] : v >> 32);
    }
    if (!selftest_case("text1M", b1, n1, &allok, &e, &d, &r)) allok = 0;
    free(b1);
    /* csv-like rows: highly compressible */
    size_t n2 = 4 << 20;
    uint8_t *b2 = malloc(n2);
    if (!b2) return 1;
    size_t o = 0;
    uint64_t row = 0;
    while (o + 64 < n2) {
        o += (size_t)snprintf((char *)b2 + o, n2 - o,
                              "%" PRIu64 ",ktrace,0x%llx,%llu,42,apple\n",
                              row, (unsigned long long)(row * 2654435761ull),
                              (unsigned long long)(row % 1000));
        row++;
    }
    if (!selftest_case("csv4M", b2, o, &allok, &e, &d, &r)) allok = 0;
    free(b2);
    /* incompressible: pure rng output */
    size_t n3 = 1 << 20;
    uint8_t *b3 = malloc(n3);
    if (!b3) return 1;
    s = 0xdeadbeefu;
    for (size_t i = 0; i < n3; i += 8) {
        uint64_t v = rng_next(&s);
        memcpy(b3 + i, &v, n3 - i >= 8 ? 8 : n3 - i);
    }
    if (!selftest_case("rand1M", b3, n3, &allok, &e, &d, &r)) allok = 0;
    free(b3);
    /* empty edge */
    if (!selftest_case("empty", NULL, 0, &allok, &e, &d, &r)) allok = 0;
    printf("selftest: %s\n", allok ? "PASS" : "FAIL");
    return allok ? 0 : 1;
}

int main(int argc, char **argv) {
    if (argc == 2 && strcmp(argv[1], "t") == 0) return cmd_selftest();
    if (argc == 4 && strcmp(argv[1], "c") == 0) return cmd_pack(argv[2], argv[3]);
    if (argc == 4 && strcmp(argv[1], "x") == 0) return cmd_unpack(argv[2], argv[3]);
    fprintf(stderr, "usage: lzpack c <srcdir> <out.tlz> | lzpack x <in.tlz> <dstdir> | lzpack t\n");
    return 1;
}
