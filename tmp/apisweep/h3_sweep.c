/* h3 — algorithm-id sweep. Usage: h3 lo hi. CSV to stdout, unbuffered. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned long csz_t;
typedef csz_t (*enc_fn)(uint8_t *, csz_t, const uint8_t *, csz_t, void *, int);
typedef csz_t (*dec_fn)(uint8_t *, csz_t, const uint8_t *, csz_t, void *, int);
typedef csz_t (*ssz_fn)(int);

static uint8_t inA[64], inB[256], enc[8192], dec[512];

int main(int argc, char **argv) {
    if (argc != 3) {
        fprintf(stderr, "usage: h3 lo hi\n");
        return 2;
    }
    long lo = strtol(argv[1], 0, 0), hi = strtol(argv[2], 0, 0);
    void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
    if (!h) return 3;
    enc_fn E = (enc_fn)dlsym(h, "compression_encode_buffer");
    dec_fn D = (dec_fn)dlsym(h, "compression_decode_buffer");
    ssz_fn ES = (ssz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
    ssz_fn DS = (ssz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
    if (!E || !D || !ES || !DS) return 4;
    memset(inA, 'A', sizeof inA);
    for (int i = 0; i < (int)sizeof inB; i++) inB[i] = (uint8_t)(i * 31 + 7);
    setvbuf(stdout, 0, _IONBF, 0);
    printf("id,ess,dss,eA,decA,matchA,eB,decB,matchB,hex0,hex1,hex2,hex3\n");
    for (long id = lo; id <= hi; id++) {
        int a = (int)id;
        unsigned long ess = ES(a), dss = DS(a);
        unsigned long eA = 0, dA = 0, mA = 0, eB = 0, dB = 0, mB = 0;
        unsigned hx[4] = { 0, 0, 0, 0 };
        eA = E(enc, sizeof enc, inA, sizeof inA, 0, a);
        if (eA > 0 && eA <= sizeof enc) {
            for (int i = 0; i < 4 && i < (int)eA; i++) hx[i] = enc[i];
            dA = D(dec, sizeof inA, enc, eA, 0, a);
            mA = (dA == sizeof inA && !memcmp(inA, dec, dA));
            eB = E(enc, sizeof enc, inB, sizeof inB, 0, a);
            if (eB > 0 && eB <= sizeof enc) {
                dB = D(dec, sizeof inB, enc, eB, 0, a);
                mB = (dB == sizeof inB && !memcmp(inB, dec, dB));
            }
        }
        printf("0x%04lX,%lu,%lu,%lu,%lu,%lu,%lu,%lu,%lu,%02X,%02X,%02X,%02X\n",
               id, ess, dss, eA, dA, mA, eB, dB, mB, hx[0], hx[1], hx[2],
               hx[3]);
        if ((id & 0xFFF) == 0)
            fprintf(stderr, "at=0x%lX\n", id);
    }
    return 0;
}
