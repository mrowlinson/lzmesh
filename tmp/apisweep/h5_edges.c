/* h5 — id bit-width + scratch-param + edge semantics. Risky cells forked. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>

typedef unsigned long csz_t;
typedef csz_t (*enc_fn)(uint8_t *, csz_t, const uint8_t *, csz_t, void *, int);
typedef csz_t (*dec_fn)(uint8_t *, csz_t, const uint8_t *, csz_t, void *, int);
typedef csz_t (*ssz_fn)(int);

static enc_fn E;
static dec_fn D;
static ssz_fn ES, DS;
static int n;
static uint8_t in4k[4096], in64[64], enc[16384], dec[8192], base[16384];

#define FORKED(tag, code)                           \
    do {                                            \
        fflush(stdout);                             \
        pid_t p = fork();                           \
        if (p == 0) {                               \
            code;                                   \
            fflush(stdout);                         \
            _exit(0);                               \
        }                                           \
        int ws = 0;                                 \
        waitpid(p, &ws, 0);                         \
        printf("CELL %d %s %s", ++n, tag,            \
               WIFEXITED(ws) ? "exit0\n" : "SIG\n"); \
        if (WIFSIGNALED(ws)) printf("  sig=%d\n", WTERMSIG(ws)); \
    } while (0)

int main(void) {
    setvbuf(stdout, 0, _IONBF, 0);
    alarm(120);
    memset(in64, 'A', sizeof in64);
    for (int i = 0; i < (int)sizeof in4k; i++)
        in4k[i] = (uint8_t)("The quick brown fox jumps.0123456789"[i % 36]);
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) return 2;
    E = (enc_fn)dlsym(h, "compression_encode_buffer");
    D = (dec_fn)dlsym(h, "compression_decode_buffer");
    ES = (ssz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    DS = (ssz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!E || !D || !ES || !DS) return 3;

    /* phase 1: id width */
    long ids[] = { -1, -256, 0x10000, 0x1E05, 0x10E05, 0x100E05,
                   (long)0xE05 | (long)0x80000000, 0x7FFFFFFF,
                   (long)0x80000000, 0xF05, 0x1E00, 0xE000 };
    for (int i = 0; i < 12; i++) {
        int a = (int)ids[i];
        unsigned long ess = ES(a), dss = DS(a);
        unsigned long e = E(enc, sizeof enc, in64, sizeof in64, 0, a);
        printf("CELL %d idw id=0x%lX ess=%lu dss=%lu eA=%lu hx=%02X\n",
               ++n, ids[i], ess, dss, e, e ? enc[0] : 0);
    }
    /* phase 2: scratch param */
    int lv[] = { 0xE00, 0xE01, 0xE05, 0xE09 };
    for (int l = 0; l < 4; l++) {
        unsigned long ess = ES(lv[l]);
        long bn = (long)E(base, sizeof base, in4k, sizeof in4k, 0, lv[l]);
        uint8_t *sb = malloc(ess ? ess : 1);
        memset(sb, 0x5A, ess ? ess : 1);
        long en = (long)E(enc, sizeof enc, in4k, sizeof in4k, sb, lv[l]);
        int ident = (en == bn && !memcmp(enc, base, (size_t)en));
        printf("CELL %d sc-enc alg=0x%X ess=%lu null=%ld sup=%ld ident=%d\n",
               ++n, lv[l], ess, bn, en, ident);
        free(sb);
    }
    FORKED("sc-enc-small", {
        long bn = (long)E(base, sizeof base, in4k, sizeof in4k, 0, 0xE05);
        static uint8_t tiny[64];
        long en =
            (long)E(enc, sizeof enc, in4k, sizeof in4k, tiny, 0xE05);
        printf("  null=%ld tiny64=%ld\n", bn, en);
    });
    for (int l = 0; l < 4; l++) {
        unsigned long dss = DS(lv[l]);
        long bn = (long)E(base, sizeof base, in4k, sizeof in4k, 0, lv[l]);
        uint8_t *sb = malloc(dss ? dss : 1);
        long d0 = (long)D(dec, sizeof dec, base, (csz_t)bn, 0, lv[l]);
        long d1 = (long)D(dec, sizeof dec, base, (csz_t)bn, sb, lv[l]);
        printf("CELL %d sc-dec alg=0x%X dss=%lu null=%ld sup=%ld same=%d\n",
               ++n, lv[l], dss, d0, d1, d0 == d1);
        free(sb);
    }
    FORKED("sc-dec-small", {
        long bn = (long)E(base, sizeof base, in4k, sizeof in4k, 0, 0xE05);
        static uint8_t tiny[100];
        long d =
            (long)D(dec, sizeof dec, base, (csz_t)bn, tiny, 0xE05);
        printf("  tiny100=%ld expect4k=%d\n", d, d == 4096);
    });
    FORKED("sc-dec-tiny-dst", {
        long bn = (long)E(base, sizeof base, in4k, sizeof in4k, 0, 0xE05);
        static uint8_t small[100];
        long d =
            (long)D(small, sizeof small, base, (csz_t)bn, 0, 0xE05);
        printf("  dst100=%ld prefix_ok=%d\n", d,
               !memcmp(small, in4k, (size_t)d));
    });
    /* phase 3: edges */
    FORKED("edge-enc0", {
        long e = (long)E(enc, sizeof enc, in64, 0, 0, 0xE05);
        printf("  enc0=%ld hx=%02X\n", e, e ? enc[0] : 0);
    });
    FORKED("edge-dec0", {
        long d = (long)D(dec, sizeof dec, enc, 0, 0, 0xE05);
        printf("  dec0=%ld\n", d);
    });
    FORKED("edge-enc-nulldst", {
        long e = (long)E(0, sizeof enc, in64, sizeof in64, 0, 0xE05);
        printf("  rc=%ld\n", e);
    });
    FORKED("edge-enc-nullsrc", {
        long e = (long)E(enc, sizeof enc, 0, sizeof in64, 0, 0xE05);
        printf("  rc=%ld\n", e);
    });
    FORKED("edge-dec-nulldst", {
        long bn = (long)E(base, sizeof base, in64, sizeof in64, 0, 0xE05);
        long d = (long)D(0, sizeof dec, base, (csz_t)bn, 0, 0xE05);
        printf("  rc=%ld\n", d);
    });
    FORKED("edge-dec-nullsrc", {
        long d = (long)D(dec, sizeof dec, 0, 64, 0, 0xE05);
        printf("  rc=%ld\n", d);
    });
    FORKED("edge-enc-1B", {
        long e = (long)E(enc, sizeof enc, in64, 1, 0, 0xE05);
        printf("  enc1=%ld hx=%02X%02X%02X%02X%02X%02X%02X\n", e,
               e > 0 ? enc[0] : 0, e > 1 ? enc[1] : 0,
               e > 2 ? enc[2] : 0, e > 3 ? enc[3] : 0,
               e > 4 ? enc[4] : 0, e > 5 ? enc[5] : 0,
               e > 6 ? enc[6] : 0);
    });
    FORKED("edge-dec-trunc", {
        long bn = (long)E(base, sizeof base, in4k, sizeof in4k, 0, 0xE05);
        long d = (long)D(dec, sizeof dec, base, (csz_t)bn - 1, 0, 0xE05);
        printf("  bn=%ld truncret=%ld\n", bn, d);
    });
    printf("n=%d\n", n);
    return 0;
}
