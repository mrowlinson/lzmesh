// lzpack: tiny tar+compress CLI on SYSTEM libcompression COMPRESSION_LZBITMAP.
// System API only (<compression.h> buffer API, macOS 12+); no vendored sources.
// Chunked streaming: input is split into <=1MiB chunks, each encoded with
// compression_encode_buffer(..., COMPRESSION_LZBITMAP) as an independent frame.
//
// Usage:
//   lzpack c <src> <out.tlz>     pack file or dir (tar | LZBITMAP) into bundle
//   lzpack x <in.tlz> <dstdir>    unpack bundle into dir (mkdir -p)
//   lzpack t                      selftest: frame cases + file/dir/stdio roundtrips
//
// `-` streams either side: `c -` reads a tar stream on stdin, `c <src> -`
// writes the bundle to stdout, `x -` reads the bundle on stdin, `x <in> -`
// writes the tar stream to stdout. Filter form
// `tar -c ... | lzpack c - - | lzpack x - - | tar -x ...` never touches disk.
// c/x progress lines go to stderr so stdout stays a pure bundle/tar stream.
// Every failure exits nonzero with a stderr message (SIGPIPE is ignored so a
// broken pipe reports EPIPE instead of dying silently).
//
// .tlz format (all integers little-endian):
//   header: magic "TLZ1" u32 chunk_max u32 flags u64 total_raw
//   frames: u32 comp_len u32 raw_len payload[comp_len] ... (raw_len bit31 = stored raw)
//   end:    u32 0 u32 0
// total_raw is patched in at close (output is a regular file); 0 = unknown.

#define _DARWIN_C_SOURCE /* mkdtemp, symlink */
#include <compression.h>
#include <errno.h>
#include <inttypes.h>
#include <signal.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>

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
    int owned; /* 0 for stdout: flush, never fclose */
    uint64_t total_raw;
    uint64_t total_enc;
    uint8_t *cbuf;
    size_t ccap;
} writer_t;

static int writer_open(writer_t *w, const char *path) {
    memset(w, 0, sizeof *w);
    const char *label = path;
    if (strcmp(path, "-") == 0) {
        w->f = stdout;
        w->owned = 0;
        label = "<stdout>";
    } else {
        w->f = fopen(path, "wb");
        if (!w->f) {
            fprintf(stderr, "lzpack: cannot open %s: %s\n", path, strerror(errno));
            return 0;
        }
        w->owned = 1;
    }
    uint8_t hdr[LZPACK_HDR_SIZE];
    memcpy(hdr, LZPACK_MAGIC, 4);
    put_u32le(hdr + 4, LZPACK_CHUNK_MAX);
    put_u32le(hdr + 8, 0); /* flags */
    put_u64le(hdr + 12, 0); /* total_raw patched at close */
    if (fwrite(hdr, 1, sizeof hdr, w->f) != sizeof hdr) {
        fprintf(stderr, "lzpack: write %s: %s\n", label, strerror(errno));
        if (w->owned) fclose(w->f);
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
    if (w->owned) {
        if (fclose(w->f) != 0) {
            fprintf(stderr, "lzpack: close %s: %s\n", path, strerror(errno));
            ok = 0;
        }
    } else if (fflush(w->f) != 0) {
        fprintf(stderr, "lzpack: flush <stdout>: %s\n", strerror(errno));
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

/* Split path into parent dir + basename for `tar -C parent base`. */
static int split_parent_base(const char *path, char *parent, size_t pcap,
                             char *base, size_t bcap) {
    char tmp[4096];
    size_t n = strlen(path);
    if (n == 0 || n >= sizeof tmp) return 0;
    memcpy(tmp, path, n + 1);
    while (n > 1 && tmp[n - 1] == '/') tmp[--n] = '\0';
    char *slash = strrchr(tmp, '/');
    const char *p = ".", *b = tmp;
    if (slash) {
        if (slash == tmp) p = "/";
        else {
            *slash = '\0';
            p = tmp;
        }
        b = slash + 1;
    }
    if (*b == '\0' || strlen(p) + 1 > pcap || strlen(b) + 1 > bcap) return 0;
    memcpy(parent, p, strlen(p) + 1);
    memcpy(base, b, strlen(b) + 1);
    return 1;
}

static int cmd_pack(const char *src, const char *outpath) {
    int from_stdin = strcmp(src, "-") == 0;
    int is_dir = 0;
    char parent[4096], base[4096];
    if (!from_stdin) {
        struct stat st;
        if (stat(src, &st) != 0) {
            fprintf(stderr, "lzpack: %s: %s\n", src, strerror(errno));
            return 1;
        }
        if (S_ISDIR(st.st_mode)) {
            is_dir = 1;
        } else if (!split_parent_base(src, parent, sizeof parent, base,
                                      sizeof base)) {
            fprintf(stderr, "lzpack: bad path %s\n", src);
            return 1;
        }
    }
    FILE *tin = stdin;
    if (!from_stdin) {
        char qa[4096], qb[4096], cmd[12288];
        if (!sh_quote(is_dir ? src : parent, qa, sizeof qa) ||
            (!is_dir && !sh_quote(base, qb, sizeof qb))) {
            fprintf(stderr, "lzpack: path too long\n");
            return 1;
        }
        int cn = is_dir ? snprintf(cmd, sizeof cmd, "tar -c -f - -C %s .", qa)
                        : snprintf(cmd, sizeof cmd, "tar -c -f - -C %s %s", qa, qb);
        if (cn < 0 || cn >= (int)sizeof cmd) {
            fprintf(stderr, "lzpack: command too long\n");
            return 1;
        }
        tin = popen(cmd, "r");
        if (!tin) {
            fprintf(stderr, "lzpack: popen tar: %s\n", strerror(errno));
            return 1;
        }
    }
    writer_t w;
    if (!writer_open(&w, outpath)) {
        if (!from_stdin) pclose(tin);
        return 1;
    }
    uint8_t *in = malloc(LZPACK_CHUNK_MAX);
    if (!in) {
        fprintf(stderr, "lzpack: out of memory\n");
        if (!from_stdin) pclose(tin);
        if (w.owned) fclose(w.f);
        free(w.cbuf);
        return 1;
    }
    double t0 = now_s();
    int ok = 1;
    size_t n;
    while ((n = fread(in, 1, LZPACK_CHUNK_MAX, tin)) > 0) {
        if (!writer_chunk(&w, in, n)) { ok = 0; break; }
    }
    if (ferror(tin)) {
        fprintf(stderr, "lzpack: %s read error\n", from_stdin ? "stdin" : "tar");
        ok = 0;
    }
    free(in);
    if (!from_stdin) {
        int prc = pclose(tin);
        if (prc != 0) {
            fprintf(stderr, "lzpack: tar exited %d\n", prc);
            ok = 0;
        }
    }
    double dt = now_s() - t0;
    if (ok) ok = writer_close(&w, outpath);
    else {
        if (w.owned) fclose(w.f);
        free(w.cbuf);
    }
    if (ok) {
        double ratio = w.total_raw ? (double)w.total_enc / (double)w.total_raw : 0;
        fprintf(stderr, "pack: raw=%" PRIu64 " enc=%" PRIu64 " ratio=%.3f %.1f MB/s\n",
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

struct file_sink {
    FILE *f;
    const char *label;
    int failed;
};

static int file_sink_fn(const uint8_t *span, size_t len, void *ctx) {
    struct file_sink *p = ctx;
    if (p->failed) return 0;
    if (len > 0 && fwrite(span, 1, len, p->f) != len) {
        fprintf(stderr, "lzpack: write %s: %s\n", p->label, strerror(errno));
        p->failed = 1;
        return 0;
    }
    return 1;
}

static int cmd_unpack(const char *inpath, const char *dst) {
    int from_stdin = strcmp(inpath, "-") == 0;
    int to_stdout = strcmp(dst, "-") == 0;
    FILE *f = stdin;
    const char *flabel = "<stdin>";
    if (!from_stdin) {
        f = fopen(inpath, "rb");
        if (!f) {
            fprintf(stderr, "lzpack: cannot open %s: %s\n", inpath, strerror(errno));
            return 1;
        }
        flabel = inpath;
    }
    struct file_sink fs = {NULL, NULL, 0};
    struct pipe_sink ps = {NULL, 0};
    int (*sink)(const uint8_t *, size_t, void *) = NULL;
    void *sctx = NULL;
    FILE *tar = NULL;
    if (to_stdout) {
        fs.f = stdout;
        fs.label = "<stdout>";
        sink = file_sink_fn;
        sctx = &fs;
    } else {
        if (!mkdir_p(dst)) {
            fprintf(stderr, "lzpack: cannot mkdir %s: %s\n", dst, strerror(errno));
            if (!from_stdin) fclose(f);
            return 1;
        }
        char qdir[4096], cmd[8192];
        if (!sh_quote(dst, qdir, sizeof qdir)) {
            fprintf(stderr, "lzpack: path too long\n");
            if (!from_stdin) fclose(f);
            return 1;
        }
        int cn = snprintf(cmd, sizeof cmd, "tar -x -f - -C %s", qdir);
        if (cn < 0 || cn >= (int)sizeof cmd) {
            fprintf(stderr, "lzpack: command too long\n");
            if (!from_stdin) fclose(f);
            return 1;
        }
        tar = popen(cmd, "w");
        if (!tar) {
            fprintf(stderr, "lzpack: popen tar: %s\n", strerror(errno));
            if (!from_stdin) fclose(f);
            return 1;
        }
        ps.tar = tar;
        ps.failed = 0;
        sink = pipe_sink_fn;
        sctx = &ps;
    }
    double t0 = now_s();
    uint64_t got_raw = 0, got_enc = 0;
    int ok = reader_run(f, flabel, sink, sctx, &got_raw, &got_enc);
    if (!from_stdin) fclose(f);
    if (to_stdout) {
        if (fs.failed) ok = 0;
        if (fflush(stdout) != 0) {
            fprintf(stderr, "lzpack: flush <stdout>: %s\n", strerror(errno));
            ok = 0;
        }
    } else {
        if (fflush(tar) != 0) { ok = 0; ps.failed = 1; }
        int prc = pclose(tar);
        if (prc != 0) {
            fprintf(stderr, "lzpack: tar exited %d\n", prc);
            ok = 0;
        }
    }
    double dt = now_s() - t0;
    if (ok) {
        fprintf(stderr, "unpack: raw=%" PRIu64 " enc=%" PRIu64 " %.1f MB/s\n",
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
    if (fwrite(hdr, 1, sizeof hdr, tf) != sizeof hdr) {
        fprintf(stderr, "lzpack: selftest: header write failed\n");
        fclose(tf);
        return 0;
    }
    double t0 = now_s();
    size_t off = 0;
    while (off < len) {
        size_t n = len - off > LZPACK_CHUNK_MAX ? LZPACK_CHUNK_MAX : len - off;
        /* writer_chunk/encode_chunk already report their own failures */
        if (!writer_chunk(&w, raw + off, n)) {
            free(w.cbuf);
            fclose(tf);
            return 0;
        }
        off += n;
    }
    double tenc = now_s() - t0;
    uint8_t end[8] = {0, 0, 0, 0, 0, 0, 0, 0};
    if (fwrite(end, 1, 8, tf) != 8) {
        fprintf(stderr, "lzpack: selftest: trailer write failed\n");
        free(w.cbuf);
        fclose(tf);
        return 0;
    }
    long enc_bytes = ftell(tf);
    rewind(tf);
    uint8_t *back = malloc(len ? len : 1);
    if (!back) {
        fprintf(stderr, "lzpack: selftest: out of memory\n");
        free(w.cbuf);
        fclose(tf);
        return 0;
    }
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

/* ---- CLI-level selftest: real tar+pipe roundtrips through argv[0] ---- */

/* Run a shell command; returns its exit status, or -1 if it could not run. */
static int run_status(const char *cmd) {
    int rc = system(cmd);
    if (rc == -1) {
        fprintf(stderr, "lzpack: selftest: cannot run sh: %s\n", strerror(errno));
        return -1;
    }
    if (!WIFEXITED(rc)) {
        fprintf(stderr, "lzpack: selftest: shell did not exit normally\n");
        return -1;
    }
    return WEXITSTATUS(rc);
}

/* snprintf'd command runner: rejects truncation, returns exit status. */
static int run_built(char *cmd, size_t cap, int n) {
    if (n < 0 || n >= (int)cap) {
        fprintf(stderr, "lzpack: selftest: command too long\n");
        return -1;
    }
    return run_status(cmd);
}

/* Quote dir/leaf joined with '/'. Leaf may itself contain '/'. */
static int qjoin(char *dst, size_t cap, const char *dir, const char *leaf) {
    char p[2048];
    int n = snprintf(p, sizeof p, "%s/%s", dir, leaf);
    if (n < 0 || n >= (int)sizeof p) return 0;
    return sh_quote(p, dst, cap);
}

static int write_file(const char *path, const uint8_t *data, size_t len) {
    FILE *f = fopen(path, "wb");
    if (!f) {
        fprintf(stderr, "lzpack: selftest: cannot write %s: %s\n", path,
                strerror(errno));
        return 0;
    }
    size_t w = len == 0 ? 0 : fwrite(data, 1, len, f);
    int cc = fclose(f);
    if ((len == 0 || w == len) && cc == 0) return 1;
    fprintf(stderr, "lzpack: selftest: write failed: %s\n", path);
    return 0;
}

static int write_leaf(const char *tmp, const char *leaf, const uint8_t *data,
                      size_t len) {
    char p[2048];
    int n = snprintf(p, sizeof p, "%s/%s", tmp, leaf);
    if (n < 0 || n >= (int)sizeof p) {
        fprintf(stderr, "lzpack: selftest: path too long\n");
        return 0;
    }
    return write_file(p, data, len);
}

static int mkdir_leaf(const char *tmp, const char *leaf) {
    char p[2048];
    int n = snprintf(p, sizeof p, "%s/%s", tmp, leaf);
    if (n < 0 || n >= (int)sizeof p || !mkdir_p(p)) {
        fprintf(stderr, "lzpack: selftest: cannot mkdir %s/%s\n", tmp, leaf);
        return 0;
    }
    return 1;
}

static void cli_check(const char *name, int cond, int *allok) {
    printf("selftest %-10s %s\n", name, cond ? "OK" : "MISMATCH");
    if (!cond) *allok = 0;
}

static void cleanup_tmp(const char *tmp) {
    /* tmp is our own mkdtemp path ([A-Za-z0-9/.-] only), safe unquoted. */
    char cmd[256];
    int n = snprintf(cmd, sizeof cmd, "rm -rf %s", tmp);
    if (n < 0 || n >= (int)sizeof cmd) return;
    if (run_status(cmd) != 0)
        fprintf(stderr, "lzpack: selftest: warning: cannot remove %s\n", tmp);
}

/* Build fixtures under a fresh mkdtemp, run dir/file/stdio roundtrips plus
 * negative checks (missing src, bad magic, truncated bundle must all exit
 * nonzero with nonempty stderr), then remove the temp dir. */
static void selftest_cli(const char *self, int *allok) {
    char tmp[] = "/tmp/lzpack-selftest-XXXXXX";
    if (!mkdtemp(tmp)) {
        fprintf(stderr, "lzpack: selftest: mkdtemp: %s\n", strerror(errno));
        *allok = 0;
        return;
    }
    int built = mkdir_leaf(tmp, "fix/nested") && mkdir_leaf(tmp, "fix/sub dir") &&
                mkdir_leaf(tmp, "pipeout") && mkdir_leaf(tmp, "stdirout");
    uint8_t *rep = malloc(50 << 10);
    uint8_t *rnd = malloc(200 << 10);
    uint8_t *csv = malloc(100 << 10);
    uint8_t *one = malloc(300 << 10);
    if (!rep || !rnd || !csv || !one) {
        fprintf(stderr, "lzpack: selftest: out of memory\n");
        built = 0;
    } else {
        static const char lor[] = "lorem ipsum dolor sit amet; ";
        for (size_t i = 0; i < (50 << 10); i++)
            rep[i] = (uint8_t)lor[i % (sizeof lor - 1)];
        uint64_t s = 0x51edbeefu;
        for (size_t i = 0; i < (200 << 10); i += 8) {
            uint64_t v = rng_next(&s);
            memcpy(rnd + i, &v, (200 << 10) - i >= 8 ? 8 : (200 << 10) - i);
        }
        size_t o = 0;
        uint64_t row = 0;
        while (o + 64 < (100 << 10)) {
            o += (size_t)snprintf((char *)csv + o, (100 << 10) - o,
                                  "%" PRIu64 ",ktrace,0x%llx,%llu,42,apple\n",
                                  row, (unsigned long long)(row * 2654435761ull),
                                  (unsigned long long)(row % 1000));
            row++;
        }
        for (size_t i = 0; i < (150 << 10); i++)
            one[i] = (uint8_t)('A' + (i % 26));
        s = 0x1f11e5eedu;
        for (size_t i = 150 << 10; i < (300 << 10); i += 8) {
            uint64_t v = rng_next(&s);
            memcpy(one + i, &v, (300 << 10) - i >= 8 ? 8 : (300 << 10) - i);
        }
        if (!write_leaf(tmp, "fix/nested/deep.txt", rep, 50 << 10)) built = 0;
        if (!write_leaf(tmp, "fix/sub dir/spaced.txt",
                        (const uint8_t *)"spaced name ok\n", 15)) built = 0;
        if (!write_leaf(tmp, "fix/empty.bin", (const uint8_t *)"", 0)) built = 0;
        if (!write_leaf(tmp, "fix/rand.bin", rnd, 200 << 10)) built = 0;
        if (!write_leaf(tmp, "fix/rows.csv", csv, o)) built = 0;
        if (!write_leaf(tmp, "one.bin", one, 300 << 10)) built = 0;
        char linkp[2048];
        int ln = snprintf(linkp, sizeof linkp, "%s/fix/link.txt", tmp);
        if (ln < 0 || ln >= (int)sizeof linkp ||
            symlink("nested/deep.txt", linkp) != 0) {
            fprintf(stderr, "lzpack: selftest: symlink failed: %s\n",
                    strerror(errno));
            built = 0;
        }
    }
    free(rep);
    free(rnd);
    free(csv);
    free(one);
    if (!built) {
        *allok = 0;
        cleanup_tmp(tmp);
        return;
    }
    char qself[1024], qfix[1024], qdir[1024], qdirout[1024], qone[1024],
         qonetz[1024], qoneout[1024], qonebin[1024], qpipe[1024], qstdinz[1024],
         qstdiro[1024], qmiss[1024], qneg[1024], qneg2[1024], qneg3[1024],
         qgarb[1024], qtrunc[1024], qe1[1024], qe2[1024], qe3[1024];
    int qok = sh_quote(self, qself, sizeof qself) &&
              qjoin(qfix, sizeof qfix, tmp, "fix") &&
              qjoin(qdir, sizeof qdir, tmp, "dir.tlz") &&
              qjoin(qdirout, sizeof qdirout, tmp, "dirout") &&
              qjoin(qone, sizeof qone, tmp, "one.bin") &&
              qjoin(qonetz, sizeof qonetz, tmp, "one.tlz") &&
              qjoin(qoneout, sizeof qoneout, tmp, "oneout") &&
              qjoin(qonebin, sizeof qonebin, tmp, "oneout/one.bin") &&
              qjoin(qpipe, sizeof qpipe, tmp, "pipeout") &&
              qjoin(qstdinz, sizeof qstdinz, tmp, "stdin.tlz") &&
              qjoin(qstdiro, sizeof qstdiro, tmp, "stdirout") &&
              qjoin(qmiss, sizeof qmiss, tmp, "no-such-path") &&
              qjoin(qneg, sizeof qneg, tmp, "negout") &&
              qjoin(qneg2, sizeof qneg2, tmp, "negout2") &&
              qjoin(qneg3, sizeof qneg3, tmp, "negout3") &&
              qjoin(qgarb, sizeof qgarb, tmp, "garbage.tlz") &&
              qjoin(qtrunc, sizeof qtrunc, tmp, "trunc.tlz") &&
              qjoin(qe1, sizeof qe1, tmp, "e1.log") &&
              qjoin(qe2, sizeof qe2, tmp, "e2.log") &&
              qjoin(qe3, sizeof qe3, tmp, "e3.log");
    if (!qok) {
        fprintf(stderr, "lzpack: selftest: path too long\n");
        *allok = 0;
        cleanup_tmp(tmp);
        return;
    }
    char cmd[16384];
    int n;
    /* 1. dir roundtrip through files */
    n = snprintf(cmd, sizeof cmd, "%s c %s %s && %s x %s %s && diff -r %s %s",
                 qself, qfix, qdir, qself, qdir, qdirout, qfix, qdirout);
    cli_check("dir-rt", run_built(cmd, sizeof cmd, n) == 0, allok);
    /* 2. single-file roundtrip, diff byte-verify */
    n = snprintf(cmd, sizeof cmd, "%s c %s %s && %s x %s %s && diff %s %s",
                 qself, qone, qonetz, qself, qonetz, qoneout, qone, qonebin);
    cli_check("file-rt", run_built(cmd, sizeof cmd, n) == 0, allok);
    /* 3a. stdin tar stream in, file bundle out; then file in, stdout tar out */
    n = snprintf(cmd, sizeof cmd,
                 "set -o pipefail; tar -c -f - -C %s . | %s c - %s && "
                 "%s x %s - | tar -x -f - -C %s && diff -r %s %s",
                 qfix, qself, qstdinz, qself, qstdinz, qstdiro, qfix, qstdiro);
    cli_check("stdio-rt", run_built(cmd, sizeof cmd, n) == 0, allok);
    /* 3b. full pipe: bundle never touches disk */
    n = snprintf(cmd, sizeof cmd,
                 "set -o pipefail; tar -c -f - -C %s . | %s c - - | %s x - - | "
                 "tar -x -f - -C %s && diff -r %s %s",
                 qfix, qself, qself, qpipe, qfix, qpipe);
    cli_check("pipe-rt", run_built(cmd, sizeof cmd, n) == 0, allok);
    /* 4. negatives: nonzero exit + nonempty stderr */
    n = snprintf(cmd, sizeof cmd, "%s c %s %s 2>%s; test $? -ne 0 && test -s %s",
                 qself, qmiss, qneg, qe1, qe1);
    cli_check("neg-miss", run_built(cmd, sizeof cmd, n) == 0, allok);
    n = snprintf(cmd, sizeof cmd,
                 "printf 'junk-bytes-not-tlz!' > %s && "
                 "(%s x %s %s 2>%s; test $? -ne 0) && test -s %s",
                 qgarb, qself, qgarb, qneg2, qe2, qe2);
    cli_check("neg-badmagic", run_built(cmd, sizeof cmd, n) == 0, allok);
    n = snprintf(cmd, sizeof cmd,
                 "head -c 100 %s > %s && (%s x %s %s 2>%s; test $? -ne 0) && test -s %s",
                 qdir, qtrunc, qself, qtrunc, qneg3, qe3, qe3);
    cli_check("neg-trunc", run_built(cmd, sizeof cmd, n) == 0, allok);
    cleanup_tmp(tmp);
}

static int cmd_selftest(const char *self) {
    int allok = 1;
    double e, d, r;
    /* text-like: compressible */
    size_t n1 = 1 << 20;
    uint8_t *b1 = malloc(n1);
    if (!b1) {
        fprintf(stderr, "lzpack: selftest: out of memory\n");
        return 1;
    }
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
    if (!b2) {
        fprintf(stderr, "lzpack: selftest: out of memory\n");
        return 1;
    }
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
    if (!b3) {
        fprintf(stderr, "lzpack: selftest: out of memory\n");
        return 1;
    }
    s = 0xdeadbeefu;
    for (size_t i = 0; i < n3; i += 8) {
        uint64_t v = rng_next(&s);
        memcpy(b3 + i, &v, n3 - i >= 8 ? 8 : n3 - i);
    }
    if (!selftest_case("rand1M", b3, n3, &allok, &e, &d, &r)) allok = 0;
    free(b3);
    /* empty edge */
    if (!selftest_case("empty", NULL, 0, &allok, &e, &d, &r)) allok = 0;
    selftest_cli(self, &allok);
    printf("selftest: %s\n", allok ? "PASS" : "FAIL");
    return allok ? 0 : 1;
}

int main(int argc, char **argv) {
    signal(SIGPIPE, SIG_IGN);
    if (argc == 2 && strcmp(argv[1], "t") == 0) return cmd_selftest(argv[0]);
    if (argc == 4 && strcmp(argv[1], "c") == 0) return cmd_pack(argv[2], argv[3]);
    if (argc == 4 && strcmp(argv[1], "x") == 0) return cmd_unpack(argv[2], argv[3]);
    fprintf(stderr, "usage: lzpack c <src|-> <out.tlz|-> | "
                    "lzpack x <in.tlz|-> <dstdir|-> | lzpack t\n");
    return 1;
}
