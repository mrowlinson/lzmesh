/* enc0_probe.c — encoder zero-return probing, live host codec.
 * Own harness, no LZMESH repo reads. Uses only <compression.h> + own bytes.
 * Build: xcrun clang -g -O0 -o enc0_probe enc0_probe.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <sys/wait.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
#define ALG_E00 ((compression_algorithm)0xE00)

static uint64_t rng_state = 0x123456789ABCDEFULL;
static uint64_t xorshift64(void) {
    uint64_t x = rng_state;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    rng_state = x;
    return x * 0x2545F4914F6CDD1DULL;
}
static void rng_reset(uint64_t seed) { rng_state = seed; }

/* corpora builders, deterministic */
static void fill_periodic(uint8_t *b, size_t n, const uint8_t *pat, size_t plen) {
    for (size_t i = 0; i < n; i++) b[i] = pat[i % plen];
}
static void fill_alpha_rand(uint8_t *b, size_t n, int alpha, uint64_t seed) {
    rng_reset(seed);
    for (size_t i = 0; i < n; i++) b[i] = (uint8_t)(xorshift64() % (uint64_t)alpha);
}
static void fill_textlike(uint8_t *b, size_t n, uint64_t seed) {
    /* word-list text-ish: compressible, multi-block prone */
    static const char *words[] = {"the ","quick ","brown ","fox ","jumps ","over ","lazy ","dog ",
        "lorem ","ipsum ","dolor ","sit ","amet ","mesh ","block ","huffman ","lazy ","parse "};
    int nw = (int)(sizeof(words)/sizeof(words[0]));
    rng_reset(seed);
    size_t o = 0;
    while (o < n) {
        const char *w = words[xorshift64() % (uint64_t)nw];
        size_t wl = strlen(w);
        /* occasionally inject random bytes to defeat single-block collapse */
        if ((xorshift64() % 17) == 0) {
            size_t nb = 1 + (xorshift64() % 8);
            for (size_t k = 0; k < nb && o < n; k++, o++)
                b[o] = (uint8_t)(xorshift64() & 0xFF);
        } else {
            for (size_t k = 0; k < wl && o < n; k++, o++) b[o] = (uint8_t)w[k];
        }
    }
}

/* S2.8 block walk over Apple output. Returns 1 if valid END at final byte. */
static int block_walk(const uint8_t *s, size_t len, int *nblocks_out,
                      size_t *decoded_sum_out, size_t *blocks_out, int maxblocks) {
    size_t pos = 0;
    int nb = 0;
    size_t dsum = 0;
    if (len < 1) return 0;
    while (1) {
        if (pos >= len) return 0;
        uint8_t tag = s[pos];
        if (tag == 0xFF) {
            if (pos != len - 1) return 0;
            if (nblocks_out) *nblocks_out = nb;
            if (decoded_sum_out) *decoded_sum_out = dsum;
            return 1;
        } else if (tag == 0x00) {
            if (pos + 5 > len) return 0;
            uint32_t ds = (uint32_t)s[pos+1] | ((uint32_t)s[pos+2]<<8) |
                          ((uint32_t)s[pos+3]<<16) | ((uint32_t)s[pos+4]<<24);
            if (blocks_out && nb < maxblocks) blocks_out[nb] = 5 + (size_t)ds;
            dsum += ds; nb++;
            pos += 5 + (size_t)ds;
        } else if (tag == 0x01) {
            if (pos + 9 > len) return 0;
            uint32_t ds = (uint32_t)s[pos+1] | ((uint32_t)s[pos+2]<<8) |
                          ((uint32_t)s[pos+3]<<16) | ((uint32_t)s[pos+4]<<24);
            uint16_t fo = (uint16_t)s[pos+7] | ((uint16_t)s[pos+8]<<8);
            size_t blen = (size_t)fo + 10;
            if (blocks_out && nb < maxblocks) blocks_out[nb] = blen;
            dsum += ds; nb++;
            pos += blen;
        } else {
            return 0;
        }
        if (nb > 100000) return 0;
    }
}

static size_t ample_size(size_t srclen) { return srclen + 65536 + 16; }

/* count bytes differing from sentinel in [0,scanlen) */
static size_t count_touched(const uint8_t *b, size_t scanlen, uint8_t sent, size_t *first_out) {
    size_t c = 0; size_t f = (size_t)-1;
    for (size_t i = 0; i < scanlen; i++) {
        if (b[i] != sent) { c++; if (f == (size_t)-1) f = i; }
    }
    if (first_out) *first_out = f;
    return c;
}

static void hex16(const uint8_t *b, size_t n, char *out) {
    size_t m = n < 16 ? n : 16;
    char *p = out;
    for (size_t i = 0; i < m; i++) { sprintf(p, "%02x", b[i]); p += 2; if (i+1<m){*p=' ';p++;} }
    *p = 0;
}

/* run ladder needed+delta for deltas array; prints one line per point */
static void run_ladder(const char *cname, const uint8_t *src, size_t srclen,
                       compression_algorithm alg, const char *algname,
                       size_t needed, const uint8_t *ample_out, int nblocks) {
    size_t ample = ample_size(srclen);
    uint8_t *dst = (uint8_t*)malloc(ample);
    const long deltas[] = {-10,-5,-3,-2,-1,0,1,2};
    printf("# ladder corpus=%s alg=%s srclen=%zu needed=%zu nblocks=%d\n",
           cname, algname, srclen, needed, nblocks);
    for (size_t di = 0; di < sizeof(deltas)/sizeof(deltas[0]); di++) {
        long d = deltas[di];
        long capl = (long)needed + d;
        size_t cap = capl < 0 ? 0 : (size_t)capl;
        memset(dst, 0xA5, ample);
        size_t ret = compression_encode_buffer(dst, cap, src, srclen, NULL, alg);
        size_t first = (size_t)-1;
        size_t touched_total = count_touched(dst, ample, 0xA5, &first);
        size_t touched_incap = 0, touched_beyond = 0;
        if (cap <= ample) {
            size_t f1;
            touched_incap = count_touched(dst, cap, 0xA5, &f1);
            touched_beyond = touched_total - touched_incap;
        }
        /* prefix match vs ample output (only meaningful if ret>0 or touched) */
        int prefix_ok = -1; /* -1 n/a */
        if (ret > 0) {
            prefix_ok = (ret <= ample && memcmp(dst, ample_out, ret) == 0) ? 1 : 0;
        } else if (touched_incap > 0 && cap > 0) {
            size_t cmplen = touched_incap < needed ? touched_incap : needed;
            /* check whether touched prefix equals ample prefix */
            prefix_ok = (memcmp(dst, ample_out, cmplen) == 0) ? 1 : 0;
        }
        char hx[64]; hex16(dst, cap < ample ? cap : 0, hx);
        printf("LADDER c=%s a=%s cap=needed%+ld(%zu) ret=%zu touched_in=%zu touched_beyond=%zu first=%s prefix_vs_ample=%d hx16=[%s]\n",
               cname, algname, d, cap, ret, touched_incap, touched_beyond,
               (first==(size_t)-1?"none":({static char fb[32]; snprintf(fb,32,"%zu",first); fb;})),
               prefix_ok, (cap>0?hx:""));
        fflush(stdout);
    }
    /* extra points: 0,1,needed/2 */
    {
        size_t caps[3] = {0, 1, needed/2};
        for (int i = 0; i < 3; i++) {
            size_t cap = caps[i];
            memset(dst, 0xA5, ample);
            size_t ret = compression_encode_buffer(dst, cap, src, srclen, NULL, alg);
            size_t first=(size_t)-1;
            size_t touched_total = count_touched(dst, ample, 0xA5, &first);
            size_t inb = count_touched(dst, cap<ample?cap:ample, 0xA5, NULL);
            printf("LADDER-X c=%s a=%s cap=%zu ret=%zu touched_in=%zu touched_beyond=%zu\n",
                   cname, algname, cap, ret, inb, touched_total-inb);
        }
    }
    free(dst);
}

/* per-block prefix probes: dst sizes at block-boundary +/-1 */
static void run_prefix(const char *cname, const uint8_t *src, size_t srclen,
                       compression_algorithm alg, const char *algname,
                       size_t needed, const uint8_t *ample_out,
                       size_t *blens, int nblocks) {
    size_t ample = ample_size(srclen);
    uint8_t *dst = (uint8_t*)malloc(ample);
    printf("# prefix corpus=%s alg=%s srclen=%zu needed=%zu nblocks=%d\n",
           cname, algname, srclen, needed, nblocks);
    /* cumulative prefix after k blocks (k=1..nblocks), note END byte = needed includes +1 */
    size_t cum = 0;
    for (int k = 0; k < nblocks; k++) {
        cum += blens[k];
        /* cum = bytes of first k+1 blocks, without END; full stream = cum_total+1 */
        long cands[3] = {(long)cum-1, (long)cum, (long)cum+1};
        for (int ci = 0; ci < 3; ci++) {
            long capl = cands[ci];
            if (capl < 0) continue;
            size_t cap = (size_t)capl;
            if (cap >= needed) continue; /* ladder covers >=needed */
            memset(dst, 0xA5, ample);
            size_t ret = compression_encode_buffer(dst, cap, src, srclen, NULL, alg);
            size_t inb = count_touched(dst, cap, 0xA5, NULL);
            size_t tot = count_touched(dst, ample, 0xA5, NULL);
            int pre = -1;
            if (ret > 0) pre = (memcmp(dst, ample_out, ret)==0);
            else if (inb > 0) {
                size_t cl = inb < needed ? inb : needed;
                pre = (memcmp(dst, ample_out, cl)==0);
            }
            printf("PREFIX c=%s a=%s kblocks=%d/%d cum=%zu cap=%zu(cap-cum=%+ld) ret=%zu in=%zu beyond=%zu prefix=%d\n",
                   cname, algname, k+1, nblocks, cum, cap, capl-(long)cum, ret, inb, tot-inb, pre);
        }
    }
    free(dst);
}

static void test_corpus(const char *cname, uint8_t *src, size_t srclen,
                        compression_algorithm alg, const char *algname) {
    size_t ample = ample_size(srclen);
    uint8_t *out = (uint8_t*)malloc(ample);
    memset(out, 0xA5, ample);
    size_t needed = compression_encode_buffer(out, ample, src, srclen, NULL, alg);
    int nblocks = -1; size_t dsum = 0;
    size_t blens[256];
    int valid = 0;
    if (needed > 0 && needed <= ample) {
        valid = block_walk(out, needed, &nblocks, &dsum, blens, 256);
    }
    printf("AMPLE c=%s a=%s srclen=%zu needed=%zu valid_walk=%d nblocks=%d dsum=%zu ratio=%.4f\n",
           cname, algname, srclen, needed, valid, nblocks, dsum,
           srclen?((double)needed/(double)srclen):0.0);
    if (nblocks >= 0 && nblocks <= 256 && valid) {
        printf("BLENS c=%s a=%s", cname, algname);
        for (int i = 0; i < nblocks; i++) printf(" %zu", blens[i]);
        printf(" END=1 total=%zu\n", needed);
    }
    fflush(stdout);
    if (needed == 0) { free(out); return; }
    run_ladder(cname, src, srclen, alg, algname, needed, out, nblocks);
    if (valid && nblocks >= 1)
        run_prefix(cname, src, srclen, alg, algname, needed, out, blens, nblocks);
    free(out);
}

/* fork-isolated call for NULL-danger probes; returns child exit info + ret via pipe */
static void null_probe_forked(const char *label, uint8_t *dst, size_t dstcap,
                              const uint8_t *src, size_t srclen,
                              compression_algorithm alg) {
    int pfd[2];
    if (pipe(pfd) != 0) { printf("NULL %s pipe-fail\n", label); return; }
    pid_t pid = fork();
    if (pid < 0) { printf("NULL %s fork-fail\n", label); return; }
    if (pid == 0) {
        close(pfd[0]);
        size_t r = compression_encode_buffer(dst, dstcap, src, srclen, NULL, alg);
        ssize_t w = write(pfd[1], &r, sizeof(r));
        (void)w;
        close(pfd[1]);
        _exit(0);
    } else {
        close(pfd[1]);
        size_t r = 0; int got = 0;
        ssize_t n = read(pfd[0], &r, sizeof(r));
        if (n == (ssize_t)sizeof(r)) got = 1;
        close(pfd[0]);
        int st = 0; waitpid(pid, &st, 0);
        if (WIFEXITED(st) && WEXITSTATUS(st)==0 && got)
            printf("NULL label=%s dst=%p cap=%zu src=%p srclen=%zu ret=%zu crashed=0\n",
                   label, (void*)dst, dstcap, (void*)src, srclen, r);
        else if (WIFSIGNALED(st))
            printf("NULL label=%s dst=%p cap=%zu src=%p srclen=%zu crashed=1 sig=%d\n",
                   label, (void*)dst, dstcap, (void*)src, srclen, WTERMSIG(st));
        else
            printf("NULL label=%s dst=%p cap=%zu src=%p srclen=%zu crashed=1 status=%d got=%d\n",
                   label, (void*)dst, dstcap, (void*)src, srclen, st, got);
        fflush(stdout);
    }
}

int main(void) {
    printf("enc0_probe start\n");
    printf("scratch dec_E05=%zu enc_E05=%zu\n",
           compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
           compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    printf("scratch dec_E00=%zu enc_E00=%zu\n",
           compression_decode_scratch_buffer_size(ALG_E00),
           compression_encode_scratch_buffer_size(ALG_E00));
    fflush(stdout);

    /* corpora */
    static uint8_t *b1, *b2, *b3, *b4, *b5;
    size_t n1 = 300000, n2 = 200000, n3 = 60000, n4 = 1000, n5 = 22;
    b1 = malloc(n1); b2 = malloc(n2); b3 = malloc(n3); b4 = malloc(n4); b5 = malloc(n5);
    fill_textlike(b1, n1, 0xC0FFEE1ULL);
    fill_alpha_rand(b2, n2, 32, 0xBEEF2ULL);
    { static const uint8_t pat[] = {'A','B','C','D'}; fill_periodic(b3, n3, pat, 4); }
    fill_alpha_rand(b4, n4, 4, 0x44ULL);
    memset(b5, 'A', n5);

    compression_algorithm algs[2] = {COMPRESSION_LZMESH, ALG_E00};
    const char *algnames[2] = {"E05","E00"};

    for (int ai = 0; ai < 2; ai++) {
        test_corpus("text300k", b1, n1, algs[ai], algnames[ai]);
        test_corpus("alpha32-200k", b2, n2, algs[ai], algnames[ai]);
        test_corpus("ABCD-60k", b3, n3, algs[ai], algnames[ai]);
        test_corpus("alpha4-1k", b4, n4, algs[ai], algnames[ai]);
        test_corpus("A22", b5, n5, algs[ai], algnames[ai]);
    }

    /* NULL / zero-size probes, fork-isolated, both algs */
    printf("# null probes\n");
    static uint8_t tiny[64]; memset(tiny, 'X', sizeof tiny);
    static uint8_t dstbuf[65536]; memset(dstbuf, 0xA5, sizeof dstbuf);
    for (int ai = 0; ai < 2; ai++) {
        char lab[128];
        snprintf(lab, sizeof lab, "%s/dstNULL-cap0-srclen100", algnames[ai]);
        null_probe_forked(lab, NULL, 0, tiny, 100, algs[ai]);
        snprintf(lab, sizeof lab, "%s/dstNULL-cap100-srclen100", algnames[ai]);
        null_probe_forked(lab, NULL, 100, tiny, 100, algs[ai]);
        snprintf(lab, sizeof lab, "%s/dstOK-cap0-srclen100", algnames[ai]);
        null_probe_forked(lab, dstbuf, 0, tiny, 100, algs[ai]);
        snprintf(lab, sizeof lab, "%s/dstOK-srcNULL-len0", algnames[ai]);
        null_probe_forked(lab, dstbuf, sizeof dstbuf, NULL, 0, algs[ai]);
        snprintf(lab, sizeof lab, "%s/dstOK-srcNULL-len100", algnames[ai]);
        null_probe_forked(lab, dstbuf, sizeof dstbuf, NULL, 100, algs[ai]);
        snprintf(lab, sizeof lab, "%s/dstNULL-srcNULL-0", algnames[ai]);
        null_probe_forked(lab, NULL, 0, NULL, 0, algs[ai]);
        snprintf(lab, sizeof lab, "%s/empty-src-len0", algnames[ai]);
        null_probe_forked(lab, dstbuf, sizeof dstbuf, tiny, 0, algs[ai]);
    }

    /* dst-touched detail on 1-byte-short for text300k E05: dump first 64 of dst on fail */
    {
        size_t ample = ample_size(n1);
        uint8_t *o = malloc(ample);
        size_t need = compression_encode_buffer(o, ample, b1, n1, NULL, COMPRESSION_LZMESH);
        uint8_t *d = malloc(ample);
        memset(d, 0xA5, ample);
        size_t r = compression_encode_buffer(d, need-1, b1, n1, NULL, COMPRESSION_LZMESH);
        printf("DETAIL text300k E05 need=%zu cap=need-1 ret=%zu\n", need, r);
        printf("DETAIL dst[0..64):");
        for (int i = 0; i < 64; i++) printf(" %02x", d[i]);
        printf("\nDETAIL ample[0..64):");
        for (int i = 0; i < 64; i++) printf(" %02x", o[i]);
        printf("\n");
        free(o); free(d);
    }

    printf("enc0_probe done\n");
    return 0;
}
