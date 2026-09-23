/* boundsrc-B2 black-box harness — dlopen Apple encoder ONLY, no static reads.
 * Build: cc -O2 -o harness harness.c
 * Usage: ./harness L D [dylib_path] [level_hex]
 *  L,D = cell. dylib_path default $TARGET_DYLIB or /usr/lib/libcompression.dylib.
 *  level default 0xE05. Reports e_plant vs e_control. TAKE ⟺ e_plant < e_control.
 * Inputs: AB-repeat base N=D+L+1, P=@0+P@D+0xFF stopper vs P@0+Q@D+0xFF control.
 *  P[k]=0x43+k (CDE...), Q[k]=0x54+k (TUV...), base 0x41/0x42, stopper 0xFF unique.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>

typedef int comp_alg_t;
typedef size_t (*enc_fn_t)(uint8_t*, size_t, const uint8_t*, size_t, void*, comp_alg_t);
typedef size_t (*dec_fn_t)(uint8_t*, size_t, const uint8_t*, size_t, void*, comp_alg_t);
typedef size_t (*sz_fn_t)(comp_alg_t);

static void fill_ab(uint8_t *b, size_t n) {
    for (size_t i = 0; i < n; i++) b[i] = (i & 1) ? 0x42 : 0x41;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s L D [dylib] [level_hex]\n", argv[0]); return 2; }
    long L = atol(argv[1]);
    long long Dll = atoll(argv[2]);
    if (L < 1 || L > 64 || Dll < 1) { fprintf(stderr, "bad L/D\n"); return 2; }
    size_t len = (size_t)L;
    size_t dist = (size_t)Dll;
    const char *dylib = NULL;
    if (argc >= 4) dylib = argv[3];
    else dylib = getenv("TARGET_DYLIB");
    if (!dylib || !dylib[0]) dylib = "/usr/lib/libcompression.dylib";
    long level = 0xE05;
    if (argc >= 5) level = strtol(argv[4], NULL, 0);

    void *h = dlopen(dylib, RTLD_NOW);
    if (!h) { fprintf(stderr, "dlopen fail %s: %s\n", dylib, dlerror()); return 1; }
    enc_fn_t cenc = (enc_fn_t)dlsym(h, "compression_encode_buffer");
    dec_fn_t cdec = (dec_fn_t)dlsym(h, "compression_decode_buffer");
    sz_fn_t e_sz = (sz_fn_t)dlsym(h, "compression_encode_scratch_buffer_size");
    sz_fn_t d_sz = (sz_fn_t)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!cenc) { fprintf(stderr, "dlsym encode fail: %s\n", dlerror()); return 1; }

    size_t N = dist + len + 1;
    size_t OUT = N + 131072;
    printf("DYLIB=%s LEVEL=0x%lx L=%zu D=%zu N=%zu OUT=%zu\n", dylib, level, len, dist, N, OUT);
    if (e_sz && d_sz) printf("SCRATCH dec=%zu enc=%zu\n", d_sz((comp_alg_t)level), e_sz((comp_alg_t)level));
    else printf("SCRATCH unknown (dlsym miss)\n");
    fflush(stdout);

    /* plant */
    uint8_t *pin = (uint8_t*)malloc(N);
    uint8_t *pout = (uint8_t*)malloc(OUT);
    if (!pin || !pout) { fprintf(stderr, "malloc plant fail N=%zu\n", N); return 1; }
    fill_ab(pin, N);
    for (size_t k = 0; k < len; k++) { uint8_t p = (uint8_t)(0x43 + k); pin[k] = p; pin[dist + k] = p; }
    pin[dist + len] = 0xFF;
    size_t e_plant = cenc(pout, OUT, pin, N, NULL, (comp_alg_t)level);
    printf("PLANT e=%zu %s\n", e_plant, e_plant ? "ok" : "FAIL0");
    fflush(stdout);
    if (!e_plant) { fprintf(stderr, "plant encode returned 0\n"); return 1; }

    /* control */
    uint8_t *cin = (uint8_t*)malloc(N);
    uint8_t *cout = (uint8_t*)malloc(OUT);
    if (!cin || !cout) { fprintf(stderr, "malloc control fail\n"); return 1; }
    fill_ab(cin, N);
    for (size_t k = 0; k < len; k++) { cin[k] = (uint8_t)(0x43 + k); cin[dist + k] = (uint8_t)(0x54 + k); }
    cin[dist + len] = 0xFF;
    size_t e_control = cenc(cout, OUT, cin, N, NULL, (comp_alg_t)level);
    printf("CONTROL e=%zu %s\n", e_control, e_control ? "ok" : "FAIL0");
    fflush(stdout);
    if (!e_control) { fprintf(stderr, "control encode returned 0\n"); return 1; }

    long delta = (long)e_control - (long)e_plant; /* >0 ⟹ plant saved ⟹ TAKE */
    const char *meas = (e_plant < e_control) ? "TAKE" : "SKIP";
    printf("CELL L=%zu D=%zu N=%zu e_plant=%zu e_control=%zu delta=%ld MEASURED=%s\n",
        len, dist, N, e_plant, e_control, delta, meas);

    /* round-trip verify for small N only (fast), skip large */
    if (N <= 2097152 && cdec) {
        uint8_t *dec = (uint8_t*)malloc(N);
        if (dec) {
            size_t d1 = cdec(dec, N, pout, e_plant, NULL, (comp_alg_t)level);
            int ok1 = (d1 == N && memcmp(dec, pin, N) == 0);
            size_t d2 = cdec(dec, N, cout, e_control, NULL, (comp_alg_t)level);
            int ok2 = (d2 == N && memcmp(dec, cin, N) == 0);
            printf("VERIFY plant_rt=%s(%zu) control_rt=%s(%zu)\n",
                ok1 ? "OK" : "MISMATCH", d1, ok2 ? "OK" : "MISMATCH", d2);
            free(dec);
            if (!ok1 || !ok2) return 1;
        }
    } else {
        printf("VERIFY skipped (N>2M or no decode sym)\n");
    }
    free(pin); free(pout); free(cin); free(cout);
    return 0;
}
