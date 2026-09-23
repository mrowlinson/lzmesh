/* h4c — state-size positive-control hunt + init arg-order matrix. All forked. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>

typedef unsigned long csz_t;
typedef struct {
    uint8_t *dst_ptr;
    csz_t dst_size;
    const uint8_t *src_ptr;
    csz_t src_size;
    void *state;
    uint8_t pad[216];
} cstream_t;

static uint8_t inB[256], sout[8192];
static void *GES, *GDS, *SI;
static int n;

static void child_g(const char *tag, void *fn, long a) {
    fflush(stdout);
    pid_t p = fork();
    if (p == 0) {
        long r = ((csz_t(*)(long))fn)(a);
        printf("  %s(%ld/0x%lX)=%ld\n", tag, a, a, r);
        fflush(stdout);
        _exit(0);
    }
    int ws = 0;
    waitpid(p, &ws, 0);
    printf("CELL %d %s %s\n", ++n, tag,
           WIFEXITED(ws) ? "exit0" : "SIG");
    if (WIFSIGNALED(ws)) printf("  sig=%d\n", WTERMSIG(ws));
}

static void child_init(const char *tag, long a1, long a2) {
    fflush(stdout);
    pid_t p = fork();
    if (p == 0) {
        static cstream_t s;
        memset(&s, 0, sizeof s);
        s.dst_ptr = sout;
        s.dst_size = sizeof sout;
        s.src_ptr = inB;
        s.src_size = sizeof inB;
        int r = ((int (*)(void *, long, long))SI)(&s, a1, a2);
        printf("  %s = %d state=%p\n", tag, r, s.state);
        fflush(stdout);
        _exit(0);
    }
    int ws = 0;
    waitpid(p, &ws, 0);
    printf("CELL %d %s %s\n", ++n, tag,
           WIFEXITED(ws) ? "exit0" : "SIG");
    if (WIFSIGNALED(ws)) printf("  sig=%d\n", WTERMSIG(ws));
}

int main(void) {
    setvbuf(stdout, 0, _IONBF, 0);
    alarm(100);
    for (int i = 0; i < (int)sizeof inB; i++) inB[i] = (uint8_t)(i * 31 + 7);
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) return 2;
    GES = dlsym(h, "compression_stream_get_encode_state_size");
    GDS = dlsym(h, "compression_stream_get_decode_state_size");
    SI = dlsym(h, "compression_stream_init");
    if (!GES || !GDS || !SI) return 3;
    long ids[] = { 0x501, 0x801, 0x201, 0x100, 0x306, 0x600, 0x702,
                   0x900, 0xA01, 0xB00, 0xC00, 0xD05, 0xE00, 0xE01,
                   0xE05, 0xE09, 0xE02, 0x0 };
    for (int i = 0; i < 18; i++) {
        char t[64];
        snprintf(t, sizeof t, "ges-0x%lX", ids[i]);
        child_g(t, GES, ids[i]);
        snprintf(t, sizeof t, "gds-0x%lX", ids[i]);
        child_g(t, GDS, ids[i]);
    }
    child_init("init-s-op0-alg0501", 0, 0x501);
    child_init("init-s-alg0501-op0", 0x501, 0);
    child_init("init-s-op1-alg0501", 1, 0x501);
    child_init("init-s-alg0501-op1", 0x501, 1);
    child_init("init-s-op0-alg0801", 0, 0x801);
    child_init("init-s-alg0801-op0", 0x801, 0);
    child_init("init-s-op2-alg0501", 2, 0x501);
    child_init("init-s-op0-algE05", 0, 0xE05);
    child_init("init-s-algE05-op0", 0xE05, 0);
    printf("n=%d\n", n);
    return 0;
}
