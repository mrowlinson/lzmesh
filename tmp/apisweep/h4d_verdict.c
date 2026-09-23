/* h4d — stream verdict pumps. Validated: (stream,op,alg), op0=enc?, state@32. */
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
typedef int (*s_init_fn)(void *, int, int);
typedef int (*s_proc_fn)(void *, int);
typedef int (*s_des_fn)(void *);
typedef int (*s_1_fn)(void *);
typedef csz_t (*ssz_fn)(int);

typedef struct {
    uint8_t *dst_ptr;
    csz_t dst_size;
    const uint8_t *src_ptr;
    csz_t src_size;
    void *state;
    uint8_t pad[216];
} cstream_t;

static enc_fn E;
static dec_fn D;
static s_init_fn SI;
static s_proc_fn SP;
static s_des_fn SD;
static s_1_fn SISV;
static void *SIB, *SRE, *GSS;
static int n;

static uint8_t inA[64], inB[256], inC[4096], one[16384], sout[16384],
    back[16384];

static long pump(int alg, int op, int ff, const uint8_t *in, csz_t nin,
                 int *st0, int *stN, int *np, void **statep, int *sdrc) {
    static cstream_t s;
    memset(&s, 0, sizeof s);
    s.dst_ptr = sout;
    s.dst_size = sizeof sout;
    s.src_ptr = in;
    s.src_size = nin;
    int st = SI(&s, op, alg);
    *st0 = st;
    *np = 0;
    *statep = s.state;
    if (st != 0) {
        *stN = st;
        *sdrc = -99;
        return -1000000L - st;
    }
    int last = 0, stall = 0;
    for (int i = 0; i < 500; i++) {
        csz_t before = s.src_size + s.dst_size;
        st = SP(&s, s.src_size ? 0 : ff);
        last = st;
        (*np)++;
        if (st != 0) break;
        if (s.src_size + s.dst_size == before && ++stall > 2) break;
    }
    *stN = last;
    long prod = (long)(sizeof sout - s.dst_size);
    *statep = s.state;
    *sdrc = SD(&s);
    return prod;
}

static void cell(const char *tag, int alg, int op, int ff, const uint8_t *in,
                 csz_t nin, long refN, const uint8_t *refB) {
    int st0, stN, np, sdrc;
    void *stp = 0;
    long pr = pump(alg, op, ff, in, nin, &st0, &stN, &np, &stp, &sdrc);
    int ident =
        (pr >= 0 && pr == refN && !memcmp(sout, refB, (size_t)pr));
    printf("CELL %d %s alg=0x%X op=%d ff=%d nin=%lu st0=%d stN=%d np=%d prod=%ld ref=%ld ident=%d dstroy=%d\n",
           ++n, tag, alg, op, ff, nin, st0, stN, np, pr, refN, ident,
           sdrc);
}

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
    memset(inA, 'A', sizeof inA);
    for (int i = 0; i < (int)sizeof inB; i++) inB[i] = (uint8_t)(i * 31 + 7);
    for (int i = 0; i < (int)sizeof inC; i++)
        inC[i] = (uint8_t)("lorem ipsum dolor sit amet "[i % 27]);
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) return 2;
    E = (enc_fn)dlsym(h, "compression_encode_buffer");
    D = (dec_fn)dlsym(h, "compression_decode_buffer");
    SI = (s_init_fn)dlsym(h, "compression_stream_init");
    SP = (s_proc_fn)dlsym(h, "compression_stream_process");
    SD = (s_des_fn)dlsym(h, "compression_stream_destroy");
    SISV = (s_1_fn)dlsym(h, "compression_stream_is_state_valid");
    SIB = dlsym(h, "compression_stream_init_with_state_buffer");
    SRE = dlsym(h, "compression_stream_reinit");
    GSS = dlsym(h, "compression_stream_get_state_size");
    if (!E || !D || !SI || !SP || !SD) return 3;

    /* A: 0801 validation */
    long oA = (long)E(one, sizeof one, inA, sizeof inA, 0, 0x801);
    static uint8_t refA[16384];
    memcpy(refA, one, (size_t)oA);
    long oB = (long)E(one, sizeof one, inB, sizeof inB, 0, 0x801);
    static uint8_t refB[16384];
    memcpy(refB, one, (size_t)oB);
    long oC = (long)E(one, sizeof one, inC, sizeof inC, 0, 0x801);
    static uint8_t refC[16384];
    memcpy(refC, one, (size_t)oC);
    printf("parent one0801 A=%ld B=%ld C=%ld\n", oA, oB, oC);
    cell("V-enc", 0x801, 0, 1, inA, sizeof inA, oA, refA);
    cell("V-enc", 0x801, 0, 1, inB, sizeof inB, oB, refB);
    cell("V-enc", 0x801, 0, 1, inC, sizeof inC, oC, refC);
    cell("V-enc-ff0", 0x801, 0, 0, inB, sizeof inB, oB, refB);
    cell("V-dec", 0x801, 1, 1, refB, (csz_t)oB, (long)sizeof inB, inB);
    cell("V-decA", 0x801, 1, 1, refA, (csz_t)oA, (long)sizeof inA, inA);
    /* stream->stream round trip */
    {
        int st0, stN, np, sdrc;
        void *stp = 0;
        long pr = pump(0x801, 0, 1, inC, sizeof inC, &st0, &stN, &np,
                       &stp, &sdrc);
        static uint8_t sbytes[16384];
        memcpy(sbytes, sout, (size_t)pr);
        cell("V-s2s", 0x801, 1, 1, sbytes, (csz_t)pr, (long)sizeof inC,
             inC);
    }
    /* B: E-family, enc+dec, 2 inputs */
    int lv[] = { 0xE00, 0xE01, 0xE05, 0xE09 };
    for (int l = 0; l < 4; l++) {
        long on = (long)E(one, sizeof one, inB, sizeof inB, 0, lv[l]);
        static uint8_t eo[16384];
        memcpy(eo, one, (size_t)on);
        long dn = (long)D(back, sizeof back, one, (csz_t)on, 0, lv[l]);
        cell("E-encB", lv[l], 0, 1, inB, sizeof inB, on, eo);
        cell("E-encA", lv[l], 0, 1, inA, sizeof inA, on, eo);
        cell("E-decB", lv[l], 1, 1, eo, (csz_t)on, dn, back);
        cell("E-decA", lv[l], 0, 1, eo, (csz_t)on, dn, back);
    }
    /* F: isvalid live vs dead */
    {
        static cstream_t s;
        memset(&s, 0, sizeof s);
        s.dst_ptr = sout;
        s.dst_size = sizeof sout;
        s.src_ptr = inB;
        s.src_size = sizeof inB;
        int st = SI(&s, 0, 0x801);
        printf("CELL %d isvalid-live init=%d valid=%d\n", ++n, st,
               SISV(&s));
        SD(&s);
        memset(&s, 0, sizeof s);
        printf("CELL %d isvalid-zero valid=%d\n", ++n, SISV(&s));
    }
    /* C: init_with_state_buffer (forked, 5-arg hypothesis) */
    FORKED("sib-0801", {
        static cstream_t s;
        static uint8_t sb[1 << 22];
        memset(&s, 0, sizeof s);
        s.dst_ptr = sout;
        s.dst_size = sizeof sout;
        s.src_ptr = inB;
        s.src_size = sizeof inB;
        int r = ((int (*)(void *, int, int, void *,
                          csz_t))SIB)(&s, 0, 0x801, sb, sizeof sb);
        printf("  sib(0801)=%d state=%p\n", r, s.state);
    });
    FORKED("sib-E05", {
        static cstream_t s;
        static uint8_t sb[1 << 22];
        memset(&s, 0, sizeof s);
        s.dst_ptr = sout;
        s.dst_size = sizeof sout;
        s.src_ptr = inB;
        s.src_size = sizeof inB;
        int r = ((int (*)(void *, int, int, void *,
                          csz_t))SIB)(&s, 0, 0xE05, sb, sizeof sb);
        printf("  sib(E05)=%d state=%p\n", r, s.state);
    });
    /* D: reinit (forked, 1-arg then 3-arg) */
    FORKED("reinit-1arg", {
        static cstream_t s;
        memset(&s, 0, sizeof s);
        s.dst_ptr = sout;
        s.dst_size = sizeof sout;
        s.src_ptr = inB;
        s.src_size = sizeof inB;
        int i0 = ((s_init_fn)SI)(&s, 0, 0x801);
        int r = ((int (*)(void *))SRE)(&s);
        printf("  init=%d reinit(s)=%d\n", i0, r);
    });
    FORKED("reinit-3arg", {
        static cstream_t s;
        memset(&s, 0, sizeof s);
        s.dst_ptr = sout;
        s.dst_size = sizeof sout;
        s.src_ptr = inB;
        s.src_size = sizeof inB;
        int i0 = ((s_init_fn)SI)(&s, 0, 0x801);
        int r = ((int (*)(void *, int, int))SRE)(&s, 0, 0x801);
        printf("  init=%d reinit(s,0,801)=%d\n", i0, r);
    });
    /* G: get_state_size on live/zero stream (forked) */
    FORKED("gss-live", {
        static cstream_t s;
        memset(&s, 0, sizeof s);
        s.dst_ptr = sout;
        s.dst_size = sizeof sout;
        s.src_ptr = inB;
        s.src_size = sizeof inB;
        int i0 = ((s_init_fn)SI)(&s, 0, 0x801);
        long r = ((long (*)(void *))GSS)(&s);
        printf("  init=%d gss(live)=%ld\n", i0, r);
    });
    FORKED("gss-zero", {
        static cstream_t s;
        memset(&s, 0, sizeof s);
        long r = ((long (*)(void *))GSS)(&s);
        printf("  gss(zero)=%ld\n", r);
    });
    printf("n=%d\n", n);
    return 0;
}
