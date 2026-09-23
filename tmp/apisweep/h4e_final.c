/* h4e — corrected pumps (fields AFTER init) + identify/init completion. */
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
typedef int (*s_ident_fn)(const uint8_t *, csz_t);

typedef struct {
    uint64_t w0, w1, w2, w3;
    void *state;
    uint8_t pad[216];
} cstream_t;

static enc_fn E;
static s_init_fn SI;
static s_proc_fn SP;
static s_des_fn SD;
static s_1_fn SISV;
static ssz_fn GES, GDS;
static s_ident_fn SID;
static void *SRE;
static int n;

static uint8_t inA[64], inB[256], inC[4096], one[16384], sout[16384];

static void setfields(cstream_t *s, int order, uint8_t *dst, csz_t nd,
                      const uint8_t *src, csz_t ns) {
    if (order == 0) { /* dst@0, src@10 */
        s->w0 = (uint64_t)dst;
        s->w1 = nd;
        s->w2 = (uint64_t)src;
        s->w3 = ns;
    } else { /* src@0, dst@10 */
        s->w0 = (uint64_t)src;
        s->w1 = ns;
        s->w2 = (uint64_t)dst;
        s->w3 = nd;
    }
}

static long pump2(int alg, int op, int ff, int order, const uint8_t *in,
                  csz_t nin, int *st0, int *stN, int *np, int *sdrc) {
    static cstream_t s;
    memset(&s, 0xAA, sizeof s);
    int st = SI(&s, op, alg);
    *st0 = st;
    *np = 0;
    if (st != 0) {
        *stN = st;
        *sdrc = -99;
        return -1000000L - st;
    }
    setfields(&s, order, sout, sizeof sout, in, nin);
    int last = 0, stall = 0;
    for (int i = 0; i < 500; i++) {
        uint64_t before = s.w1 + s.w3;
        /* src-remaining = order? w1 : w3 */
        csz_t srcleft = order ? (csz_t)s.w1 : (csz_t)s.w3;
        st = SP(&s, srcleft ? 0 : ff);
        last = st;
        (*np)++;
        if (st != 0) break;
        if (s.w1 + s.w3 == before && ++stall > 2) break;
    }
    *stN = last;
    csz_t dstleft = order ? (csz_t)s.w3 : (csz_t)s.w1;
    long prod = (long)(sizeof sout - dstleft);
    *sdrc = SD(&s);
    return prod;
}

static void cell(const char *tag, int alg, int op, int ff, int order,
                 const uint8_t *in, csz_t nin, long refN,
                 const uint8_t *refB) {
    int st0, stN, np, sdrc;
    long pr = pump2(alg, op, ff, order, in, nin, &st0, &stN, &np, &sdrc);
    int ident =
        (pr >= 0 && pr == refN && !memcmp(sout, refB, (size_t)pr));
    printf("CELL %d %s alg=0x%X op=%d ff=%d ord=%d nin=%lu st0=%d stN=%d np=%d prod=%ld ref=%ld ident=%d dstroy=%d\n",
           ++n, tag, alg, op, ff, order, nin, st0, stN, np, pr, refN,
           ident, sdrc);
}

static void fork_reinit_E05(void) {
    fflush(stdout);
    pid_t p = fork();
    if (p == 0) {
        static cstream_t s;
        memset(&s, 0, sizeof s);
        int r = ((int (*)(void *, int, int))SRE)(&s, 0, 0xE05);
        printf("  reinit(s,0,E05)=%d\n", r);
        fflush(stdout);
        _exit(0);
    }
    int ws = 0;
    waitpid(p, &ws, 0);
    printf("CELL %d reinit-E05 %s\n", ++n,
           WIFEXITED(ws) ? "exit0" : "SIG");
}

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
    SI = (s_init_fn)dlsym(h, "compression_stream_init");
    SP = (s_proc_fn)dlsym(h, "compression_stream_process");
    SD = (s_des_fn)dlsym(h, "compression_stream_destroy");
    SISV = (s_1_fn)dlsym(h, "compression_stream_is_state_valid");
    GES = (ssz_fn)dlsym(h, "compression_stream_get_encode_state_size");
    GDS = (ssz_fn)dlsym(h, "compression_stream_get_decode_state_size");
    SID = (s_ident_fn)dlsym(h, "compression_stream_identify_algorithm");
    SRE = dlsym(h, "compression_stream_reinit");
    if (!E || !SI || !SP || !SD) return 3;

    /* pumps both orders on 0801 */
    long oB = (long)E(one, sizeof one, inB, sizeof inB, 0, 0x801);
    static uint8_t refB[16384];
    memcpy(refB, one, (size_t)oB);
    printf("parent one0801B=%ld\n", oB);
    for (int ord = 0; ord <= 1; ord++) {
        cell("P-enc", 0x801, 0, 1, ord, inB, sizeof inB, oB, refB);
        cell("P-dec", 0x801, 1, 1, ord, refB, (csz_t)oB,
             (long)sizeof inB, inB);
    }
    /* word-dump mechanics on order 1 */
    {
        static cstream_t s;
        memset(&s, 0xAA, sizeof s);
        int st = SI(&s, 0, 0x801);
        printf("CELL %d dump init=%d w=%lx,%lx,%lx,%lx state=%p\n", ++n,
               st, s.w0, s.w1, s.w2, s.w3, s.state);
        setfields(&s, 1, sout, sizeof sout, inB, sizeof inB);
        for (int i = 0; i < 3; i++) {
            int r = SP(&s, 0);
            printf("CELL %d dump p%d=%d w=%lx,%lx,%lx,%lx\n", ++n, i, r,
                   s.w0, s.w1, s.w2, s.w3);
            if (r != 0) break;
        }
        printf("CELL %d dump destroy=%d\n", ++n, SD(&s));
    }
    /* isvalid on live state */
    {
        static cstream_t s;
        memset(&s, 0, sizeof s);
        int st = SI(&s, 0, 0x801);
        printf("CELL %d isvalid-state init=%d valid=%d\n", ++n, st,
               st == 0 ? SISV(s.state) : -99);
        if (st == 0) SD(&s);
    }
    /* init acceptance completion */
    int acc[] = { 0x100, 0x205, 0x306, 0x801, 0x802, 0x891, 0x900, 0x901,
                  0xB02, 0x501, 0x201, 0xD05, 0xE05, 0x702, 0x0 };
    for (int i = 0; i < 15; i++) {
        static cstream_t s;
        memset(&s, 0, sizeof s);
        int r0, r1;
        r0 = SI(&s, 0, acc[i]);
        void *st0 = s.state;
        if (r0 == 0) SD(&s);
        memset(&s, 0, sizeof s);
        r1 = SI(&s, 1, acc[i]);
        void *st1 = s.state;
        if (r1 == 0) SD(&s);
        printf("CELL %d init-acc alg=0x%X op0=%d/%p op1=%d/%p\n", ++n,
               acc[i], r0, st0, r1, st1);
    }
    /* ges/gds completion */
    int gids[] = { 0x205, 0x802, 0x891, 0x901, 0xB02, 0x306 };
    for (int i = 0; i < 6; i++)
        printf("CELL %d gg alg=0x%X ge=%lu gd=%lu\n", ++n, gids[i],
               (unsigned long)GES(gids[i]), (unsigned long)GDS(gids[i]));
    /* identify matrix */
    int iids[] = { 0x801, 0x205, 0x306, 0x100, 0x900, 0xD05, 0xE05, 0x501,
                   0xB02 };
    for (int i = 0; i < 9; i++) {
        long on = (long)E(one, sizeof one, inB, sizeof inB, 0, iids[i]);
        int r = on > 0 ? SID(one, (csz_t)on) : -77;
        printf("CELL %d ident srcalg=0x%X n=%ld rc=%d/0x%X\n", ++n,
               iids[i], on, r, r);
    }
    {
        static uint8_t garbage[64];
        for (int i = 0; i < 64; i++) garbage[i] = (uint8_t)(i * 7 + 1);
        printf("CELL %d ident garbage rc=%d\n", ++n, SID(garbage, 64));
    }
    fork_reinit_E05();
    printf("n=%d\n", n);
    return 0;
}
