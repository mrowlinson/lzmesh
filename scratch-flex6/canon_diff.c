/* canon_diff.c: differential fuzz lzmesh_pack1_canon (base vs vehicle .o).
 * usage: canon_diff <seed> ; prints per-case <ret> <codes-md5-ish> for diff.
 * covers: random lens (0..12, incl >maxlen + zeros), Kraft-exact + non-Kraft,
 * degenerate (all-zero, singleton), nsym {11, 256}, maxlen {5, 10}. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
extern unsigned lzmesh_pack1_canon(const uint8_t *lens, unsigned nsym,
                                   uint16_t *codes, unsigned maxlen);
static uint32_t rng_state;
static uint32_t rng(void) {
    rng_state = rng_state * 1664525u + 1013904223u;
    return (rng_state >> 8) & 0xFFFFu;
}
int main(int argc, char **argv) {
    uint8_t lens[256];
    uint16_t codes[256];
    unsigned cases = 5000, c, i;
    unsigned seed = argc > 1 ? (unsigned)atoi(argv[1]) : 1u;
    rng_state = seed ? seed : 1u;
    for (c = 0; c < cases; c++) {
        unsigned nsym = (c % 3 == 0) ? 11u : 256u;
        unsigned maxlen = (c % 2 == 0) ? 10u : 5u;
        unsigned mode = c % 5;
        unsigned ret;
        uint32_t h = 0u;
        for (i = 0; i < nsym; i++) {
            unsigned v;
            if (mode == 0) v = rng() % 13u;              /* 0..12 wide */
            else if (mode == 1) v = 1u + rng() % 10u;    /* 1..10 dense */
            else if (mode == 2) v = (rng() % 4u == 0) ? 0u : 1u + rng() % 5u;
            else if (mode == 3) v = 0u;                  /* all-zero */
            else v = 10u;                                /* all-max */
            lens[i] = (uint8_t)v;
        }
        if (mode == 4 && nsym > 1) lens[0] = 1u; /* singleton-ish variant */
        if (c >= 4000) {
            /* Kraft-exact templates (success-path coverage): 2^L syms at len L,
             * singleton len-1 (degenerate-double path), mixed exact splits. */
            unsigned t = (c - 4000) % 14u, L;
            for (i = 0; i < nsym; i++) lens[i] = 0u;
            if (t < 10u) {
                L = t + 1u;
                for (i = 0; i < nsym && i < (1u << L); i++) lens[i] = (uint8_t)L;
            } else if (t == 10u) {
                lens[0] = 1u;
            } else if (t == 11u) {
                lens[0] = 1u; lens[1] = 2u; lens[2] = 2u; /* 1/2+1/4+1/4 exact */
            } else if (t == 12u) {
                for (i = 0; i < 8 && i < nsym; i++) lens[i] = 4u;
                if (nsym > 8) { lens[8] = 3u; lens[9] = 3u; } /* 8/16+2/8 exact */
            } else {
                for (i = 0; i < nsym; i++) lens[i] = 8u;
                /* 256@8 = kraft exact; 11@8 = non-exact control */
            }
        }
        memset(codes, 0xA5, sizeof codes);
        ret = lzmesh_pack1_canon(lens, nsym, codes, maxlen);
        for (i = 0; i < nsym; i++) h = h * 31u + codes[i];
        printf("%u %u %08x\n", ret, nsym * 100 + maxlen, h);
    }
    return 0;
}
