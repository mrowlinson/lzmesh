/* errprobe — LZMESH failure-mode probe (clean-room black-box).
 * Build: xcrun clang -g -O0 -o errprobe errprobe.c -lcompression
 * Usage: ./errprobe [dylib_path|host]   (default host = RTLD_DEFAULT via -lcompression)
 * Only Apple codec via compression_{encode,decode}_buffer. No other impl.
 */
#include <compression.h>
#include <dlfcn.h>
#include <errno.h>
#include <inttypes.h>
#include <signal.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

typedef size_t (*enc_fn_t)(uint8_t*, size_t, const uint8_t*, size_t, const uint8_t*, compression_algorithm);
typedef size_t (*dec_fn_t)(uint8_t*, size_t, const uint8_t*, size_t, const uint8_t*, compression_algorithm);

static enc_fn_t p_enc = NULL;
static dec_fn_t p_dec = NULL;

static uint64_t fnv1a64(const uint8_t *b, size_t n) {
    uint64_t h = 14695981039346656037ULL;
    for (size_t i = 0; i < n; i++) { h ^= b[i]; h *= 1099511628211ULL; }
    return h;
}

static size_t count_changed(const uint8_t *b, size_t n, uint8_t pat) {
    size_t c = 0;
    for (size_t i = 0; i < n; i++) if (b[i] != pat) c++;
    return c;
}

static void hex16(char *out, const uint8_t *b, size_t n) {
    size_t m = n < 16 ? n : 16;
    char *p = out;
    for (size_t i = 0; i < m; i++) { sprintf(p, "%02x", b[i]); p += 2; if (i+1<m){*p=' ';p++;} }
    *p = 0;
}

/* Decode one cell. dst pre-filled with pattern. Prints evidence line. */
static void cell_decode(const char *id, const char *desc,
                        const uint8_t *src, size_t src_len,
                        size_t dst_size, uint8_t pat) {
    uint8_t *dst = NULL;
    if (dst_size > 0) {
        dst = malloc(dst_size);
        if (!dst) { printf("%s | MALLOC-FAIL\n", id); fflush(stdout); return; }
        memset(dst, pat, dst_size);
    }
    /* src may be NULL only in forked tests; here assume non-NULL or len 0 with dummy */
    errno = 0;
    size_t ret = p_dec(dst, dst_size, src, src_len, NULL, COMPRESSION_LZMESH);
    int er = errno;
    uint64_t h = dst_size ? fnv1a64(dst, dst_size) : 0;
    size_t ch = dst_size ? count_changed(dst, dst_size, pat) : 0;
    char hx[64]; hx[0]=0;
    if (dst_size) hex16(hx, dst, dst_size);
    printf("%s | %s | ret=%zu errno=%d chg=%zu/%zu hash=%016" PRIx64 " head=[%s]\n",
           id, desc, ret, er, ch, dst_size, h, hx);
    fflush(stdout);
    free(dst);
}

/* Decode with byte-precise beyond-ds check for oversize test. */
static void cell_oversize(const char *id, const uint8_t *src, size_t src_len,
                          size_t ds, const uint8_t *orig) {
    size_t cap = ds * 2;
    uint8_t pat = 0xAA;
    uint8_t *dst = malloc(cap);
    memset(dst, pat, cap);
    errno = 0;
    size_t ret = p_dec(dst, cap, src, src_len, NULL, COMPRESSION_LZMESH);
    int er = errno;
    size_t ch_total = count_changed(dst, cap, pat);
    size_t ch_beyond = 0;
    for (size_t i = ds; i < cap; i++) if (dst[i] != pat) ch_beyond++;
    int prefix_ok = (ret >= ds) ? (memcmp(dst, orig, ds) == 0) : 0;
    /* prefix check when ret==ds */
    if (ret == ds) prefix_ok = (memcmp(dst, orig, ds) == 0);
    uint64_t h = fnv1a64(dst, cap);
    char hx[64]; hex16(hx, dst, cap);
    printf("%s | oversize-dst cap=2*ds=%zu ds=%zu | ret=%zu errno=%d chg_total=%zu chg_beyond_ds=%zu prefix_ok=%d hash=%016" PRIx64 " head=[%s]\n",
           id, cap, ds, ret, er, ch_total, ch_beyond, prefix_ok, h, hx);
    fflush(stdout);
    free(dst);
}

static void cell_undersize(const char *id, const uint8_t *src, size_t src_len,
                           size_t ds, const uint8_t *orig) {
    size_t cap = ds - 1;
    uint8_t pat = 0xAA;
    uint8_t *dst = malloc(cap ? cap : 1);
    if (cap) memset(dst, pat, cap);
    errno = 0;
    size_t ret = p_dec(dst, cap, src, src_len, NULL, COMPRESSION_LZMESH);
    int er = errno;
    size_t ch = cap ? count_changed(dst, cap, pat) : 0;
    int prefix_ok = 0;
    if (ret == cap && cap > 0) prefix_ok = (memcmp(dst, orig, cap) == 0);
    else if (ret > 0 && ret <= cap) prefix_ok = (memcmp(dst, orig, ret) == 0);
    uint64_t h = cap ? fnv1a64(dst, cap) : 0;
    char hx[64]; hx[0]=0; if (cap) hex16(hx, dst, cap);
    printf("%s | undersize-dst cap=ds-1=%zu ds=%zu | ret=%zu errno=%d chg=%zu prefix_ok=%d hash=%016" PRIx64 " head=[%s]\n",
           id, cap, ds, ret, er, ch, prefix_ok, h, hx);
    fflush(stdout);
    free(dst);
}

/* Encode cell. */
static void cell_encode(const char *id, const char *desc,
                        const uint8_t *src, size_t src_len,
                        size_t dst_size, uint8_t pat) {
    uint8_t *dst = NULL;
    if (dst_size > 0) {
        dst = malloc(dst_size);
        if (!dst) { printf("%s | MALLOC-FAIL\n", id); fflush(stdout); return; }
        memset(dst, pat, dst_size);
    }
    errno = 0;
    size_t ret = p_enc(dst, dst_size, src, src_len, NULL, COMPRESSION_LZMESH);
    int er = errno;
    uint64_t h = dst_size ? fnv1a64(dst, dst_size) : 0;
    size_t ch = dst_size ? count_changed(dst, dst_size, pat) : 0;
    char hx[64]; hx[0]=0;
    if (dst_size) hex16(hx, dst, dst_size);
    printf("%s | %s | ret=%zu errno=%d chg=%zu/%zu hash=%016" PRIx64 " head=[%s]\n",
           id, desc, ret, er, ch, dst_size, h, hx);
    fflush(stdout);
    free(dst);
}

/* Fork wrapper for potentially crashing cells. Child runs fn, parent reports signal/exit. */
typedef void (*child_fn_t)(void);
static void fork_cell(const char *id, const char *desc, child_fn_t fn) {
    fflush(stdout);
    pid_t pid = fork();
    if (pid < 0) { printf("%s | %s | FORK-FAIL errno=%d\n", id, desc, errno); fflush(stdout); return; }
    if (pid == 0) {
        fn();
        fflush(stdout);
        _exit(0);
    } else {
        int st = 0;
        waitpid(pid, &st, 0);
        if (WIFEXITED(st)) {
            printf("%s | %s | child_exit=%d\n", id, desc, WEXITSTATUS(st));
        } else if (WIFSIGNALED(st)) {
            printf("%s | %s | CRASH signal=%d (%s)\n", id, desc, WTERMSIG(st), strsignal(WTERMSIG(st)));
        } else {
            printf("%s | %s | child_status=%d\n", id, desc, st);
        }
        fflush(stdout);
    }
}

/* Globals for forked children (simple). */
static const uint8_t *G_src = NULL; static size_t G_srclen = 0;
static size_t G_dstsize = 0;

static void child_dec_null_dst(void) {
    errno = 0;
    /* dst NULL with nonzero size */
    size_t ret = p_dec(NULL, G_dstsize, G_src, G_srclen, NULL, COMPRESSION_LZMESH);
    int er = errno;
    printf("CHILD dec_null_dst | ret=%zu errno=%d\n", ret, er);
}
static void child_dec_null_src(void) {
    uint8_t *dst = malloc(G_dstsize);
    memset(dst, 0xAA, G_dstsize);
    errno = 0;
    size_t ret = p_dec(dst, G_dstsize, NULL, G_srclen, NULL, COMPRESSION_LZMESH);
    int er = errno;
    uint64_t h = fnv1a64(dst, G_dstsize);
    size_t ch = count_changed(dst, G_dstsize, 0xAA);
    printf("CHILD dec_null_src | ret=%zu errno=%d chg=%zu hash=%016" PRIx64 "\n", ret, er, ch, h);
    free(dst);
}
static void child_dec_null_both(void) {
    errno = 0;
    size_t ret = p_dec(NULL, G_dstsize, NULL, G_srclen, NULL, COMPRESSION_LZMESH);
    int er = errno;
    printf("CHILD dec_null_both | ret=%zu errno=%d\n", ret, er);
}
static void child_enc_null_dst(void) {
    errno = 0;
    size_t ret = p_enc(NULL, G_dstsize, G_src, G_srclen, NULL, COMPRESSION_LZMESH);
    int er = errno;
    printf("CHILD enc_null_dst | ret=%zu errno=%d\n", ret, er);
}
static void child_enc_null_src(void) {
    uint8_t *dst = malloc(G_dstsize);
    memset(dst, 0xBB, G_dstsize);
    errno = 0;
    size_t ret = p_enc(dst, G_dstsize, NULL, G_srclen, NULL, COMPRESSION_LZMESH);
    int er = errno;
    uint64_t h = fnv1a64(dst, G_dstsize);
    size_t ch = count_changed(dst, G_dstsize, 0xBB);
    printf("CHILD enc_null_src | ret=%zu errno=%d chg=%zu hash=%016" PRIx64 "\n", ret, er, ch, h);
    free(dst);
}

int main(int argc, char **argv) {
    const char *dylib = (argc > 1) ? argv[1] : "host";
    void *h = NULL;
    if (strcmp(dylib, "host") == 0 || strcmp(dylib, "-") == 0) {
        h = dlopen(NULL, RTLD_NOW);
        printf("dylib: host RTLD_DEFAULT handle=%p\n", h);
    } else {
        h = dlopen(dylib, RTLD_NOW);
        printf("dylib: %s handle=%p err=%s\n", dylib, h, h? "": dlerror());
        if (!h) return 2;
    }
    p_enc = (enc_fn_t)dlsym(h, "compression_encode_buffer");
    p_dec = (dec_fn_t)dlsym(h, "compression_decode_buffer");
    printf("sym: enc=%p dec=%p\n", (void*)p_enc, (void*)p_dec);
    if (!p_enc || !p_dec) return 3;
    /* scratch sizes */
    size_t (*p_dec_scratch)(compression_algorithm) = dlsym(h, "compression_decode_scratch_buffer_size");
    size_t (*p_enc_scratch)(compression_algorithm) = dlsym(h, "compression_encode_scratch_buffer_size");
    if (p_dec_scratch) printf("dec_scratch(0xE05)=%zu\n", p_dec_scratch(COMPRESSION_LZMESH));
    if (p_enc_scratch) printf("enc_scratch(0xE05)=%zu\n", p_enc_scratch(COMPRESSION_LZMESH));
    fflush(stdout);

    /* Build valid corpus via encoder. */
    size_t nB = 10000;
    uint8_t *inB = malloc(nB);
    memset(inB, 'A', nB);
    size_t capE = nB + 1024;
    uint8_t *encB = malloc(capE);
    size_t eB = p_enc(encB, capE, inB, nB, NULL, COMPRESSION_LZMESH);
    printf("VALID-B: in=%zu enc=%zu head:", nB, eB);
    for (size_t i = 0; i < (eB<16?eB:16); i++) printf(" %02x", encB[i]);
    printf("\n");

    /* Text corpus 50K for HUFFMAN likelihood */
    const char *sent = "The quick brown fox jumps over the lazy dog. ";
    size_t sl = strlen(sent);
    size_t nT = 50000;
    uint8_t *inT = malloc(nT);
    for (size_t i = 0; i < nT; i++) inT[i] = sent[i % sl];
    size_t capT = nT + 1024;
    uint8_t *encT = malloc(capT);
    size_t eT = p_enc(encT, capT, inT, nT, NULL, COMPRESSION_LZMESH);
    printf("VALID-T: in=%zu enc=%zu head:", nT, eT);
    for (size_t i = 0; i < (eT<16?eT:16); i++) printf(" %02x", encT[i]);
    printf("\n");
    fflush(stdout);

    /* Sanity decode of valid streams */
    {
        uint8_t *d = malloc(nB); memset(d, 0xAA, nB);
        errno = 0; size_t r = p_dec(d, nB, encB, eB, NULL, COMPRESSION_LZMESH);
        printf("SANITY-B | dec ret=%zu expect=%zu match=%d errno=%d\n", r, nB, r==nB && memcmp(d,inB,nB)==0, errno);
        free(d);
        uint8_t *d2 = malloc(nT); memset(d2, 0xAA, nT);
        errno = 0; size_t r2 = p_dec(d2, nT, encT, eT, NULL, COMPRESSION_LZMESH);
        printf("SANITY-T | dec ret=%zu expect=%zu match=%d errno=%d\n", r2, nT, r2==nT && memcmp(d2,inT,nT)==0, errno);
        free(d2);
    }
    fflush(stdout);

    /* (a) reject taxonomy, dst 4096 pat AA */
    printf("--- (a) decode REJECT taxonomy dst=4096 pat=AA ---\n");
    {
        static const uint8_t t_badtag[] = {0x02};
        cell_decode("A1", "badtag 02 len1", t_badtag, sizeof t_badtag, 4096, 0xAA);
        static const uint8_t t_trunchdr[] = {0x00,0x01,0x00};
        cell_decode("A2", "trunc-header 00-01-00 len3", t_trunchdr, sizeof t_trunchdr, 4096, 0xAA);
        /* A3 kraft-bad crafted: 01 1e000000 0a00 1600 [00] [8x00] [05 00 00 18] [02 00 01 00 00 00 01 00 00 00] ff */
        static const uint8_t t_kraft[] = {
            0x01,0x1e,0x00,0x00,0x00,0x0a,0x00,0x16,0x00,
            0x00,
            0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,
            0x05,0x00,0x00,0x18,
            0x02,0x00,0x01,0x00,0x00,0x00,0x01,0x00,0x00,0x00,
            0xff
        };
        cell_decode("A3", "kraft-bad HUFFMAN meta-all-zero len33", t_kraft, sizeof t_kraft, 4096, 0xAA);
        /* A4 R>ceiling: decoded_size 0x80000000 */
        static const uint8_t t_ceil[] = {
            0x01,0x00,0x00,0x00,0x80,0x0b,0x00,0x0b,0x00,
            0x41,0x00,
            0x00,0x00,0x01,0x00,0x00,0x00,0x01,0x00,0x00,0x00,
            0xff
        };
        cell_decode("A4", "R>ceiling decoded_size=0x80000000 len22", t_ceil, sizeof t_ceil, 4096, 0xAA);
        /* A5 C13: d=8 at written=1 */
        static const uint8_t t_c13[] = {
            0x01,0x14,0x00,0x00,0x00,0x0c,0x00,0x0c,0x00,
            0x41,0x31,0x07,
            0x00,0x00,0x01,0x00,0x00,0x00,0x01,0x00,0x01,0x00,
            0xff
        };
        cell_decode("A5", "C13-violation d=8@written1 len23", t_c13, sizeof t_c13, 4096, 0xAA);
        static const uint8_t t_c13ctrl[] = {
            0x01,0x14,0x00,0x00,0x00,0x0c,0x00,0x0c,0x00,
            0x41,0x31,0x00,
            0x00,0x00,0x01,0x00,0x00,0x00,0x01,0x00,0x01,0x00,
            0xff
        };
        cell_decode("A5-CTRL", "C13-control d=1 valid expect20", t_c13ctrl, sizeof t_c13ctrl, 4096, 0xAA);
        /* A6 trunc mid-token: valid-B truncated to half */
        size_t half = eB / 2;
        if (half < 10) half = eB > 10 ? 10 : eB;
        if (half > 0 && half < eB) {
            char d[64]; snprintf(d, sizeof d, "trunc-mid valid-B[0:%zu] of %zu", half, eB);
            cell_decode("A6", d, encB, half, 4096, 0xAA);
        } else {
            printf("A6 | SKIP eB=%zu too small\n", eB);
        }
        /* A6b: valid-B minus 1 (missing END) */
        if (eB > 1) {
            char d[64]; snprintf(d, sizeof d, "trunc-noEND valid-B[0:%zu] of %zu", eB-1, eB);
            cell_decode("A6b", d, encB, eB-1, 4096, 0xAA);
        }
        /* A7 empty */
        static const uint8_t dummy = 0x00;
        cell_decode("A7", "empty src_len0", &dummy, 0, 4096, 0xAA);
        /* A8 1B-ff */
        static const uint8_t t_ff[] = {0xff};
        cell_decode("A8", "1B-ff END-only", t_ff, sizeof t_ff, 4096, 0xAA);
        /* extra: foreign (zlib header) */
        static const uint8_t t_foreign[] = {0x78,0x9c,0x03,0x00};
        cell_decode("A9-X", "foreign zlib-hdr", t_foreign, sizeof t_foreign, 4096, 0xAA);
    }

    /* (b) oversize */
    printf("--- (b) oversize-dst ---\n");
    if (eB > 0) cell_oversize("B1", encB, eB, nB, inB);
    if (eT > 0) cell_oversize("B2", encT, eT, nT, inT);

    /* (c) undersize */
    printf("--- (c) undersize-dst ---\n");
    if (eB > 0 && nB > 1) cell_undersize("C1", encB, eB, nB, inB);
    if (eT > 0 && nT > 1) cell_undersize("C2", encT, eT, nT, inT);
    /* extreme undersize cap=1 */
    if (eB > 0) {
        uint8_t *dst = malloc(1); dst[0]=0xAA;
        errno=0; size_t r=p_dec(dst,1,encB,eB,NULL,COMPRESSION_LZMESH); int er=errno;
        printf("C3 | cap1 valid-B | ret=%zu errno=%d byte0=%02x expect41=%d\n", r, er, dst[0], dst[0]==0x41);
        free(dst);
    }

    /* (d) NULL / zero lens, forked where risky */
    printf("--- (d) NULL/zero decode ---\n");
    {
        static const uint8_t dummy = 0x00;
        /* D-zero sizes without NULL: safe inline */
        cell_decode("D1", "dst_size0 src=valid-B", encB, eB, 0, 0xAA);
        cell_decode("D2", "src_len0 dst4096 (dup A7)", &dummy, 0, 4096, 0xAA);
        /* NULL dst forked */
        G_src = encB; G_srclen = eB; G_dstsize = nB;
        fork_cell("D3", "dec NULL-dst cap=nB", child_dec_null_dst);
        /* NULL src forked */
        G_src = NULL; G_srclen = eB; G_dstsize = 4096;
        fork_cell("D4", "dec NULL-src len=eB", child_dec_null_src);
        /* NULL both */
        G_src = NULL; G_srclen = eB; G_dstsize = 4096;
        fork_cell("D5", "dec NULL-both", child_dec_null_both);
        /* NULL dst + size 0: arguably safe, still fork */
        G_src = encB; G_srclen = eB; G_dstsize = 0;
        fork_cell("D6", "dec NULL-dst size0", child_dec_null_dst);
        /* NULL src + len 0 */
        G_src = NULL; G_srclen = 0; G_dstsize = 4096;
        fork_cell("D7", "dec NULL-src len0", child_dec_null_src);
    }

    /* (e) encode-side */
    printf("--- (e) encode-side ---\n");
    {
        /* E1: want-1 */
        if (eB > 1) {
            uint8_t *dst = malloc(eB-1); memset(dst, 0xBB, eB-1);
            errno=0; size_t r=p_enc(dst, eB-1, inB, nB, NULL, COMPRESSION_LZMESH); int er=errno;
            size_t ch=count_changed(dst, eB-1, 0xBB); uint64_t h=fnv1a64(dst,eB-1);
            char hx[64]; hex16(hx,dst,eB-1);
            printf("E1 | enc dst=want-1 (%zu of %zu) | ret=%zu errno=%d chg=%zu hash=%016" PRIx64 " head=[%s]\n",
                   eB-1, eB, r, er, ch, h, hx);
            free(dst);
        }
        /* E1b: exact want */
        {
            uint8_t *dst = malloc(eB); memset(dst, 0xBB, eB);
            errno=0; size_t r=p_enc(dst, eB, inB, nB, NULL, COMPRESSION_LZMESH); int er=errno;
            int same = (r==eB && memcmp(dst,encB,eB)==0);
            printf("E1b | enc dst=want (%zu) | ret=%zu errno=%d byte_ident=%d\n", eB, r, er, same);
            free(dst);
        }
        /* E2: dst size 0 */
        cell_encode("E2", "enc dst_size0", inB, nB, 0, 0xBB);
        /* E3: empty input */
        {
            static const uint8_t dummy=0;
            uint8_t *dst = malloc(16); memset(dst,0xBB,16);
            errno=0; size_t r=p_enc(dst,16,&dummy,0,NULL,COMPRESSION_LZMESH); int er=errno;
            printf("E3 | enc empty src_len0 cap16 | ret=%zu errno=%d bytes:", r, er);
            for (size_t i=0;i<(r<8?r:8);i++) printf(" %02x", dst[i]);
            printf(" expect_ff=%d\n", r==1 && dst[0]==0xff);
            free(dst);
        }
        /* E4/E5 forked NULLs */
        G_src = inB; G_srclen = nB; G_dstsize = capE;
        fork_cell("E4", "enc NULL-dst", child_enc_null_dst);
        G_src = NULL; G_srclen = nB; G_dstsize = capE;
        fork_cell("E5", "enc NULL-src len=nB", child_enc_null_src);
        G_src = NULL; G_srclen = 0; G_dstsize = capE;
        fork_cell("E6", "enc NULL-src len0", child_enc_null_src);
    }

    printf("DONE\n");
    free(inB); free(encB); free(inT); free(encT);
    return 0;
}
