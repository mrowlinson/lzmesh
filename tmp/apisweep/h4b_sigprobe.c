/* h4b — fork-guarded signature probes. Each variant in child. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>

typedef unsigned long csz_t;
typedef csz_t (*enc_fn)(uint8_t *, csz_t, const uint8_t *, csz_t, void *, int);
typedef csz_t (*fn1_fn)(long);
typedef csz_t (*fn2_fn)(long, long);

typedef struct {
    uint8_t *dst_ptr;
    csz_t dst_size;
    const uint8_t *src_ptr;
    csz_t src_size;
    void *state;
    uint8_t pad[216];
} cstream_t;

static uint8_t inB[256], one[8192], sout[8192];
static int n;

#define CHILD_BEGIN(tag)                            \
    do {                                            \
        fflush(stdout);                             \
        pid_t p = fork();                           \
        if (p == 0) {
#define CHILD_END(tag)                              \
            fflush(stdout);                         \
            _exit(0);                               \
        }                                           \
        int ws = 0;                                 \
        waitpid(p, &ws, 0);                         \
        if (WIFEXITED(ws))                          \
            printf("CELL %d %s child_exit=%d\n", ++n, tag, \
                   WEXITSTATUS(ws));                \
        else if (WIFSIGNALED(ws))                   \
            printf("CELL %d %s child_sig=%d\n", ++n, tag, \
                   WTERMSIG(ws));                   \
    } while (0)

int main(void) {
    setvbuf(stdout, 0, _IONBF, 0);
    alarm(100);
    for (int i = 0; i < (int)sizeof inB; i++) inB[i] = (uint8_t)(i * 31 + 7);
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) return 2;
    enc_fn E = (enc_fn)dlsym(h, "compression_encode_buffer");
    void *GSS = dlsym(h, "compression_stream_get_state_size");
    void *GES = dlsym(h, "compression_stream_get_encode_state_size");
    void *GDS = dlsym(h, "compression_stream_get_decode_state_size");
    void *SI = dlsym(h, "compression_stream_init");
    void *SISV = dlsym(h, "compression_stream_is_state_valid");
    void *SID = dlsym(h, "compression_stream_identify_algorithm");
    if (!E || !GSS || !GES || !GDS || !SI || !SISV || !SID) return 3;
    long oz = (long)E(one, sizeof one, inB, sizeof inB, 0, 0x501);
    printf("parent one0501=%ld\n", oz);

    CHILD_BEGIN("gss-1arg") {
        long r = ((fn1_fn)GSS)(0xE05);
        printf("  gss(0xE05)=%ld\n", r);
    }
    CHILD_END("gss-1arg");
    CHILD_BEGIN("ges-1arg") {
        long r = ((fn1_fn)GES)(0xE05);
        printf("  ges(0xE05)=%ld\n", r);
    }
    CHILD_END("ges-1arg");
    CHILD_BEGIN("gds-1arg") {
        long r = ((fn1_fn)GDS)(0xE05);
        printf("  gds(0xE05)=%ld\n", r);
    }
    CHILD_END("gds-1arg");
    CHILD_BEGIN("gss-2arg") {
        long r = ((fn2_fn)GSS)(0, 0xE05);
        printf("  gss(0,0xE05)=%ld\n", r);
    }
    CHILD_END("gss-2arg");
    CHILD_BEGIN("ges-2arg") {
        long r = ((fn2_fn)GES)(0, 0xE05);
        printf("  ges(0,0xE05)=%ld\n", r);
    }
    CHILD_END("ges-2arg");
    CHILD_BEGIN("gds-2arg") {
        long r = ((fn2_fn)GDS)(1, 0xE05);
        printf("  gds(1,0xE05)=%ld\n", r);
    }
    CHILD_END("gds-2arg");
    CHILD_BEGIN("init-0501-op0") {
        static cstream_t s;
        memset(&s, 0, sizeof s);
        s.dst_ptr = sout;
        s.dst_size = sizeof sout;
        s.src_ptr = inB;
        s.src_size = sizeof inB;
        int r = ((int (*)(void *, int, int))SI)(&s, 0, 0x501);
        printf("  init(0501,op0)=%d state=%p\n", r, s.state);
    }
    CHILD_END("init-0501-op0");
    CHILD_BEGIN("init-0501-op1") {
        static cstream_t s;
        memset(&s, 0, sizeof s);
        s.dst_ptr = sout;
        s.dst_size = sizeof sout;
        s.src_ptr = inB;
        s.src_size = sizeof inB;
        int r = ((int (*)(void *, int, int))SI)(&s, 1, 0x501);
        printf("  init(0501,op1)=%d state=%p\n", r, s.state);
    }
    CHILD_END("init-0501-op1");
    CHILD_BEGIN("init-E05-op0") {
        static cstream_t s;
        memset(&s, 0, sizeof s);
        s.dst_ptr = sout;
        s.dst_size = sizeof sout;
        s.src_ptr = inB;
        s.src_size = sizeof inB;
        int r = ((int (*)(void *, int, int))SI)(&s, 0, 0xE05);
        printf("  init(E05,op0)=%d state=%p\n", r, s.state);
    }
    CHILD_END("init-E05-op0");
    CHILD_BEGIN("isvalid-zero") {
        static cstream_t s;
        memset(&s, 0, sizeof s);
        int r = ((int (*)(void *))SISV)(&s);
        printf("  isvalid(zero)=%d\n", r);
    }
    CHILD_END("isvalid-zero");
    CHILD_BEGIN("ident-0501") {
        int r = ((int (*)(const uint8_t *, csz_t))SID)(one, (csz_t)oz);
        printf("  ident(0501bytes)=%d/0x%X\n", r, r);
    }
    CHILD_END("ident-0501");
    printf("n=%d\n", n);
    return 0;
}
