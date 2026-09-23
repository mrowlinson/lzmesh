/* api_edge.c — API edge-case differential: Apple libcompression vs port lzmesh_.
 *
 * Black-box: exercises buffer-API edges (NULL/0-size/overlap/small-out/
 * invalid-level/garbage/truncated) on BOTH sides in forked children
 * (crash-safe), compares rc + output bytes. No codec logic, no format consts.
 *
 * Build: cc -O2 -std=c11 -Wall -Wextra -I<portrepo>/include -o api_edge
 *        api_edge.c <portrepo>/liblzmesh.a -lcompression
 * Run: ./api_edge   (prints TSV: case \t apple \t port \t verdict)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <signal.h>
#include <unistd.h>
#include <sys/wait.h>
#include <compression.h>
#include "lzmesh.h"

#define ALG(lvl) (0xE00 | (lvl))  /* full-form ids: E00/E01/E05/E09 only via valid levels */

static uint8_t g_text[4096];
static uint8_t g_ablob[8192];   /* apple E05 encoding of g_text (built at init) */
static size_t g_alen;
static uint8_t g_pblob[8192];   /* port L5 encoding of g_text */
static size_t g_plen;

static void sha16(const uint8_t *b, size_t n, char out[17]) {
    /* FNV-1a 64 for short digest (equality only, not crypto) */
    uint64_t h = 1469598103934665603ULL;
    for (size_t i = 0; i < n; i++) { h ^= b[i]; h *= 1099511628211ULL; }
    sprintf(out, "%016llx", (unsigned long long)h);
}

/* ---- one-call wrappers returning rc, filling digest of bytes written ---- */
typedef struct { size_t rc; char sha[17]; } Res;

static Res apple_enc(const uint8_t *dst, size_t dcap, const uint8_t *src, size_t slen,
                     void *scratch, int alg) {
    Res r;
    uint8_t *tmp = NULL;
    const uint8_t *darg = dst;
    if (dst == NULL && dcap > 0) { /* pass NULL through intentionally */ }
    size_t n = compression_encode_buffer((uint8_t *)darg, dcap,
                                         (uint8_t *)src, slen, scratch, alg);
    r.rc = n;
    if (dst != NULL && n > 0 && n <= dcap) sha16(dst, n, r.sha);
    else if (n == 0) strcpy(r.sha, "-");
    else strcpy(r.sha, "OOB");
    (void)tmp;
    return r;
}
static Res port_enc(const uint8_t *dst, size_t dcap, const uint8_t *src, size_t slen,
                    void *scratch, int level) {
    Res r;
    size_t n = lzmesh_encode((uint8_t *)dst, dcap, src, slen, scratch, level);
    r.rc = n;
    if (dst != NULL && n > 0 && n <= dcap) sha16(dst, n, r.sha);
    else if (n == 0) strcpy(r.sha, "-");
    else strcpy(r.sha, "OOB");
    return r;
}
static Res apple_dec(const uint8_t *dst, size_t dcap, const uint8_t *src, size_t slen,
                     void *scratch) {
    Res r;
    size_t n = compression_decode_buffer((uint8_t *)dst, dcap,
                                         (uint8_t *)src, slen, scratch,
                                         COMPRESSION_LZMESH);
    r.rc = n;
    if (dst != NULL && n > 0 && n <= dcap) sha16(dst, n, r.sha);
    else if (n == 0) strcpy(r.sha, "-");
    else strcpy(r.sha, "OOB");
    return r;
}
static Res port_dec(const uint8_t *dst, size_t dcap, const uint8_t *src, size_t slen,
                    void *scratch) {
    Res r;
    size_t n = lzmesh_decode((uint8_t *)dst, dcap, src, slen, scratch);
    r.rc = n;
    if (dst != NULL && n > 0 && n <= dcap) sha16(dst, n, r.sha);
    else if (n == 0) strcpy(r.sha, "-");
    else strcpy(r.sha, "OOB");
    return r;
}

/* ---- case fns: side 0=apple, 1=port ---- */
static uint8_t *newbuf(size_t n) { uint8_t *b = malloc(n ? n : 1); memset(b, 0xA5, n ? n : 1); return b; }

static Res c_enc_empty(int side, int *alg_out) {
    /* n=0 valid selector */
    uint8_t *d = newbuf(64);
    Res r = side ? port_enc(d, 64, g_text, 0, NULL, 5)
                 : apple_enc(d, 64, g_text, 0, NULL, COMPRESSION_LZMESH);
    free(d); return r;
}
static Res c_enc_nullsrc0(int side, int *a) {
    uint8_t *d = newbuf(64);
    Res r = side ? port_enc(d, 64, NULL, 0, NULL, 5)
                 : apple_enc(d, 64, NULL, 0, NULL, COMPRESSION_LZMESH);
    free(d); return r;
}
static Res c_enc_nullsrcN(int side, int *a) {
    uint8_t *d = newbuf(64);
    Res r = side ? port_enc(d, 64, NULL, 100, NULL, 5)
                 : apple_enc(d, 64, NULL, 100, NULL, COMPRESSION_LZMESH);
    free(d); return r;
}
static Res c_enc_nulldst0(int side, int *a) {
    Res r = side ? port_enc(NULL, 0, g_text, 100, NULL, 5)
                 : apple_enc(NULL, 0, g_text, 100, NULL, COMPRESSION_LZMESH);
    return r;
}
static Res c_enc_nulldstN(int side, int *a) {
    Res r = side ? port_enc(NULL, 64, g_text, 100, NULL, 5)
                 : apple_enc(NULL, 64, g_text, 100, NULL, COMPRESSION_LZMESH);
    return r;
}
static Res c_enc_cap0(int side, int *a) {
    uint8_t *d = newbuf(64);
    Res r = side ? port_enc(d, 0, g_text, 100, NULL, 5)
                 : apple_enc(d, 0, g_text, 100, NULL, COMPRESSION_LZMESH);
    free(d); return r;
}
static Res c_enc_tiny1(int side, int *a) {
    uint8_t *d = newbuf(64);
    Res r = side ? port_enc(d, 1, g_text, 100, NULL, 5)
                 : apple_enc(d, 1, g_text, 100, NULL, COMPRESSION_LZMESH);
    free(d); return r;
}
static Res c_enc_tiny7(int side, int *a) {
    uint8_t *d = newbuf(64);
    Res r = side ? port_enc(d, 7, g_text, 100, NULL, 5)
                 : apple_enc(d, 7, g_text, 100, NULL, COMPRESSION_LZMESH);
    free(d); return r;
}
static Res c_enc_badlevel(int side, int *a) {
    uint8_t *d = newbuf(8192);
    Res r = side ? port_enc(d, 8192, g_text, 100, NULL, 2)
                 : apple_enc(d, 8192, g_text, 100, NULL, 0xE02);
    free(d); return r;
}
static Res c_enc_neglevel(int side, int *a) {
    uint8_t *d = newbuf(8192);
    Res r = side ? port_enc(d, 8192, g_text, 100, NULL, -1)
                 : apple_enc(d, 8192, g_text, 100, NULL, -1);
    free(d); return r;
}
static Res c_enc_inplace(int side, int *a) {
    /* dst == src, big shared buffer */
    uint8_t *b = newbuf(16384);
    memcpy(b, g_text, 4096);
    Res r = side ? port_enc(b, 16384, b, 100, NULL, 5)
                 : apple_enc(b, 16384, b, 100, NULL, COMPRESSION_LZMESH);
    free(b); return r;
}
static Res c_enc_overlap(int side, int *a) {
    /* dst = src+16 overlap */
    uint8_t *b = newbuf(16384);
    memcpy(b, g_text, 4096);
    Res r = side ? port_enc(b + 16, 16000, b, 100, NULL, 5)
                 : apple_enc(b + 16, 16000, b, 100, NULL, COMPRESSION_LZMESH);
    free(b); return r;
}
static Res c_enc_nullscratch_vs_sized(int side, int *a) {
    /* NULL scratch vs canonical scratch must agree; report sized-call rc */
    uint8_t *d1 = newbuf(8192), *d2 = newbuf(8192);
    Res r;
    if (side) {
        size_t sn = lzmesh_encode_scratch_size(5);
        void *sc = malloc(sn ? sn : 1);
        size_t n1 = lzmesh_encode(d1, 8192, g_text, 4096, NULL, 5);
        size_t n2 = lzmesh_encode(d2, 8192, g_text, 4096, sc, 5);
        r.rc = (n1 == n2 && memcmp(d1, d2, n1) == 0) ? n1 : (size_t)-1;
        if (n1 && n1 != (size_t)-1) sha16(d1, n1, r.sha); else strcpy(r.sha, n1==n2?"-":"MISMATCH");
        free(sc);
    } else {
        size_t sn = compression_encode_scratch_buffer_size(COMPRESSION_LZMESH);
        void *sc = malloc(sn ? sn : 1);
        size_t n1 = compression_encode_buffer(d1, 8192, g_text, 4096, NULL, COMPRESSION_LZMESH);
        size_t n2 = compression_encode_buffer(d2, 8192, g_text, 4096, sc, COMPRESSION_LZMESH);
        r.rc = (n1 == n2 && memcmp(d1, d2, n1) == 0) ? n1 : (size_t)-1;
        if (n1 && n1 != (size_t)-1) sha16(d1, n1, r.sha); else strcpy(r.sha, n1==n2?"-":"MISMATCH");
        free(sc);
    }
    /* cross-side verdict must test the PROPERTY (null==sized), not blob parity */
    if (strcmp(r.sha, "MISMATCH") && r.rc != (size_t)-1) { r.rc = 1; strcpy(r.sha, "SELFOK"); }
    else if (r.rc == (size_t)-1) { r.rc = 0; strcpy(r.sha, "MISMATCH"); }
    free(d1); free(d2); return r;
}
static Res c_dec_empty(int side, int *a) {
    uint8_t *d = newbuf(64);
    Res r = side ? port_dec(d, 64, g_text, 0, NULL)
                 : apple_dec(d, 64, g_text, 0, NULL);
    free(d); return r;
}
static Res c_dec_nullsrc0(int side, int *a) {
    uint8_t *d = newbuf(64);
    Res r = side ? port_dec(d, 64, NULL, 0, NULL)
                 : apple_dec(d, 64, NULL, 0, NULL);
    free(d); return r;
}
static Res c_dec_nullsrcN(int side, int *a) {
    uint8_t *d = newbuf(64);
    Res r = side ? port_dec(d, 64, NULL, 10, NULL)
                 : apple_dec(d, 64, NULL, 10, NULL);
    free(d); return r;
}
static Res c_dec_nulldst0(int side, int *a) {
    Res r = side ? port_dec(NULL, 0, g_ablob, g_alen, NULL)
                 : apple_dec(NULL, 0, g_ablob, g_alen, NULL);
    return r;
}
static Res c_dec_nulldstN(int side, int *a) {
    Res r = side ? port_dec(NULL, 64, g_ablob, g_alen, NULL)
                 : apple_dec(NULL, 64, g_ablob, g_alen, NULL);
    return r;
}
static Res c_dec_cap0(int side, int *a) {
    uint8_t *d = newbuf(64);
    Res r = side ? port_dec(d, 0, g_ablob, g_alen, NULL)
                 : apple_dec(d, 0, g_ablob, g_alen, NULL);
    free(d); return r;
}
static Res c_dec_tiny1(int side, int *a) {
    /* tiny dst on SAME valid apple stream both sides: silent correct prefix? */
    uint8_t *d = newbuf(64);
    Res r = side ? port_dec(d, 1, g_ablob, g_alen, NULL)
                 : apple_dec(d, 1, g_ablob, g_alen, NULL);
    free(d); return r;
}
static Res c_dec_tiny100(int side, int *a) {
    uint8_t *d = newbuf(4096);
    Res r = side ? port_dec(d, 100, g_ablob, g_alen, NULL)
                 : apple_dec(d, 100, g_ablob, g_alen, NULL);
    free(d); return r;
}
static Res c_enc_normal100(int side, int *a) {
    uint8_t *d = newbuf(8192);
    Res r = side ? port_enc(d, 8192, g_text, 100, NULL, 5)
                 : apple_enc(d, 8192, g_text, 100, NULL, COMPRESSION_LZMESH);
    free(d); return r;
}
static Res c_enc_normal4096(int side, int *a) {
    uint8_t *d = newbuf(8192);
    Res r = side ? port_enc(d, 8192, g_text, 4096, NULL, 5)
                 : apple_enc(d, 8192, g_text, 4096, NULL, COMPRESSION_LZMESH);
    free(d); return r;
}
static Res c_enc_level0(int side, int *a) {
    uint8_t *d = newbuf(8192);
    Res r = side ? port_enc(d, 8192, g_text, 4096, NULL, 0)
                 : apple_enc(d, 8192, g_text, 4096, NULL, 0xE00);
    free(d); return r;
}
static Res c_enc_level1(int side, int *a) {
    uint8_t *d = newbuf(8192);
    Res r = side ? port_enc(d, 8192, g_text, 4096, NULL, 1)
                 : apple_enc(d, 8192, g_text, 4096, NULL, 0xE01);
    free(d); return r;
}
static Res c_enc_level9(int side, int *a) {
    uint8_t *d = newbuf(8192);
    Res r = side ? port_enc(d, 8192, g_text, 4096, NULL, 9)
                 : apple_enc(d, 8192, g_text, 4096, NULL, 0xE09);
    free(d); return r;
}
static Res c_dec_apple_full(int side, int *a) {
    /* BOTH decode the APPLE blob full-size: decoder parity on apple bytes */
    uint8_t *d = newbuf(4096);
    Res r = side ? port_dec(d, 4096, g_ablob, g_alen, NULL)
                 : apple_dec(d, 4096, g_ablob, g_alen, NULL);
    free(d); return r;
}
static Res c_dec_port_full(int side, int *a) {
    /* BOTH decode the PORT blob full-size: is port output apple-readable? */
    uint8_t *d = newbuf(4096);
    if (!g_plen) { Res r = {0, "-"}; free(d); return r; }
    Res r = side ? port_dec(d, 4096, g_pblob, g_plen, NULL)
                 : apple_dec(d, 4096, g_pblob, g_plen, NULL);
    free(d); return r;
}
static Res c_dec_garbage(int side, int *a) {
    uint8_t *d = newbuf(4096);
    static uint8_t gb[256];
    for (int i = 0; i < 256; i++) gb[i] = (uint8_t)(i * 31 + 7);
    Res r = side ? port_dec(d, 4096, gb, 256, NULL)
                 : apple_dec(d, 4096, gb, 256, NULL);
    free(d); return r;
}
static Res c_dec_trunc(int side, int *a) {
    /* valid apple stream truncated to half */
    uint8_t *d = newbuf(4096);
    Res r = side ? port_dec(d, 4096, g_ablob, g_alen / 2, NULL)
                 : apple_dec(d, 4096, g_ablob, g_alen / 2, NULL);
    free(d); return r;
}
static Res c_dec_1byte(int side, int *a) {
    uint8_t *d = newbuf(4096);
    static const uint8_t one[1] = { 0x00 };
    Res r = side ? port_dec(d, 4096, one, 1, NULL)
                 : apple_dec(d, 4096, one, 1, NULL);
    free(d); return r;
}
static Res c_dec_ff(int side, int *a) {
    /* lone END marker */
    uint8_t *d = newbuf(4096);
    static const uint8_t one[1] = { 0xFF };
    Res r = side ? port_dec(d, 4096, one, 1, NULL)
                 : apple_dec(d, 4096, one, 1, NULL);
    free(d); return r;
}
static Res c_dec_inplace(int side, int *a) {
    /* SAME apple blob in-place both sides */
    uint8_t *b = newbuf(16384);
    memcpy(b, g_ablob, g_alen);
    Res r = side ? port_dec(b, 16384, b, g_alen, NULL)
                 : apple_dec(b, 16384, b, g_alen, NULL);
    free(b); return r;
}
static Res c_sizer_valid(int side, int *a) {
    /* decoded_size on valid stream (port-only API; apple side = decode probe) */
    Res r;
    if (side) {
        r.rc = lzmesh_decoded_size(g_ablob, g_alen);
        strcpy(r.sha, "-");
    } else {
        uint8_t *d = newbuf(1 << 20);
        size_t n = compression_decode_buffer(d, 1 << 20, g_ablob, g_alen,
                                             NULL, COMPRESSION_LZMESH);
        r.rc = n; strcpy(r.sha, "-");
        free(d);
    }
    return r;
}
static Res c_sizer_garbage(int side, int *a) {
    Res r;
    static uint8_t gb[256];
    for (int i = 0; i < 256; i++) gb[i] = (uint8_t)(i * 31 + 7);
    if (side) { r.rc = lzmesh_decoded_size(gb, 256); strcpy(r.sha, "-"); }
    else { r.rc = 0; strcpy(r.sha, "N/A"); }
    return r;
}
static Res c_sizer_empty(int side, int *a) {
    Res r;
    if (side) { r.rc = lzmesh_decoded_size(g_text, 0); strcpy(r.sha, "-"); }
    else { r.rc = 0; strcpy(r.sha, "N/A"); }
    return r;
}
static Res c_scratch_sizes(int side, int *a) {
    Res r;
    if (side) {
        size_t e = lzmesh_encode_scratch_size(5) + lzmesh_encode_scratch_size(0)
                 + lzmesh_encode_scratch_size(1) + lzmesh_encode_scratch_size(9);
        size_t d = lzmesh_decode_scratch_size();
        r.rc = e ^ (d * 31);
        snprintf(r.sha, 17, "%zu/%zu", e, d);
    } else {
        size_t e = compression_encode_scratch_buffer_size(0xE00)
                 + compression_encode_scratch_buffer_size(0xE01)
                 + compression_encode_scratch_buffer_size(COMPRESSION_LZMESH)
                 + compression_encode_scratch_buffer_size(0xE09);
        size_t d = compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
        r.rc = e ^ (d * 31);
        snprintf(r.sha, 17, "%zu/%zu", e, d);
    }
    return r;
}

typedef Res (*casefn)(int side, int *aux);
static struct { const char *name; casefn fn; } CASES[] = {
    { "enc_empty_n0", c_enc_empty },
    { "enc_nullsrc_len0", c_enc_nullsrc0 },
    { "enc_nullsrc_lenN", c_enc_nullsrcN },
    { "enc_nulldst_cap0", c_enc_nulldst0 },
    { "enc_nulldst_capN", c_enc_nulldstN },
    { "enc_cap0", c_enc_cap0 },
    { "enc_tiny1", c_enc_tiny1 },
    { "enc_tiny7", c_enc_tiny7 },
    { "enc_badlevel_E02", c_enc_badlevel },
    { "enc_neglevel", c_enc_neglevel },
    { "enc_inplace", c_enc_inplace },
    { "enc_overlap", c_enc_overlap },
    { "enc_null_vs_sized_scratch", c_enc_nullscratch_vs_sized },
    { "enc_normal_100", c_enc_normal100 },
    { "enc_normal_4096", c_enc_normal4096 },
    { "enc_level0_4096", c_enc_level0 },
    { "enc_level1_4096", c_enc_level1 },
    { "enc_level9_4096", c_enc_level9 },
    { "dec_apple_blob_full", c_dec_apple_full },
    { "dec_port_blob_full", c_dec_port_full },
    { "dec_empty_n0", c_dec_empty },
    { "dec_nullsrc_len0", c_dec_nullsrc0 },
    { "dec_nullsrc_lenN", c_dec_nullsrcN },
    { "dec_nulldst_cap0", c_dec_nulldst0 },
    { "dec_nulldst_capN", c_dec_nulldstN },
    { "dec_cap0", c_dec_cap0 },
    { "dec_tiny1_valid", c_dec_tiny1 },
    { "dec_tiny100_valid", c_dec_tiny100 },
    { "dec_garbage", c_dec_garbage },
    { "dec_trunc_half", c_dec_trunc },
    { "dec_1byte_00", c_dec_1byte },
    { "dec_1byte_FF", c_dec_ff },
    { "dec_inplace", c_dec_inplace },
    { "sizer_valid", c_sizer_valid },
    { "sizer_garbage", c_sizer_garbage },
    { "sizer_empty", c_sizer_empty },
    { "scratch_sizes", c_scratch_sizes },
    { NULL, NULL },
};

static const char *signame(int sig) {
    switch (sig) {
    case SIGSEGV: return "SIGSEGV"; case SIGABRT: return "SIGABRT";
    case SIGBUS: return "SIGBUS"; case SIGILL: return "SIGILL";
    case SIGFPE: return "SIGFPE"; default: return "SIG?";
    }
}

/* run one (case, side) in a forked child; parent gets "rc sha" or signal */
static void run_child(int ci, int side, char *out, size_t outn) {
    int pfd[2];
    if (pipe(pfd)) { snprintf(out, outn, "PIPEFAIL"); return; }
    pid_t pid = fork();
    if (pid < 0) { snprintf(out, outn, "FORKFAIL"); return; }
    if (pid == 0) {
        close(pfd[0]);
        int aux = 0;
        Res r = CASES[ci].fn(side, &aux);
        char msg[128];
        int m = snprintf(msg, sizeof msg, "rc=%zu sha=%s", r.rc, r.sha);
        ssize_t w = write(pfd[1], msg, (size_t)m);
        (void)w;
        close(pfd[1]);
        _exit(0);
    }
    close(pfd[1]);
    char buf[128]; memset(buf, 0, sizeof buf);
    ssize_t n = read(pfd[0], buf, sizeof buf - 1);
    (void)n;
    close(pfd[0]);
    int st = 0;
    waitpid(pid, &st, 0);
    if (WIFSIGNALED(st))
        snprintf(out, outn, "CRASH-%s", signame(WTERMSIG(st)));
    else if (!WIFEXITED(st) || WEXITSTATUS(st) != 0)
        snprintf(out, outn, "EXIT-%d%s", WEXITSTATUS(st), buf[0] ? buf : "");
    else if (!buf[0])
        snprintf(out, outn, "NOOUT");
    else
        snprintf(out, outn, "%s", buf);
}

int main(void) {
    /* deterministic text-ish corpus */
    const char *words[] = { "the", "mesh", "block", "token", "stream", "Apple",
                            "codec", "battery", "seed", "bytes", "encode", "decode" };
    unsigned seed = 0x12345;
    size_t pos = 0;
    while (pos < sizeof g_text) {
        seed = seed * 1103515245 + 12345;
        const char *w = words[(seed >> 16) % 12];
        size_t wl = strlen(w);
        if (pos + wl + 1 > sizeof g_text) break;
        memcpy(g_text + pos, w, wl); pos += wl;
        g_text[pos++] = ' ';
    }
    /* reference blobs (direct calls; if these fail, note + continue) */
    g_alen = compression_encode_buffer(g_ablob, sizeof g_ablob, g_text,
                                       sizeof g_text, NULL, COMPRESSION_LZMESH);
    g_plen = lzmesh_encode(g_pblob, sizeof g_pblob, g_text, sizeof g_text, NULL, 5);
    printf("# apple_ref_blob=%zu port_ref_blob=%zu\n", g_alen, g_plen);

    int agree = 0, total = 0;
    printf("case\tapple\tport\tverdict\n");
    for (int ci = 0; CASES[ci].name; ci++) {
        char ao[128], po[128];
        run_child(ci, 0, ao, sizeof ao);
        run_child(ci, 1, po, sizeof po);
        /* sizer_garbage/empty: apple side N/A by design -> verdict from port rc only */
        int ok;
        if (!strcmp(CASES[ci].name, "sizer_garbage") ||
            !strcmp(CASES[ci].name, "sizer_empty"))
            ok = !strncmp(po, "rc=0 ", 5);
        else
            ok = !strcmp(ao, po);
        total++; agree += ok;
        printf("%s\t%s\t%s\t%s\n", CASES[ci].name, ao, po, ok ? "AGREE" : "DIFF");
        fflush(stdout);
    }
    printf("# agree=%d total=%d\n", agree, total);
    return agree == total ? 0 : 1;
}
