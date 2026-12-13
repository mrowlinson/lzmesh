/* stress.c — env once-init publication stress (scaling lane R2-3).
 *
 * Modes:
 *   stress single <bytes> <levelhex> <kind>   one in-process encode
 *   stress race   <bytes> <levelhex> <kind>   8 threads released from a
 *       barrier simultaneously; thread 0..7 each do their FIRST encode
 *       (cold caches) on the shared input; print plen+sha256 per thread.
 * Kinds: text (word-soup PRNG), rand (xorshift bytes), per251 (251B tile),
 *        alpha (bytes %4).
 * The env knob under test is set by the CALLER in the process env.
 * Main thread performs no codec call before the barrier in race mode.
 * Build: cc -O2 -std=c11 -pthread -I<port/include> -o stress stress.c liblzmesh.a
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
#include <CommonCrypto/CommonDigest.h>
#include "lzmesh.h"

#define NTHREAD 8

static uint32_t xs32(uint32_t *s)
{
    uint32_t x = *s;
    x ^= x << 13; x ^= x >> 17; x ^= x << 5;
    *s = x;
    return x;
}

static uint8_t *gen_input(size_t n, const char *kind)
{
    uint8_t *p = malloc(n ? n : 1);
    uint32_t s = 0x1234567u;
    size_t i;
    if (!p) return NULL;
    if (strcmp(kind, "text") == 0) {
        static const char *W[] = { "the ", "lzmesh ", "cold ", "start ",
                                   "thread ", "window ", "stream ",
                                   "encode ", "buffer ", "level " };
        i = 0;
        while (i < n) {
            const char *w = W[xs32(&s) % 10];
            size_t l = strlen(w), k;
            for (k = 0; k < l && i < n; k++) p[i++] = (uint8_t)w[k];
        }
    } else if (strcmp(kind, "per251") == 0) {
        uint8_t blk[251];
        size_t k;
        for (k = 0; k < sizeof blk; k++) blk[k] = (uint8_t)(xs32(&s) >> 24);
        for (i = 0; i < n; i++) p[i] = blk[i % sizeof blk];
    } else if (strcmp(kind, "alpha") == 0) {
        for (i = 0; i < n; i++) p[i] = (uint8_t)('a' + xs32(&s) % 4);
    } else { /* rand */
        for (i = 0; i < n; i++) p[i] = (uint8_t)(xs32(&s) >> 24);
    }
    return p;
}

static void sha_hex(const uint8_t *b, size_t n, char out[65])
{
    unsigned char dig[CC_SHA256_DIGEST_LENGTH];
    int k;
    CC_SHA256(b, (CC_LONG)n, dig);
    for (k = 0; k < 32; k++) sprintf(out + 2 * k, "%02x", dig[k]);
}

static const uint8_t *g_src;
static size_t g_n;
static int g_level;
static char g_hash[NTHREAD][65];
static size_t g_plen[NTHREAD];

static pthread_mutex_t g_mu = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t g_cv = PTHREAD_COND_INITIALIZER;
static int g_inside;

static void *race_thread(void *arg)
{
    long tid = (long)arg;
    size_t cap = g_n + g_n / 8 + 4096;
    uint8_t *dst = malloc(cap ? cap : 1);
    size_t w;
    pthread_mutex_lock(&g_mu);
    if (++g_inside == NTHREAD) pthread_cond_broadcast(&g_cv);
    else while (g_inside < NTHREAD) pthread_cond_wait(&g_cv, &g_mu);
    pthread_mutex_unlock(&g_mu);
    w = dst ? lzmesh_encode_ex(dst, cap, g_src, g_n, g_level, NULL, 0, 0) : 0;
    g_plen[tid] = w;
    if (w != 0) sha_hex(dst, w, g_hash[tid]);
    else g_hash[tid][0] = '\0';
    free(dst);
    return NULL;
}

int main(int argc, char **argv)
{
    if (argc != 5) {
        fprintf(stderr, "usage: %s single|race <bytes> <levelhex> <kind>\n", argv[0]);
        return 2;
    }
    g_n = strtoul(argv[2], NULL, 10);
    g_level = (int)strtol(argv[3], NULL, 16);
    g_src = gen_input(g_n, argv[4]);
    if (!g_src) { fprintf(stderr, "stress: oom\n"); return 2; }
    if (strcmp(argv[1], "single") == 0) {
        size_t cap = g_n + g_n / 8 + 4096;
        uint8_t *dst = malloc(cap ? cap : 1);
        char hex[65];
        size_t w;
        if (!dst) return 2;
        w = lzmesh_encode_ex(dst, cap, g_src, g_n, g_level, NULL, 0, 0);
        if (w == 0 && g_n != 0) { printf("FAIL0\n"); return 1; }
        sha_hex(dst, w, hex);
        printf("single\t%lu\t%s\n", (unsigned long)w, hex);
        free(dst);
        return 0;
    }
    if (strcmp(argv[1], "race") != 0) {
        fprintf(stderr, "stress: bad mode\n");
        return 2;
    }
    {
        pthread_t th[NTHREAD];
        long t;
        int fails = 0;
        for (t = 0; t < NTHREAD; t++)
            if (pthread_create(&th[t], NULL, race_thread, (void *)t) != 0) {
                fprintf(stderr, "stress: pthread_create failed\n");
                return 2;
            }
        for (t = 0; t < NTHREAD; t++) pthread_join(th[t], NULL);
        for (t = 0; t < NTHREAD; t++) {
            printf("t%ld\t%lu\t%s\n", t, (unsigned long)g_plen[t], g_hash[t]);
            if (g_plen[t] == 0 && g_n != 0) fails++;
        }
        return fails ? 1 : 0;
    }
}
