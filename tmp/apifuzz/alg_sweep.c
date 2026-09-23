/* alg_sweep.c — find Apple libcompression algorithm id for LZMESH.
 * Black-box: public compression_* buffer API only, fork-per-alg so a
 * trapping id can't kill the sweep. Prints rows where the id responds.
 * Filters from contract: empty enc -> single 0xff byte; dec scratch 65536.
 */
#include <dlfcn.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>
#include <stdint.h>
#include <stddef.h>

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t,
                         void *, int);
typedef size_t (*dec_fn)(uint8_t *, size_t, const uint8_t *, size_t,
                         void *, int);
typedef size_t (*ssz_fn)(int);

static enc_fn E;
static dec_fn D;
static ssz_fn EE, DD;

static void child_probe(int alg) {
    alarm(5);
    static uint8_t dst[4096], enc_s[1 << 20], dec_s[1 << 20];
    static uint8_t hello[32];
    for (int i = 0; i < 32; i++) hello[i] = (uint8_t)(0x41 + i);
    size_t esz = EE(alg), dsz = DD(alg);
    size_t e0 = E(dst, sizeof dst, hello, 0, enc_s, alg);
    uint8_t b0 = e0 ? dst[0] : 0, b1 = e0 > 1 ? dst[1] : 0;
    size_t e32 = E(dst, sizeof dst, hello, 32, enc_s, alg);
    /* decode probe: feed apple's own 32B encoding back */
    size_t dec0 = 0;
    if (e32) {
        static uint8_t back[4096];
        dec0 = D(back, sizeof back, dst, e32, dec_s, alg);
    }
    if (esz || dsz || e0 || e32) {
        char buf[256];
        int n = snprintf(buf, sizeof buf,
                         "alg=0x%03x enc_scratch=%zu dec_scratch=%zu "
                         "enc0=%zu[%02x%02x] enc32=%zu decback=%zu\n",
                         alg, esz, dsz, e0, b0, b1, e32, dec0);
        ssize_t w = write(STDOUT_FILENO, buf, (size_t)n);
        (void)w;
    }
    _exit(0);
}

int main(int argc, char **argv) {
    int lo = 0, hi = 0xFFF;
    if (argc > 1) lo = (int)strtol(argv[1], NULL, 0);
    if (argc > 2) hi = (int)strtol(argv[2], NULL, 0);
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) h = dlopen("libcompression.dylib", RTLD_NOW);
    if (!h) {
        fprintf(stderr, "no libcompression: %s\n", dlerror());
        return 1;
    }
    E = (enc_fn)dlsym(h, "compression_encode_buffer");
    D = (dec_fn)dlsym(h, "compression_decode_buffer");
    EE = (ssz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    DD = (ssz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!E || !D || !EE || !DD) {
        fprintf(stderr, "missing symbols\n");
        return 1;
    }
    for (int alg = lo; alg <= hi; alg++) {
        pid_t p = fork();
        if (p < 0) {
            perror("fork");
            return 1;
        }
        if (p == 0) child_probe(alg);
        int st = 0;
        while (waitpid(p, &st, 0) < 0) {}
        if (WIFSIGNALED(st)) {
            printf("alg=0x%03x SIGNAL=%d\n", alg, WTERMSIG(st));
            fflush(stdout);
        }
    }
    return 0;
}
