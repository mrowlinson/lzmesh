/* h4 — stream API probe. Layout/op/flag hypotheses validated on known id first. */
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
typedef int (*s_init_fn)(void *, int, int);
typedef int (*s_proc_fn)(void *, int);
typedef int (*s_des_fn)(void *);
typedef int (*s_1_fn)(void *);
typedef int (*s_ident_fn)(const uint8_t *, csz_t);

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
static ssz_fn ES, DS;
static s_init_fn SI;
static s_proc_fn SP;
static s_des_fn SD;
static ssz_fn GSS, GES, GDS;
static s_1_fn SISV;
static s_ident_fn SID;

static uint8_t inA[64], inB[256], inC[4096], one[8192], sout[8192], back[8192];
static int ncells;

static void mkinputs(void) {
    memset(inA, 'A', sizeof inA);
    for (int i = 0; i < (int)sizeof inB; i++) inB[i] = (uint8_t)(i * 31 + 7);
    for (int i = 0; i < (int)sizeof inC; i++)
        inC[i] = (uint8_t)("lorem ipsum dolor sit amet "[i % 27]);
}

/* pump: op guess, fflag guess. returns produced bytes, or -1*status on init fail */
static long pump(int alg, int op, int fflag, const uint8_t *in, csz_t nin,
                 int *st0, int *stN, int *nproc) {
    static cstream_t s;
    memset(&s, 0, sizeof s);
    s.dst_ptr = sout;
    s.dst_size = sizeof sout;
    s.src_ptr = in;
    s.src_size = nin;
    int st = SI(&s, op, alg);
    *st0 = st;
    *nproc = 0;
    if (st != 0) return -(long)st - 1000000L;
    int last = 0, stall = 0;
    for (int i = 0; i < 200; i++) {
        csz_t before = s.src_size + s.dst_size;
        st = SP(&s, (i == 0 && nin == 0) ? fflag : (s.src_size ? 0 : fflag));
        last = st;
        (*nproc)++;
        if (st != 0) break;
        if (s.src_size + s.dst_size == before && ++stall > 2) break;
    }
    *stN = last;
    long prod = (long)(sizeof sout - s.dst_size);
    SD(&s);
    return prod;
}

static void cell_pump(const char *tag, int alg, int op, int ff, const uint8_t *in,
                      csz_t nin, long oneN, const uint8_t *oneB) {
    int st0 = 0, stN = 0, np = 0;
    long pr = pump(alg, op, ff, in, nin, &st0, &stN, &np);
    int ident = (pr >= 0 && pr == oneN && !memcmp(sout, oneB, (size_t)pr));
    printf("CELL %d %s alg=0x%X op=%d ff=%d nin=%lu st0=%d stN=%d nproc=%d prod=%ld one=%ld ident=%d\n",
           ++ncells, tag, alg, op, ff, nin, st0, stN, np, pr, oneN, ident);
}

static void fork_ident(const char *tag, const uint8_t *buf, csz_t n) {
    fflush(stdout);
    pid_t p = fork();
    if (p == 0) {
        int r = SID(buf, n);
        printf("CELL %d %s n=%lu rc=%d rcx=0x%X\n", 999, tag, n, r, r);
        fflush(stdout);
        _exit(0);
    }
    int ws = 0;
    waitpid(p, &ws, 0);
    if (WIFEXITED(ws))
        printf("CELL %d %s n=%lu child_exit=%d\n", ++ncells, tag, n,
               WEXITSTATUS(ws));
    else if (WIFSIGNALED(ws))
        printf("CELL %d %s n=%lu child_sig=%d\n", ++ncells, tag, n,
               WTERMSIG(ws));
    else
        printf("CELL %d %s n=%lu child_unknown\n", ++ncells, tag, n);
}

int main(void) {
    setvbuf(stdout, 0, _IONBF, 0);
    alarm(100);
    mkinputs();
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) return 2;
    E = (enc_fn)dlsym(h, "compression_encode_buffer");
    D = (dec_fn)dlsym(h, "compression_decode_buffer");
    ES = (ssz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    DS = (ssz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    SI = (s_init_fn)dlsym(h, "compression_stream_init");
    SP = (s_proc_fn)dlsym(h, "compression_stream_process");
    SD = (s_des_fn)dlsym(h, "compression_stream_destroy");
    GSS = (ssz_fn)dlsym(h, "compression_stream_get_state_size");
    GES = (ssz_fn)dlsym(h, "compression_stream_get_encode_state_size");
    GDS = (ssz_fn)dlsym(h, "compression_stream_get_decode_state_size");
    SISV = (s_1_fn)dlsym(h, "compression_stream_is_state_valid");
    SID = (s_ident_fn)dlsym(h, "compression_stream_identify_algorithm");
    if (!E || !D || !SI || !SP || !SD || !GSS || !GES || !GDS) return 3;

    /* phase 0: state sizes */
    int ids[] = { 0xE00, 0xE01, 0xE05, 0xE09, 0xE02, 0x100, 0x200, 0x201,
                  0x306, 0x501, 0x600, 0x702, 0x801, 0x900, 0xA01, 0xB00,
                  0xC00, 0xD05, 0x001, 0xFFF };
    for (int i = 0; i < 20; i++)
        printf("CELL %d statesize alg=0x%X g=%lu ge=%lu gd=%lu\n", ++ncells,
               ids[i], GSS(ids[i]), GES(ids[i]), GDS(ids[i]));

    /* phase 1: validate trio on candidates */
    int cands[] = { 0x501, 0x801, 0x201, 0x100, 0x306 };
    for (int i = 0; i < 5; i++) {
        int a = cands[i];
        long on = (long)E(one, sizeof one, inB, sizeof inB, 0, a);
        for (int op = 0; op <= 1; op++)
            cell_pump("validate", a, op, 1, inB, sizeof inB, on, one);
    }
    /* decode-side validation on first candidate, both ops */
    {
        int a = cands[0];
        long on = (long)E(one, sizeof one, inB, sizeof inB, 0, a);
        long dn = (long)D(back, sizeof back, one, (csz_t)on, 0, a);
        for (int op = 0; op <= 1; op++)
            cell_pump("validate-dec", a, op, 1, one, (csz_t)on, dn, back);
    }

    /* phase 2: E-family attempts, 4 inputs x 4 levels x enc+dec */
    const uint8_t *ins[] = { inA, inB, inC, inA };
    csz_t nins[] = { sizeof inA, sizeof inB, sizeof inC, 0 };
    int lv[] = { 0xE00, 0xE01, 0xE05, 0xE09 };
    for (int l = 0; l < 4; l++)
        for (int k = 0; k < 4; k++) {
            long on =
                (long)E(one, sizeof one, ins[k], nins[k], 0, lv[l]);
            cell_pump("E-enc", lv[l], 0, 1, ins[k], nins[k], on, one);
            if (on > 0) {
                long dn =
                    (long)D(back, sizeof back, one, (csz_t)on, 0, lv[l]);
                cell_pump("E-dec", lv[l], 1, 1, one, (csz_t)on, dn, back);
            }
        }

    /* phase 3: fork-guarded identify */
    {
        long on = (long)E(one, sizeof one, inB, sizeof inB, 0, 0xE05);
        fork_ident("ident-lzmesh", one, (csz_t)on);
        long oz = (long)E(one, sizeof one, inB, sizeof inB, 0, 0x501);
        fork_ident("ident-0501", one, (csz_t)oz);
        static uint8_t garbage[64];
        for (int i = 0; i < 64; i++) garbage[i] = (uint8_t)(i * 7 + 1);
        fork_ident("ident-garbage", garbage, sizeof garbage);
    }

    /* phase 4: is_state_valid smoke */
    {
        static cstream_t s;
        memset(&s, 0, sizeof s);
        printf("CELL %d isvalid-zero st=%d\n", ++ncells, SISV(&s));
        s.dst_ptr = sout;
        s.dst_size = sizeof sout;
        s.src_ptr = inB;
        s.src_size = sizeof inB;
        int st = SI(&s, 0, 0x501);
        printf("CELL %d isvalid-0501 init=%d valid=%d state=%p\n", ++ncells,
               st, SISV(&s), s.state);
        SD(&s);
        memset(&s, 0, sizeof s);
        s.dst_ptr = sout;
        s.dst_size = sizeof sout;
        s.src_ptr = inB;
        s.src_size = sizeof inB;
        st = SI(&s, 0, 0xE05);
        printf("CELL %d isvalid-E05 init=%d valid=%d state=%p\n", ++ncells,
               st, SISV(&s), s.state);
        if (st == 0) SD(&s);
    }
    printf("ncells=%d\n", ncells);
    return 0;
}
