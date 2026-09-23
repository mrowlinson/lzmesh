/* af_worker.c — single-case API fuzz worker (one proc per case).
 * Usage: af_worker <port|apple> <CASE> [args...]
 * Prints RESULT line (+ DETAIL lines). Exit 0 on clean completion.
 * Crash/hang observed by parent driver (signal/timeout).
 *
 * Port via linked liblzmesh.a (black-box). Apple via dlopen public
 * compression_*_buffer API. Oracle ids found by alg_sweep: LZMESH =
 * 0xE00/0xE01/0xE05/0xE09 for levels 0/1/5/9 (dec_scratch 65536,
 * empty enc -> 1x 0xFF, cross-decode verified in xcheck).
 */
#include <dlfcn.h>
#include <errno.h>
#include <pthread.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/time.h>
#include <unistd.h>
#include <stdint.h>
#include <stddef.h>
#include "lzmesh.h"

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t,
                         void *, int);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t,
                         void *, int);
typedef size_t (*ssz_fn)(int);

static enc_fn AE;
static dec_fn AD;
static ssz_fn AEE, ADD;
static int is_apple;

/* ---------- utils ---------- */
static uint64_t fnv(const uint8_t *b, size_t n) {
    uint64_t h = 1469598103934665603ULL;
    for (size_t i = 0; i < n; i++) {
        h ^= b[i];
        h *= 1099511628211ULL;
    }
    return h;
}
static uint64_t rng_state = 0x243F6A8885A308D3ULL;
static uint8_t rnd(void) {
    rng_state = rng_state * 6364136223846793005ULL + 1442695040888963407ULL;
    return (uint8_t)(rng_state >> 33);
}
static long now_ms(void) {
    struct timeval tv;
    gettimeofday(&tv, NULL);
    return (long)(tv.tv_sec * 1000 + tv.tv_usec / 1000);
}
static void fill_canary(uint8_t *b, size_t n) {
    for (size_t i = 0; i < n; i++) b[i] = (uint8_t)(0xC9 ^ (i & 0x3F));
}
static size_t canary_diff(const uint8_t *b, size_t n) {
    size_t d = 0;
    for (size_t i = 0; i < n; i++)
        if (b[i] != (uint8_t)(0xC9 ^ (i & 0x3F))) d++;
    return d;
}

/* unified encode/decode entry. G_fullid=1: lvl is a full algorithm id
 * passed verbatim to both targets (R2 M1 boundary cases). */
static int G_fullid = 0;
static size_t do_enc(uint8_t *dst, size_t cap, const uint8_t *src,
                     size_t len, void *sc, int lvl) {
    if (!is_apple) return lzmesh_encode(dst, cap, src, len, sc, lvl);
    return AE(dst, cap, src, len, sc, G_fullid ? lvl : 0xE00 + lvl);
}
static size_t do_dec(uint8_t *dst, size_t cap, const uint8_t *src,
                     size_t len, void *sc) {
    if (!is_apple) return lzmesh_decode(dst, cap, src, len, sc);
    return AD(dst, cap, src, len, sc, 0xE01);
}

/* ---------- fixtures ---------- */
#define NINP 7
/* 0:empty 1:1B 2:7B 3:32Bpat 4:1Ktext 5:4Krand 6:64Kzero */
static uint8_t INP[70000 * 2];
static size_t ILEN[NINP] = {0, 1, 7, 32, 1024, 4096, 65536};
static size_t IOFF[NINP];
/* port-raw streams: PS[lvl_idx][inp] ; apple compressed: ASC[inp] */
static uint8_t PSTREAM[4][NINP][70000];
static size_t PSLEN[4][NINP];
static uint8_t ASTREAM[NINP][70000];
static size_t ASLEN[NINP];
static const int LEVELS[4] = {0xE00, 0xE01, 0xE05, 0xE09};

static void build_fixtures(void) {
    size_t off = 0;
    for (int i = 0; i < NINP; i++) {
        IOFF[i] = off;
        off += ILEN[i];
    }
    INP[IOFF[1]] = 0x41;
    memcpy(INP + IOFF[2], "ABCDEFG", 7);
    for (size_t i = 0; i < 32; i++)
        INP[IOFF[3] + i] = (uint8_t)(0x41 + (i % 26));
    const char *sent = "the quick brown fox jumps over the lazy dog. ";
    for (size_t i = 0; i < 1024; i++)
        INP[IOFF[4] + i] = (uint8_t)sent[i % strlen(sent)];
    for (size_t i = 0; i < 4096; i++) INP[IOFF[5] + i] = rnd();
    memset(INP + IOFF[6], 0, 65536);
    static uint8_t sc[16 << 20];
    for (int l = 0; l < 4; l++)
        for (int i = 0; i < NINP; i++)
            PSLEN[l][i] = lzmesh_encode(PSTREAM[l][i], sizeof PSTREAM[l][i],
                                        INP + IOFF[i], ILEN[i], sc,
                                        LEVELS[l]);
    if (AE) {
        for (int i = 0; i < NINP; i++)
            ASLEN[i] = AE(ASTREAM[i], sizeof ASTREAM[i], INP + IOFF[i],
                          ILEN[i], sc, 0xE01);
    }
}

/* ---------- result ---------- */
static const char *G_case;
static char G_args[128];
static void result(size_t ret, int e0, int e1, uint64_t h0, uint64_t h1,
                   long sdiff, int canok, const char *ref, long wall,
                   const char *note) {
    printf("RESULT t=%s c=%s a=%s ret=%zu errno=%d->%d src=%llx/%llx:%ld "
           "dstcan=%d ref=%s wall=%ld note=%s\n",
           is_apple ? "apple" : "port", G_case, G_args, ret, e0, e1,
           (unsigned long long)h0, (unsigned long long)h1, sdiff, canok,
           ref, wall, note);
}

/* scratch alloc: bytes + 64 canary guard; returns ptr, sets *guard_off */
static uint8_t *guard_alloc(size_t bytes, size_t *total) {
    size_t t = bytes + 64;
    uint8_t *p = malloc(t ? t : 1);
    if (!p) {
        fprintf(stderr, "OOM\n");
        exit(2);
    }
    fill_canary(p + bytes, 64);
    if (total) *total = t;
    return p;
}

/* ---------- encode cases ---------- */
static uint8_t BIGD[90000 + 64];
static uint8_t SCR[16 << 20];
static uint8_t DSCR[1 << 20];

static void c_E_ND_CAP(int lvl, int iid, size_t cap) {
    /* dst NULL. caller-violation unless cap==0; port must fail closed. */
    const uint8_t *src = INP + IOFF[iid];
    size_t len = ILEN[iid];
    uint64_t h0 = fnv(src, len);
    errno = EIO;
    long t = now_ms();
    size_t r = do_enc(NULL, cap, src, len, SCR, lvl);
    long w = now_ms() - t;
    int e1 = errno;
    uint64_t h1 = fnv(src, len);
    char note[64];
    snprintf(note, sizeof note, "cap%zu_len%zu", cap, len);
    result(r, EIO, e1, h0, h1, (long)(h0 != h1), 1, "NA", w, note);
}

static void c_E_NS_LEN(int lvl, size_t len) {
    memset(BIGD, 0xAA, 90000);
    fill_canary(BIGD + 90000, 64);
    errno = EIO;
    long t = now_ms();
    size_t r = do_enc(BIGD, 90000, NULL, len, SCR, lvl);
    long w = now_ms() - t;
    int e1 = errno;
    char note[64];
    snprintf(note, sizeof note, "srclen%zu", len);
    /* src pointer NULL: nothing to hash; report sentinel */
    result(r, EIO, e1, 0, 0, -1, (int)(canary_diff(BIGD + 90000, 64) == 0),
           "NA", w, note);
}

static void c_E_CAP(int lvl, int iid, size_t cap, int nullsc) {
    const uint8_t *src = INP + IOFF[iid];
    size_t len = ILEN[iid];
    uint8_t *dst = guard_alloc(cap, NULL);
    fill_canary(dst, cap);
    uint64_t h0 = fnv(src, len);
    /* reference: full-size encode */
    static uint8_t ref[90000];
    size_t rfull = do_enc(ref, sizeof ref, src, len, SCR, lvl);
    errno = EIO;
    long t = now_ms();
    size_t r = do_enc(dst, cap, src, len, nullsc ? NULL : SCR, lvl);
    long w = now_ms() - t;
    int e1 = errno;
    uint64_t h1 = fnv(src, len);
    int canok = (int)(canary_diff(dst + cap, 64) == 0);
    char rcmp[32] = "NA";
    if (r && r == rfull && memcmp(dst, ref, r) == 0)
        strcpy(rcmp, "EQ");
    else if (r)
        strcpy(rcmp, "DIFF");
    char note[64];
    snprintf(note, sizeof note, "full%zu_nsc%d", rfull, nullsc);
    result(r, EIO, e1, h0, h1, (long)(h0 != h1), canok, rcmp, w, note);
    free(dst);
}

static void c_E_EXTRA(int lvl, int iid) {
    /* exact-cap == needed: must equal big-cap output */
    const uint8_t *src = INP + IOFF[iid];
    size_t len = ILEN[iid];
    static uint8_t ref[90000];
    size_t rfull = do_enc(ref, sizeof ref, src, len, SCR, lvl);
    uint8_t *dst = guard_alloc(rfull, NULL);
    fill_canary(dst, rfull);
    errno = EIO;
    long t = now_ms();
    size_t r = do_enc(dst, rfull, src, len, SCR, lvl);
    long w = now_ms() - t;
    int e1 = errno;
    int canok = (int)(canary_diff(dst + rfull, 64) == 0);
    char rcmp[32];
    if (r == rfull && (r == 0 || memcmp(dst, ref, r) == 0))
        strcpy(rcmp, "EQ");
    else
        snprintf(rcmp, sizeof rcmp, "DIFF_full%zu", rfull);
    uint64_t h0 = fnv(src, len);
    result(r, EIO, e1, h0, h0, 0, canok, rcmp, w, "exact-cap");
    free(dst);
}

static void c_E_INPLACE(int lvl, int iid) {
    const uint8_t *src = INP + IOFF[iid];
    size_t len = ILEN[iid];
    static uint8_t ref[90000];
    size_t rfull = do_enc(ref, sizeof ref, src, len, SCR, lvl);
    size_t bufsz = (len > rfull ? len : rfull) + 64;
    uint8_t *buf = guard_alloc(bufsz, NULL);
    memcpy(buf, src, len);
    fill_canary(buf + (len > rfull ? len : rfull), 64);
    errno = EIO;
    long t = now_ms();
    size_t r = do_enc(buf, bufsz - 64, buf, len, SCR, lvl);
    long w = now_ms() - t;
    int e1 = errno;
    int canok = (int)(canary_diff(buf + bufsz - 64, 64) == 0);
    char rcmp[32];
    if (r == rfull && (r == 0 || memcmp(buf, ref, r) == 0))
        strcpy(rcmp, "EQ");
    else
        snprintf(rcmp, sizeof rcmp, "DIFF_full%zu", rfull);
    result(r, EIO, e1, 0, 0, -1, canok, rcmp, w, "inplace");
    free(buf);
}

static void c_E_OVL(int lvl, int iid, long off) {
    /* dst = base+off, src = base (overlap iff off < len) */
    const uint8_t *src = INP + IOFF[iid];
    size_t len = ILEN[iid];
    static uint8_t ref[90000];
    size_t rfull = do_enc(ref, sizeof ref, src, len, SCR, lvl);
    size_t base = (size_t)(off < 0 ? -off : 0);
    size_t doff = base + (off < 0 ? 0 : (size_t)off);
    size_t soff = base + (off < 0 ? (size_t)(-off) : 0);
    size_t total = (soff + len > doff + rfull ? soff + len : doff + rfull)
                   + 64;
    uint8_t *mem = guard_alloc(total, NULL);
    memset(mem, 0xAA, total - 64);
    uint8_t *d = mem + base + (off < 0 ? 0 : (size_t)off);
    const uint8_t *s = mem + base + (off < 0 ? (size_t)(-off) : 0);
    memcpy((uint8_t *)s, src, len);
    size_t cap = total - 64 - (size_t)(d - mem);
    if (cap > 89000) cap = 89000;
    errno = EIO;
    long t = now_ms();
    size_t r = do_enc(d, cap, s, len, SCR, lvl);
    long w = now_ms() - t;
    int e1 = errno;
    int canok = (int)(canary_diff(mem + total, 64) == 0);
    char rcmp[32];
    if (r == rfull && (r == 0 || memcmp(d, ref, r) == 0))
        strcpy(rcmp, "EQ");
    else
        snprintf(rcmp, sizeof rcmp, "DIFF_full%zu", rfull);
    char note[64];
    snprintf(note, sizeof note, "off%ld", off);
    result(r, EIO, e1, 0, 0, -1, canok, rcmp, w, note);
    free(mem);
}

static void c_E_UNAL(int lvl, int iid, int doff, int soff, int coff) {
    const uint8_t *src = INP + IOFF[iid];
    size_t len = ILEN[iid];
    static uint8_t ref[90000];
    size_t rfull = do_enc(ref, sizeof ref, src, len, SCR, lvl);
    uint8_t *dst = guard_alloc(89000 + 8, NULL);
    uint8_t *sb = malloc(len + 8);
    uint8_t *sc = malloc(16777216 + 8);
    memcpy(sb + soff, src, len);
    errno = EIO;
    long t = now_ms();
    size_t r = do_enc(dst + doff, 89000, sb + soff, len, sc + coff, lvl);
    long w = now_ms() - t;
    int e1 = errno;
    uint64_t h1 = fnv(sb + soff, len);
    char rcmp[32];
    if (r == rfull && (r == 0 || memcmp(dst + doff, ref, r) == 0))
        strcpy(rcmp, "EQ");
    else
        snprintf(rcmp, sizeof rcmp, "DIFF_full%zu", rfull);
    char note[64];
    snprintf(note, sizeof note, "d%d_s%d_c%d", doff, soff, coff);
    result(r, EIO, e1, fnv(src, len), h1, (long)(fnv(src, len) != h1), 1,
           rcmp, w, note);
    free(dst);
    free(sb);
    free(sc);
}

static void c_E_TSCR(int lvl, int iid, size_t bytes) {
    const uint8_t *src = INP + IOFF[iid];
    size_t len = ILEN[iid];
    static uint8_t ref[90000];
    size_t rfull = do_enc(ref, sizeof ref, src, len, SCR, lvl);
    uint8_t *sc = guard_alloc(bytes, NULL);
    memset(sc, 0x5A, bytes);
    static uint8_t dst[90000];
    fill_canary(dst, sizeof dst);
    errno = EIO;
    long t = now_ms();
    size_t r = do_enc(dst, sizeof dst, src, len, sc, lvl);
    long w = now_ms() - t;
    int e1 = errno;
    size_t smashed = canary_diff(sc + bytes, 64);
    char rcmp[32];
    if (r == rfull && (r == 0 || memcmp(dst, ref, r) == 0))
        strcpy(rcmp, "EQ");
    else
        snprintf(rcmp, sizeof rcmp, "DIFF_full%zu", rfull);
    char note[64];
    snprintf(note, sizeof note, "sc%zu_oob%zu", bytes, smashed);
    printf("DETAIL t=%s c=%s oob_after_scratch=%zu\n",
           is_apple ? "apple" : "port", G_case, smashed);
    result(r, EIO, e1, fnv(src, len), fnv(src, len), 0, 1, rcmp, w, note);
    free(sc);
}

static void c_E_DET(int lvl, int iid) {
    const uint8_t *src = INP + IOFF[iid];
    size_t len = ILEN[iid];
    static uint8_t d1[90000], d2[90000];
    fill_canary(d1, sizeof d1);
    fill_canary(d2, sizeof d2);
    size_t r1 = do_enc(d1, sizeof d1, src, len, SCR, lvl);
    size_t r2 = do_enc(d2, sizeof d2, src, len, SCR, lvl);
    char rcmp[32];
    if (r1 == r2 && (r1 == 0 || memcmp(d1, d2, r1) == 0))
        strcpy(rcmp, "EQ");
    else
        strcpy(rcmp, "NONDET");
    /* residue: how much past-ret clobbered (informational only per Q24) */
    size_t cl1 = 0, cl2 = 0;
    for (size_t i = r1; i < sizeof d1; i++) {
        if (d1[i] != (uint8_t)(0xC9 ^ (i & 0x3F))) cl1++;
        if (d2[i] != (uint8_t)(0xC9 ^ (i & 0x3F))) cl2++;
    }
    int resdet = 1;
    for (size_t i = r1; i < sizeof d1; i++)
        if (d1[i] != d2[i]) {
            resdet = 0;
            break;
        }
    printf("DETAIL t=%s c=%s clob1=%zu clob2=%zu resdet=%d\n",
           is_apple ? "apple" : "port", G_case, cl1, cl2, resdet);
    char note[64];
    snprintf(note, sizeof note, "clob%zu/%zu_resdet%d", cl1, cl2, resdet);
    result(r1, 0, 0, fnv(src, len), fnv(src, len), 0, 1, rcmp, 0, note);
}

/* ---------- decode cases ---------- */
/* sid: lvl_idx*10+inp (port stream) or 100+inp (apple stream) */
static const uint8_t *stream_ptr(int sid, size_t *len, int *inp) {
    if (sid >= 100) {
        *len = ASLEN[sid - 100];
        *inp = sid - 100;
        return ASTREAM[sid - 100];
    }
    int l = sid / 10, i = sid % 10;
    *len = PSLEN[l][i];
    *inp = i;
    return PSTREAM[l][i];
}

static void c_D_ND_CAP(int sid, size_t cap) {
    size_t len;
    int inp;
    const uint8_t *src = stream_ptr(sid, &len, &inp);
    uint64_t h0 = fnv(src, len);
    errno = EIO;
    long t = now_ms();
    size_t r = do_dec(NULL, cap, src, len, DSCR);
    long w = now_ms() - t;
    int e1 = errno;
    char note[64];
    snprintf(note, sizeof note, "cap%zu_slen%zu", cap, len);
    result(r, EIO, e1, h0, fnv(src, len), (long)(h0 != fnv(src, len)), 1,
           "NA", w, note);
}

static void c_D_NS_LEN(size_t len) {
    memset(BIGD, 0xAA, 90000);
    fill_canary(BIGD + 90000, 64);
    errno = EIO;
    long t = now_ms();
    size_t r = do_dec(BIGD, 90000, NULL, len, DSCR);
    long w = now_ms() - t;
    int e1 = errno;
    char note[64];
    snprintf(note, sizeof note, "srclen%zu", len);
    result(r, EIO, e1, 0, 0, -1,
           (int)(canary_diff(BIGD + 90000, 64) == 0), "NA", w, note);
}

static void c_D_CAP(int sid, size_t cap, int nullsc) {
    size_t len;
    int inp;
    const uint8_t *src = stream_ptr(sid, &len, &inp);
    static uint8_t ref[90000];
    size_t rfull = do_dec(ref, sizeof ref, src, len, DSCR);
    uint8_t *dst = guard_alloc(cap, NULL);
    fill_canary(dst, cap);
    uint64_t h0 = fnv(src, len);
    errno = EIO;
    long t = now_ms();
    size_t r = do_dec(dst, cap, src, len, nullsc ? NULL : DSCR);
    long w = now_ms() - t;
    int e1 = errno;
    int canok = (int)(canary_diff(dst + cap, 64) == 0);
    char rcmp[40] = "NA";
    if (r == rfull && rfull > 0 && memcmp(dst, ref, r) == 0)
        strcpy(rcmp, "EQ");
    else if (cap < rfull && r == cap && memcmp(dst, ref, r) == 0)
        strcpy(rcmp, "TRUNC-OK");
    else if (r)
        snprintf(rcmp, sizeof rcmp, "DIFF_full%zu", rfull);
    else if (rfull == 0)
        strcpy(rcmp, "R0R0");
    char note[64];
    snprintf(note, sizeof note, "full%zu_nsc%d", rfull, nullsc);
    result(r, EIO, e1, h0, fnv(src, len), (long)(h0 != fnv(src, len)),
           canok, rcmp, w, note);
    free(dst);
}

static void c_D_INPLACE(int sid) {
    size_t len;
    int inp;
    const uint8_t *src = stream_ptr(sid, &len, &inp);
    static uint8_t ref[90000];
    size_t rfull = do_dec(ref, sizeof ref, src, len, DSCR);
    size_t bufsz = (len > rfull ? len : rfull) + 64;
    if (rfull == 0) bufsz = len + 70000 + 64; /* unknown out size: roomy */
    uint8_t *buf = guard_alloc(bufsz, NULL);
    memcpy(buf, src, len);
    errno = EIO;
    long t = now_ms();
    size_t r = do_dec(buf, bufsz - 64, buf, len, DSCR);
    long w = now_ms() - t;
    int e1 = errno;
    int canok = (int)(canary_diff(buf + bufsz, 64) == 0);
    char rcmp[40];
    if (r == rfull && (r == 0 || memcmp(buf, ref, r) == 0))
        strcpy(rcmp, "EQ");
    else
        snprintf(rcmp, sizeof rcmp, "DIFF_full%zu", rfull);
    result(r, EIO, e1, 0, 0, -1, canok, rcmp, w, "inplace");
    free(buf);
}

static void c_D_OVL(int sid, long off) {
    size_t len;
    int inp;
    const uint8_t *src = stream_ptr(sid, &len, &inp);
    static uint8_t ref[90000];
    size_t rfull = do_dec(ref, sizeof ref, src, len, DSCR);
    size_t outroom = rfull ? rfull : 70000;
    size_t base = (size_t)(off < 0 ? -off : 0);
    size_t doff = base + (off < 0 ? 0 : (size_t)off);
    size_t soff = base + (off < 0 ? (size_t)(-off) : 0);
    size_t total = (soff + len > doff + outroom ? soff + len
                                               : doff + outroom)
                   + 64;
    uint8_t *mem = guard_alloc(total, NULL);
    memset(mem, 0xAA, total - 64);
    uint8_t *d = mem + base + (off < 0 ? 0 : (size_t)off);
    const uint8_t *s = mem + base + (off < 0 ? (size_t)(-off) : 0);
    memcpy((uint8_t *)s, src, len);
    size_t cap = total - 64 - (size_t)(d - mem);
    errno = EIO;
    long t = now_ms();
    size_t r = do_dec(d, cap, s, len, DSCR);
    long w = now_ms() - t;
    int e1 = errno;
    int canok = (int)(canary_diff(mem + total, 64) == 0);
    char rcmp[40];
    if (r == rfull && (r == 0 || memcmp(d, ref, r) == 0))
        strcpy(rcmp, "EQ");
    else
        snprintf(rcmp, sizeof rcmp, "DIFF_full%zu", rfull);
    char note[64];
    snprintf(note, sizeof note, "off%ld", off);
    result(r, EIO, e1, 0, 0, -1, canok, rcmp, w, note);
    free(mem);
}

static void c_D_UNAL(int sid, int doff, int soff, int coff) {
    size_t len;
    int inp;
    const uint8_t *src = stream_ptr(sid, &len, &inp);
    static uint8_t ref[90000];
    size_t rfull = do_dec(ref, sizeof ref, src, len, DSCR);
    uint8_t *dst = guard_alloc(89000 + 8, NULL);
    uint8_t *sb = malloc(len + 8);
    uint8_t *sc = malloc((1 << 20) + 8);
    memcpy(sb + soff, src, len);
    errno = EIO;
    long t = now_ms();
    size_t r = do_dec(dst + doff, 89000, sb + soff, len, sc + coff);
    long w = now_ms() - t;
    int e1 = errno;
    char rcmp[40];
    if (r == rfull && (r == 0 || memcmp(dst + doff, ref, r) == 0))
        strcpy(rcmp, "EQ");
    else
        snprintf(rcmp, sizeof rcmp, "DIFF_full%zu", rfull);
    char note[64];
    snprintf(note, sizeof note, "d%d_s%d_c%d", doff, soff, coff);
    result(r, EIO, e1, fnv(src, len), fnv(sb + soff, len),
           (long)(fnv(src, len) != fnv(sb + soff, len)), 1, rcmp, w, note);
    free(dst);
    free(sb);
    free(sc);
}

static void c_D_TSCR(int sid, size_t bytes) {
    size_t len;
    int inp;
    const uint8_t *src = stream_ptr(sid, &len, &inp);
    static uint8_t ref[90000];
    size_t rfull = do_dec(ref, sizeof ref, src, len, DSCR);
    uint8_t *sc = guard_alloc(bytes, NULL);
    memset(sc, 0x5A, bytes);
    static uint8_t dst[90000];
    errno = EIO;
    long t = now_ms();
    size_t r = do_dec(dst, sizeof dst, src, len, sc);
    long w = now_ms() - t;
    int e1 = errno;
    size_t smashed = canary_diff(sc + bytes, 64);
    char rcmp[40];
    if (r == rfull && (r == 0 || memcmp(dst, ref, r) == 0))
        strcpy(rcmp, "EQ");
    else
        snprintf(rcmp, sizeof rcmp, "DIFF_full%zu", rfull);
    char note[64];
    snprintf(note, sizeof note, "sc%zu_oob%zu", bytes, smashed);
    printf("DETAIL t=%s c=%s oob_after_scratch=%zu\n",
           is_apple ? "apple" : "port", G_case, smashed);
    result(r, EIO, e1, fnv(src, len), fnv(src, len), 0, 1, rcmp, w, note);
    free(sc);
}

static void gen_garbage(uint8_t *b, size_t n, unsigned seed) {
    uint64_t s = 0x9E3779B97F4A7C15ULL ^ seed;
    for (size_t i = 0; i < n; i++) {
        s = s * 6364136223846793005ULL + 1442695040888963407ULL;
        b[i] = (uint8_t)(s >> 33);
    }
}

static void c_D_GARB(unsigned seed, size_t len) {
    uint8_t *src = malloc(len ? len : 1);
    gen_garbage(src, len, seed);
    static uint8_t dst[90000];
    fill_canary(dst, sizeof dst);
    uint64_t h0 = fnv(src, len);
    errno = EIO;
    long t = now_ms();
    size_t r = do_dec(dst, sizeof dst, src, len, DSCR);
    long w = now_ms() - t;
    int e1 = errno;
    size_t touched = 0;
    for (size_t i = 0; i < sizeof dst; i++)
        if (dst[i] != (uint8_t)(0xC9 ^ (i & 0x3F))) touched++;
    printf("DETAIL t=%s c=%s touched=%zu\n", is_apple ? "apple" : "port",
           G_case, touched);
    char note[64];
    snprintf(note, sizeof note, "seed%u_len%zu_touch%zu", seed, len, touched);
    result(r, EIO, e1, h0, fnv(src, len), (long)(h0 != fnv(src, len)), 1,
           r ? "NONZERO" : "R0", w, note);
    free(src);
}

static void c_D_TRUNC(int sid, size_t prelen) {
    size_t len;
    int inp;
    const uint8_t *src = stream_ptr(sid, &len, &inp);
    if (prelen > len) prelen = len;
    static uint8_t dst[90000];
    fill_canary(dst, sizeof dst);
    errno = EIO;
    long t = now_ms();
    size_t r = do_dec(dst, sizeof dst, src, prelen, DSCR);
    long w = now_ms() - t;
    int e1 = errno;
    size_t touched = 0;
    for (size_t i = 0; i < 64; i++)
        if (dst[i] != (uint8_t)(0xC9 ^ (i & 0x3F))) touched++;
    char note[64];
    snprintf(note, sizeof note, "pre%zu_of%zu_touch%zu", prelen, len,
             touched);
    result(r, EIO, e1, fnv(src, prelen), fnv(src, prelen), 0, 1,
           r ? "NONZERO" : "R0", w, note);
}

static void c_D_FLIP(int sid, size_t byteoff, int bit) {
    size_t len;
    int inp;
    const uint8_t *src = stream_ptr(sid, &len, &inp);
    static uint8_t ref[90000];
    size_t rfull = do_dec(ref, sizeof ref, src, len, DSCR);
    uint8_t *mut = malloc(len);
    memcpy(mut, src, len);
    if (byteoff < len) mut[byteoff] ^= (uint8_t)(1u << bit);
    static uint8_t dst[90000];
    errno = EIO;
    long t = now_ms();
    size_t r = do_dec(dst, sizeof dst, mut, len, DSCR);
    long w = now_ms() - t;
    int e1 = errno;
    char rcmp[40];
    if (r == rfull && (r == 0 || memcmp(dst, ref, r) == 0))
        strcpy(rcmp, "EQ");
    else
        snprintf(rcmp, sizeof rcmp, "DIFF_full%zu", rfull);
    char note[64];
    snprintf(note, sizeof note, "off%zu_bit%d", byteoff, bit);
    result(r, EIO, e1, 0, 0, 0, 1, rcmp, w, note);
    free(mut);
}

static void c_D_FOOT(int sid, size_t from_end, unsigned mask) {
    /* flip bits near stream end: contract says footer hi-bits ignored */
    size_t len;
    int inp;
    const uint8_t *src = stream_ptr(sid, &len, &inp);
    static uint8_t ref[90000];
    size_t rfull = do_dec(ref, sizeof ref, src, len, DSCR);
    uint8_t *mut = malloc(len);
    memcpy(mut, src, len);
    if (from_end < len) mut[len - 1 - from_end] ^= (uint8_t)mask;
    static uint8_t dst[90000];
    errno = EIO;
    long t = now_ms();
    size_t r = do_dec(dst, sizeof dst, mut, len, DSCR);
    long w = now_ms() - t;
    int e1 = errno;
    char rcmp[40];
    if (r == rfull && (r == 0 || memcmp(dst, ref, r) == 0))
        strcpy(rcmp, "EQ");
    else
        snprintf(rcmp, sizeof rcmp, "DIFF_full%zu", rfull);
    char note[64];
    snprintf(note, sizeof note, "fe%zu_m%02x", from_end, mask);
    result(r, EIO, e1, 0, 0, 0, 1, rcmp, w, note);
    free(mut);
}

static void c_D_PAST(int sid) {
    /* past-ret canary: informational only (Q24: no assert model) */
    size_t len;
    int inp;
    const uint8_t *src = stream_ptr(sid, &len, &inp);
    static uint8_t dst[90000];
    fill_canary(dst, sizeof dst);
    errno = EIO;
    long t = now_ms();
    size_t r = do_dec(dst, sizeof dst, src, len, DSCR);
    long w = now_ms() - t;
    int e1 = errno;
    size_t past = 0;
    for (size_t i = r; i < sizeof dst; i++)
        if (dst[i] != (uint8_t)(0xC9 ^ (i & 0x3F))) past++;
    printf("DETAIL t=%s c=%s past_ret_clobbered=%zu\n",
           is_apple ? "apple" : "port", G_case, past);
    char note[64];
    snprintf(note, sizeof note, "past%zu", past);
    result(r, EIO, e1, fnv(src, len), fnv(src, len), 0, 1, "NA", w, note);
}

static void c_D_DET(int sid) {
    size_t len;
    int inp;
    const uint8_t *src = stream_ptr(sid, &len, &inp);
    static uint8_t d1[90000], d2[90000];
    size_t r1 = do_dec(d1, sizeof d1, src, len, DSCR);
    size_t r2 = do_dec(d2, sizeof d2, src, len, DSCR);
    char rcmp[16];
    if (r1 == r2 && (r1 == 0 || memcmp(d1, d2, r1) == 0))
        strcpy(rcmp, "EQ");
    else
        strcpy(rcmp, "NONDET");
    result(r1, 0, 0, fnv(src, len), fnv(src, len), 0, 1, rcmp, 0, "det");
}

/* ---------- walker (port-only API; apple target: SKIP) ---------- */
static void c_W_VALID(int sid) {
    size_t len;
    int inp;
    const uint8_t *src = stream_ptr(sid, &len, &inp);
    errno = EIO;
    long t = now_ms();
    size_t r = lzmesh_decoded_size(src, len);
    long w = now_ms() - t;
    char rcmp[32];
    if (r == ILEN[inp])
        strcpy(rcmp, "EQ");
    else
        snprintf(rcmp, sizeof rcmp, "DIFF_exp%zu", ILEN[inp]);
    result(r, EIO, errno, fnv(src, len), fnv(src, len), 0, 1, rcmp, w,
           "walker-valid");
}

static void c_W_GARB(unsigned seed, size_t len) {
    uint8_t *src = malloc(len ? len : 1);
    gen_garbage(src, len, seed);
    errno = EIO;
    long t = now_ms();
    size_t r = lzmesh_decoded_size(src, len);
    long w = now_ms() - t;
    char note[64];
    snprintf(note, sizeof note, "seed%u_len%zu", seed, len);
    result(r, EIO, errno, 0, 0, 0, 1, r ? "NONZERO" : "R0", w, note);
    free(src);
}

static void c_W_TRUNC(int sid, size_t prelen) {
    size_t len;
    int inp;
    const uint8_t *src = stream_ptr(sid, &len, &inp);
    if (prelen > len) prelen = len;
    errno = EIO;
    long t = now_ms();
    size_t r = lzmesh_decoded_size(src, prelen);
    long w = now_ms() - t;
    char note[64];
    snprintf(note, sizeof note, "pre%zu_of%zu", prelen, len);
    result(r, EIO, errno, 0, 0, 0, 1, r ? "NONZERO" : "R0", w, note);
}

static void c_W_NS_LEN(size_t len) {
    errno = EIO;
    long t = now_ms();
    size_t r = lzmesh_decoded_size(NULL, len);
    long w = now_ms() - t;
    char note[64];
    snprintf(note, sizeof note, "srclen%zu", len);
    result(r, EIO, errno, 0, 0, -1, 1, "NA", w, note);
}

/* ---------- scratch sizes ---------- */
static void c_S_ENC(long lvl) {
    errno = EIO;
    size_t r;
    if (!is_apple)
        r = lzmesh_encode_scratch_size((int)lvl);
    else
        r = AEE((int)(0xE00 + lvl));
    char note[64];
    snprintf(note, sizeof note, "lvl%ld", lvl);
    result(r, EIO, errno, 0, 0, 0, 1, "NA", 0, note);
}

static void c_S_DEC(void) {
    errno = EIO;
    size_t r = is_apple ? ADD(0xE01) : lzmesh_decode_scratch_size();
    result(r, EIO, errno, 0, 0, 0, 1,
           r == 65536 ? "EQ65536" : "DIFF", 0, "dec-scratch");
}

/* ---------- threaded hammer ---------- */
#define HAM_T 8
#define HAM_N 450
static uint8_t HAM_EREF[4][NINP][70000];
static size_t HAM_ELEN[4][NINP];
static int HAM_VARIANT;
static long HAM_MISM[HAM_T];
static long HAM_OPS[HAM_T];

static void *hammer_fn(void *arg) {
    long id = (long)arg;
    uint8_t *dst = malloc(90000);
    uint8_t *back = malloc(90000);
    uint8_t *esc = HAM_VARIANT ? NULL : malloc(16 << 20);
    uint8_t *dsc = HAM_VARIANT ? NULL : malloc(1 << 20);
    long mism = 0;
    for (long i = 0; i < HAM_N; i++) {
        int l = (int)((i + id) % 4);
        int inp = (int)((i / 4 + id) % NINP);
        int lvl = LEVELS[l];
        size_t n = do_enc(dst, 90000, INP + IOFF[inp], ILEN[inp], esc,
                          lvl);
        if (n != HAM_ELEN[l][inp] ||
            (n && memcmp(dst, HAM_EREF[l][inp], n) != 0))
            mism++;
        if (n) {
            size_t m = do_dec(back, 90000, dst, n, dsc);
            if (m != ILEN[inp] || memcmp(back, INP + IOFF[inp], m) != 0)
                mism++;
        }
        HAM_OPS[id]++;
    }
    HAM_MISM[id] = mism;
    free(dst);
    free(back);
    if (esc) free(esc);
    if (dsc) free(dsc);
    return NULL;
}

static void c_S_ID(long id) {
    errno = EIO;
    size_t r = is_apple ? AEE((int)id)
                        : lzmesh_encode_scratch_size((int)id);
    char note[64];
    snprintf(note, sizeof note, "id%ld", id);
    result(r, EIO, errno, 0, 0, 0, 1, "NA", 0, note);
}

static void c_T_HAMMER(int variant) {
    G_fullid = 1; /* LEVELS[] are full-form ids in R2 */
    HAM_VARIANT = variant;
    for (int l = 0; l < 4; l++)
        for (int i = 0; i < NINP; i++)
            HAM_ELEN[l][i] =
                do_enc(HAM_EREF[l][i], sizeof HAM_EREF[l][i],
                       INP + IOFF[i], ILEN[i], SCR, LEVELS[l]);
    memset(HAM_MISM, 0, sizeof HAM_MISM);
    memset(HAM_OPS, 0, sizeof HAM_OPS);
    pthread_t th[HAM_T];
    long t = now_ms();
    for (long i = 0; i < HAM_T; i++)
        pthread_create(&th[i], NULL, hammer_fn, (void *)i);
    for (int i = 0; i < HAM_T; i++) pthread_join(th[i], NULL);
    long w = now_ms() - t;
    long mism = 0, ops = 0;
    for (int i = 0; i < HAM_T; i++) {
        mism += HAM_MISM[i];
        ops += HAM_OPS[i];
    }
    printf("DETAIL t=%s c=%s ops=%ld mism=%ld\n",
           is_apple ? "apple" : "port", G_case, ops, mism);
    char note[64];
    snprintf(note, sizeof note, "var%d_ops%ld_mism%ld", variant, ops,
             mism);
    result((size_t)mism, 0, 0, 0, 0, 0, 1, mism ? "NONDET" : "EQ", w,
           note);
}

/* ---------- R3 stdin-corpus cases ---------- */
static uint8_t *read_stdin_bytes(size_t *out_n, size_t cap) {
    uint8_t *b = malloc(cap ? cap : 1);
    if (!b) {
        fprintf(stderr, "OOM\n");
        exit(2);
    }
    *out_n = fread(b, 1, cap, stdin);
    return b;
}

static void c_W_STDIN(void) {
    size_t n = 0;
    uint8_t *b = read_stdin_bytes(&n, 1 << 20);
    uint64_t h0 = fnv(b, n);
    errno = EIO;
    long t = now_ms();
    size_t r = lzmesh_decoded_size(b, n);
    long w = now_ms() - t;
    char note[64];
    snprintf(note, sizeof note, "slen%zu", n);
    result(r, EIO, errno, h0, h0, 0, 1, r ? "NONZERO" : "R0", w, note);
    free(b);
}

static void c_D_STDIN(void) {
    size_t n = 0;
    uint8_t *src = read_stdin_bytes(&n, 1 << 20);
    uint8_t *dst = guard_alloc(90000, NULL);
    fill_canary(dst, 90000);
    uint64_t h0 = fnv(src, n);
    errno = EIO;
    long t = now_ms();
    size_t r = do_dec(dst, 90000, src, n, DSCR);
    long w = now_ms() - t;
    int e1 = errno;
    int canok = (int)(canary_diff(dst + 90000, 64) == 0);
    char note[64];
    snprintf(note, sizeof note, "slen%zu", n);
    result(r, EIO, e1, h0, fnv(src, n), (long)(h0 != fnv(src, n)), canok,
           r ? "NONZERO" : "R0", w, note);
    free(src);
    free(dst);
}

static void c_X_HEX(int sid) {
    size_t len;
    int inp;
    const uint8_t *src = stream_ptr(sid, &len, &inp);
    printf("DETAIL t=%s c=%s slen=%zu inp=%d\n",
           is_apple ? "apple" : "port", G_case, len, inp);
    printf("HEX ");
    for (size_t i = 0; i < len; i++) printf("%02x", src[i]);
    printf("\n");
    result(len, 0, 0, fnv(src, len), fnv(src, len), 0, 1, "NA", 0,
           "dump");
}

/* ---------- main ---------- */
static long A1(char **v, int i) {
    return v[i] ? strtol(v[i], NULL, 0) : 0;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: af_worker <port|apple> <CASE> [args]\n");
        return 2;
    }
    is_apple = !strcmp(argv[1], "apple");
    G_case = argv[2];
    G_args[0] = 0;
    for (int i = 3; i < argc && i < 8; i++) {
        strncat(G_args, argv[i], sizeof(G_args) - strlen(G_args) - 2);
        strncat(G_args, ",", sizeof(G_args) - strlen(G_args) - 1);
    }
    alarm(60);
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) h = dlopen("libcompression.dylib", RTLD_NOW);
    if (h) {
        AE = (enc_fn)dlsym(h, "compression_encode_buffer");
        AD = (dec_fn)dlsym(h, "compression_decode_buffer");
        AEE = (ssz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
        ADD = (ssz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    }
    if (is_apple && (!AE || !AD)) {
        fprintf(stderr, "apple oracle unavailable\n");
        return 3;
    }
    build_fixtures();
    const char *c = G_case;
    if (!strcmp(c, "E_ND_CAP"))
        c_E_ND_CAP((int)A1(argv, 3), (int)A1(argv, 4),
                   (size_t)strtoul(argv[5], NULL, 0));
    else if (!strcmp(c, "E_NS_LEN"))
        c_E_NS_LEN((int)A1(argv, 3), (size_t)strtoul(argv[4], NULL, 0));
    else if (!strcmp(c, "E_CAP"))
        c_E_CAP((int)A1(argv, 3), (int)A1(argv, 4),
                (size_t)strtoul(argv[5], NULL, 0), (int)A1(argv, 6));
    else if (!strcmp(c, "E_EXTRA"))
        c_E_EXTRA((int)A1(argv, 3), (int)A1(argv, 4));
    else if (!strcmp(c, "E_INPLACE"))
        c_E_INPLACE((int)A1(argv, 3), (int)A1(argv, 4));
    else if (!strcmp(c, "E_OVL"))
        c_E_OVL((int)A1(argv, 3), (int)A1(argv, 4), A1(argv, 5));
    else if (!strcmp(c, "E_UNAL"))
        c_E_UNAL((int)A1(argv, 3), (int)A1(argv, 4), (int)A1(argv, 5),
                 (int)A1(argv, 6), (int)A1(argv, 7));
    else if (!strcmp(c, "E_TSCR"))
        c_E_TSCR((int)A1(argv, 3), (int)A1(argv, 4),
                 (size_t)strtoul(argv[5], NULL, 0));
    else if (!strcmp(c, "E_DET"))
        c_E_DET((int)A1(argv, 3), (int)A1(argv, 4));
    else if (!strcmp(c, "D_ND_CAP"))
        c_D_ND_CAP((int)A1(argv, 3), (size_t)strtoul(argv[4], NULL, 0));
    else if (!strcmp(c, "D_NS_LEN"))
        c_D_NS_LEN((size_t)strtoul(argv[3], NULL, 0));
    else if (!strcmp(c, "D_CAP"))
        c_D_CAP((int)A1(argv, 3), (size_t)strtoul(argv[4], NULL, 0),
                (int)A1(argv, 5));
    else if (!strcmp(c, "D_INPLACE"))
        c_D_INPLACE((int)A1(argv, 3));
    else if (!strcmp(c, "D_OVL"))
        c_D_OVL((int)A1(argv, 3), A1(argv, 4));
    else if (!strcmp(c, "D_UNAL"))
        c_D_UNAL((int)A1(argv, 3), (int)A1(argv, 4), (int)A1(argv, 5),
                 (int)A1(argv, 6));
    else if (!strcmp(c, "D_TSCR"))
        c_D_TSCR((int)A1(argv, 3), (size_t)strtoul(argv[4], NULL, 0));
    else if (!strcmp(c, "D_GARB"))
        c_D_GARB((unsigned)A1(argv, 3),
                 (size_t)strtoul(argv[4], NULL, 0));
    else if (!strcmp(c, "D_TRUNC"))
        c_D_TRUNC((int)A1(argv, 3), (size_t)strtoul(argv[4], NULL, 0));
    else if (!strcmp(c, "D_FLIP"))
        c_D_FLIP((int)A1(argv, 3), (size_t)strtoul(argv[4], NULL, 0),
                 (int)A1(argv, 5));
    else if (!strcmp(c, "D_FOOT"))
        c_D_FOOT((int)A1(argv, 3), (size_t)strtoul(argv[4], NULL, 0),
                 (unsigned)strtoul(argv[5], NULL, 0));
    else if (!strcmp(c, "D_PAST"))
        c_D_PAST((int)A1(argv, 3));
    else if (!strcmp(c, "D_DET"))
        c_D_DET((int)A1(argv, 3));
    else if (!strcmp(c, "W_VALID"))
        c_W_VALID((int)A1(argv, 3));
    else if (!strcmp(c, "W_GARB"))
        c_W_GARB((unsigned)A1(argv, 3),
                 (size_t)strtoul(argv[4], NULL, 0));
    else if (!strcmp(c, "W_TRUNC"))
        c_W_TRUNC((int)A1(argv, 3), (size_t)strtoul(argv[4], NULL, 0));
    else if (!strcmp(c, "W_NS_LEN"))
        c_W_NS_LEN((size_t)strtoul(argv[3], NULL, 0));
    else if (!strcmp(c, "S_ENC"))
        c_S_ENC(A1(argv, 3));
    else if (!strcmp(c, "S_DEC"))
        c_S_DEC();
    else if (!strcmp(c, "T_HAMMER")) {
        alarm(150);
        c_T_HAMMER((int)A1(argv, 3));
    } else if (!strcmp(c, "S_ID"))
        c_S_ID(A1(argv, 3));
    else if (!strcmp(c, "E_ID")) {
        /* direct-id encode, big cap: boundary matrix core */
        G_fullid = 1;
        c_E_CAP((int)A1(argv, 3), (int)A1(argv, 4), 90000, 0);
        G_fullid = 0;
    } else if (!strcmp(c, "E_ND_CAP_F")) {
        G_fullid = 1;
        c_E_ND_CAP((int)A1(argv, 3), (int)A1(argv, 4),
                   (size_t)strtoul(argv[5], NULL, 0));
        G_fullid = 0;
    } else if (!strcmp(c, "E_NS_LEN_F")) {
        G_fullid = 1;
        c_E_NS_LEN((int)A1(argv, 3), (size_t)strtoul(argv[4], NULL, 0));
        G_fullid = 0;
    } else if (!strcmp(c, "E_CAP_F")) {
        G_fullid = 1;
        c_E_CAP((int)A1(argv, 3), (int)A1(argv, 4),
                (size_t)strtoul(argv[5], NULL, 0), (int)A1(argv, 6));
        G_fullid = 0;
    } else if (!strcmp(c, "E_EXTRA_F")) {
        G_fullid = 1;
        c_E_EXTRA((int)A1(argv, 3), (int)A1(argv, 4));
        G_fullid = 0;
    } else if (!strcmp(c, "E_INPLACE_F")) {
        G_fullid = 1;
        c_E_INPLACE((int)A1(argv, 3), (int)A1(argv, 4));
        G_fullid = 0;
    } else if (!strcmp(c, "E_OVL_F")) {
        G_fullid = 1;
        c_E_OVL((int)A1(argv, 3), (int)A1(argv, 4), A1(argv, 5));
        G_fullid = 0;
    } else if (!strcmp(c, "W_STDIN")) {
        c_W_STDIN();
    } else if (!strcmp(c, "D_STDIN")) {
        c_D_STDIN();
    } else if (!strcmp(c, "X_HEX")) {
        c_X_HEX((int)A1(argv, 3));
    } else {
        fprintf(stderr, "unknown case %s\n", c);
        return 2;
    }
    fflush(stdout);
    return 0;
}
