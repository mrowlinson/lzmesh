/* SPDX-License-Identifier: 0BSD */
/*
 * test_concurrency.c — B2: encode/decode are reentrant and thread-safe.
 *
 * N threads x mixed levels (E00/E01/E05/E09) over shared read-only
 * inputs plus per-thread private inputs, scratch-NULL and sized-scratch
 * modes; every threaded encode/decode output is byte-identical to the
 * single-threaded reference computed before the threads spawn.
 *
 * Public lzmesh_* API only (include/lzmesh.h). Exit 0 iff zero FAILs.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>

#include "lzmesh.h"

#define NTHREAD 8
#define NINPUT 6

static const int LEVELS[4] = { 0xE00, 0xE01, 0xE05, 0xE09 };

typedef struct {
    uint8_t *data;
    size_t len;
} buf_t;

/* ref_enc[i][l]: single-threaded reference encode of input i at level l. */
static buf_t g_inputs[NINPUT];
static buf_t g_ref[NINPUT][4];

static int g_fail;
static pthread_mutex_t g_fail_lock = PTHREAD_MUTEX_INITIALIZER;

static void t_fail(const char *name, const char *detail)
{
    pthread_mutex_lock(&g_fail_lock);
    g_fail++;
    printf("FAIL  %s :: %s\n", name, detail);
    pthread_mutex_unlock(&g_fail_lock);
}

static uint64_t g_rng;
static uint32_t rnd(void)
{
    uint64_t x = g_rng;
    x ^= x << 13;
    x ^= x >> 7;
    x ^= x << 17;
    g_rng = x;
    return (uint32_t)(x >> 11);
}

static size_t ref_encode(const uint8_t *src, size_t n, int level,
                         uint8_t *dst, size_t cap, void *scratch)
{
    return lzmesh_encode(dst, cap, src, n, scratch, level);
}

typedef struct {
    int id;
    int ncheck;
} worker_arg_t;

static void *worker(void *arg)
{
    worker_arg_t *wa = (worker_arg_t *)arg;
    int i, l, m;
    char name[128];
    /* Per-thread private input (built from the thread id; never shared). */
    uint8_t priv[4096];
    size_t pi;

    for (pi = 0; pi < sizeof priv; pi++)
        priv[pi] = (uint8_t)((wa->id * 31 + pi * 7) & 0xFF);

    for (m = 0; m < 2; m++) {
        for (i = 0; i < NINPUT; i++) {
            for (l = 0; l < 4; l++) {
                size_t cap = g_inputs[i].len + 2048;
                uint8_t *enc;
                uint8_t *dec;
                size_t enclen, ds, declen;
                void *scratch = NULL;
                size_t scap = 0;

                if (m == 1) {
                    scap = lzmesh_encode_scratch_size(LEVELS[l]);
                    if (scap == 0) {
                        snprintf(name, sizeof name,
                                 "t%d scratch-size i%d L%x", wa->id, i,
                                 LEVELS[l]);
                        t_fail(name, "scratch size 0");
                        continue;
                    }
                    scratch = malloc(scap);
                    if (scratch == NULL) {
                        snprintf(name, sizeof name,
                                 "t%d scratch-oom i%d L%x", wa->id, i,
                                 LEVELS[l]);
                        t_fail(name, "malloc failed");
                        continue;
                    }
                }
                enc = malloc(cap != 0 ? cap : 16);
                if (enc == NULL) {
                    free(scratch);
                    snprintf(name, sizeof name, "t%d enc-oom i%d L%x",
                             wa->id, i, LEVELS[l]);
                    t_fail(name, "malloc failed");
                    continue;
                }
                enclen = ref_encode(g_inputs[i].data, g_inputs[i].len,
                                    LEVELS[l], enc, cap, scratch);
                if (enclen == 0 && g_ref[i][l].len != 0) {
                    snprintf(name, sizeof name,
                             "t%d enc-zero i%d L%x m%d", wa->id, i,
                             LEVELS[l], m);
                    t_fail(name, "threaded encode refused, ref did not");
                    free(enc);
                    free(scratch);
                    continue;
                }
                if (enclen != g_ref[i][l].len ||
                    (enclen != 0 &&
                     memcmp(enc, g_ref[i][l].data, enclen) != 0)) {
                    snprintf(name, sizeof name,
                             "t%d enc-ident i%d L%x m%d", wa->id, i,
                             LEVELS[l], m);
                    t_fail(name, "threaded encode differs from reference");
                    free(enc);
                    free(scratch);
                    continue;
                }
                wa->ncheck++;
                /* Decode the threaded bytes with a NULL scratch and a
                 * sized scratch; both must round-trip the input. */
                ds = lzmesh_decoded_size(enc, enclen);
                if (ds != g_inputs[i].len) {
                    snprintf(name, sizeof name,
                             "t%d decoded-size i%d L%x m%d", wa->id, i,
                             LEVELS[l], m);
                    t_fail(name, "decoded_size mismatch");
                    free(enc);
                    free(scratch);
                    continue;
                }
                dec = malloc(ds != 0 ? ds : 16);
                if (dec == NULL) {
                    free(enc);
                    free(scratch);
                    snprintf(name, sizeof name, "t%d dec-oom i%d L%x",
                             wa->id, i, LEVELS[l]);
                    t_fail(name, "malloc failed");
                    continue;
                }
                declen = lzmesh_decode(dec, ds, enc, enclen, NULL);
                if (declen != ds ||
                    (ds != 0 && memcmp(dec, g_inputs[i].data, ds) != 0)) {
                    snprintf(name, sizeof name,
                             "t%d dec-null i%d L%x m%d", wa->id, i,
                             LEVELS[l], m);
                    t_fail(name, "threaded decode mismatch (NULL scratch)");
                } else {
                    wa->ncheck++;
                }
                {
                    size_t dsc = lzmesh_decode_scratch_size();
                    void *dscratch = malloc(dsc != 0 ? dsc : 16);

                    if (dscratch == NULL) {
                        snprintf(name, sizeof name, "t%d dscratch-oom",
                                 wa->id);
                        t_fail(name, "malloc failed");
                    } else {
                        memset(dec, 0xA5, ds);
                        declen = lzmesh_decode(dec, ds, enc, enclen,
                                               dscratch);
                        if (declen != ds ||
                            (ds != 0 &&
                             memcmp(dec, g_inputs[i].data, ds) != 0)) {
                            snprintf(name, sizeof name,
                                     "t%d dec-sized i%d L%x m%d", wa->id,
                                     i, LEVELS[l], m);
                            t_fail(name, "threaded decode mismatch "
                                         "(sized scratch)");
                        } else {
                            wa->ncheck++;
                        }
                        free(dscratch);
                    }
                }
                free(dec);
                free(enc);
                free(scratch);
            }
        }
    }
    /* Private-input determinism: same bytes twice in-thread. */
    for (l = 0; l < 4; l++) {
        uint8_t e1[8192], e2[8192];
        size_t n1 = lzmesh_encode(e1, sizeof e1, priv, sizeof priv,
                                  NULL, LEVELS[l]);
        size_t n2 = lzmesh_encode(e2, sizeof e2, priv, sizeof priv,
                                  NULL, LEVELS[l]);

        if (n1 != n2 || (n1 != 0 && memcmp(e1, e2, n1) != 0)) {
            snprintf(name, sizeof name, "t%d priv-determ L%x", wa->id,
                     LEVELS[l]);
            t_fail(name, "in-thread repeat differs");
        } else {
            wa->ncheck++;
        }
    }
    return NULL;
}

int main(void)
{
    static const size_t lens[NINPUT] = { 0, 17, 1000, 8192, 20000, 40000 };
    int i, l, t;
    pthread_t th[NTHREAD];
    worker_arg_t args[NTHREAD];
    int ncheck = 0;

    g_rng = 0x12345678u;
    /* Mixed shapes: empty, tiny, text-like, periodic, alphabet, random. */
    for (i = 0; i < NINPUT; i++) {
        size_t n = lens[i];
        size_t k;

        g_inputs[i].len = n;
        g_inputs[i].data = malloc(n != 0 ? n : 16);
        if (g_inputs[i].data == NULL) {
            printf("FAIL  setup :: input malloc failed\n");
            return 1;
        }
        for (k = 0; k < n; k++) {
            switch (i % 6) {
            case 0:
            case 1:
                g_inputs[i].data[k] = (uint8_t)(k & 0xFF);
                break;
            case 2:
                g_inputs[i].data[k] =
                    (uint8_t)("the quick brown fox jumps; text-like sample "
                              "repeats every so often. "[k % 64]);
                break;
            case 3:
                g_inputs[i].data[k] = (uint8_t)(65 + (k % 4));
                break;
            case 4:
                g_inputs[i].data[k] = (uint8_t)(65 + (rnd() % 12));
                break;
            default:
                g_inputs[i].data[k] = (uint8_t)rnd();
                break;
            }
        }
    }
    /* Single-threaded reference pass (sized scratch). */
    for (i = 0; i < NINPUT; i++) {
        for (l = 0; l < 4; l++) {
            size_t cap = g_inputs[i].len + 2048;
            size_t scap = lzmesh_encode_scratch_size(LEVELS[l]);
            void *scratch = malloc(scap != 0 ? scap : 16);
            size_t enclen;

            g_ref[i][l].data = malloc(cap != 0 ? cap : 16);
            if (g_ref[i][l].data == NULL || scratch == NULL) {
                printf("FAIL  setup :: reference malloc failed\n");
                return 1;
            }
            enclen = lzmesh_encode(g_ref[i][l].data, cap,
                                   g_inputs[i].data, g_inputs[i].len,
                                   scratch, LEVELS[l]);
            g_ref[i][l].len = enclen;
            free(scratch);
        }
    }
    printf("PASS  reference %d inputs x 4 levels single-threaded\n",
           NINPUT);
    for (t = 0; t < NTHREAD; t++) {
        args[t].id = t;
        args[t].ncheck = 0;
        if (pthread_create(&th[t], NULL, worker, &args[t]) != 0) {
            printf("FAIL  spawn t%d :: pthread_create failed\n", t);
            return 1;
        }
    }
    for (t = 0; t < NTHREAD; t++) {
        pthread_join(th[t], NULL);
        ncheck += args[t].ncheck;
        printf("PASS  thread %d checks=%d\n", t, args[t].ncheck);
    }
    printf("---\nconcurrency: threads=%d checks=%d fail=%d\n", NTHREAD,
           ncheck, g_fail);
    return g_fail != 0;
}
