/* hist-x.c: B-hist N-gate crossover probe (land-tail for flex6 Q1b).
 * mirrors vehicle shapes exactly (scratch-flex6/enc-hist2.c / enc-hist8.c
 * else-arms + scalar if-arm). deterministic input (xorshift, seed 42).
 * usage: cc -O2 hist-x.c -o hist-x && ./hist-x
 */
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <time.h>

static uint64_t rng = 42;
static unsigned char buf[65536];   /* v1: uniform random (worst case for lanes) */
static unsigned char tbuf[65536];  /* v2: skewed text-like (repeats => chains) */
static uint32_t f0[256], f1[256], f2[256], f3[256], f4[256], f5[256], f6[256], f7[256];
static uint32_t ref[256];

static double now_ns(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return (double)t.tv_sec * 1e9 + (double)t.tv_nsec;
}

static void hist_scalar(const unsigned char *s, unsigned n, uint32_t *freq) {
    unsigned i;
    for (i = 0u; i < 256u; i++) freq[i] = 0u;
    for (i = 0u; i < n; i++) freq[s[i]]++;
}

static void hist_2(const unsigned char *s, unsigned n, uint32_t *freq) {
    unsigned i;
    for (i = 0u; i < 256u; i++) { freq[i] = 0u; f1[i] = 0u; }
    {   unsigned n2 = n, m2 = n2 & ~1u;
        for (i = 0u; i < m2; i += 2u) { freq[s[i]]++; f1[s[i + 1u]]++; }
        for (; i < n2; i++) freq[s[i]]++;
        for (i = 0u; i < 256u; i++) freq[i] += f1[i];
    }
}

static void hist_4(const unsigned char *s, unsigned n, uint32_t *freq) {
    /* shipped R12 shape (context arm; base ELSE4 verbatim logic) */
    unsigned i;
    for (i = 0u; i < 256u; i++) { freq[i] = 0u; f1[i] = 0u; f2[i] = 0u; f3[i] = 0u; }
    {   unsigned n4 = n, m4 = n4 & ~3u;
        for (i = 0u; i < m4; i += 4u) {
            freq[s[i]]++; f1[s[i+1u]]++; f2[s[i+2u]]++; f3[s[i+3u]]++;
        }
        for (; i < n4; i++) freq[s[i]]++;
        for (i = 0u; i < 256u; i++) freq[i] += f1[i] + f2[i] + f3[i];
    }
}

static void hist_8(const unsigned char *s, unsigned n, uint32_t *freq) {
    unsigned i;
    for (i = 0u; i < 256u; i++) {
        freq[i] = 0u; f1[i] = 0u; f2[i] = 0u; f3[i] = 0u;
        f4[i] = 0u; f5[i] = 0u; f6[i] = 0u; f7[i] = 0u;
    }
    {   unsigned n8 = n, m8 = n8 & ~7u;
        for (i = 0u; i < m8; i += 8u) {
            freq[s[i]]++; f1[s[i+1u]]++; f2[s[i+2u]]++; f3[s[i+3u]]++;
            f4[s[i+4u]]++; f5[s[i+5u]]++; f6[s[i+6u]]++; f7[s[i+7u]]++;
        }
        for (; i < n8; i++) freq[s[i]]++;
        for (i = 0u; i < 256u; i++)
            freq[i] += f1[i]+f2[i]+f3[i]+f4[i]+f5[i]+f6[i]+f7[i];
    }
}

static double bench(void (*h)(const unsigned char*, unsigned, uint32_t*), unsigned n) {
    /* calibrate reps to ~50ms, then 7 timed runs, min-of-7 */
    int r, k;
    double t0, best = 1e18;
    h(buf, n, f0);
    for (r = 1; ; r *= 4) {
        t0 = now_ns();
        for (k = 0; k < r; k++) h(buf, n, f0);
        if (now_ns() - t0 > 5e7 || r > 1000000) break;
    }
    for (k = 0; k < 7; k++) {
        int j;
        t0 = now_ns();
        for (j = 0; j < r; j++) h(buf, n, f0);
        { double d = (now_ns() - t0) / r; if (d < best) best = d; }
    }
    return best / (n ? n : 1); /* ns/byte */
}

static void sweep(const unsigned char *d, const char *tag) {
    static const unsigned ns[] = {128,256,512,1024,2048,4096,8192,16384,32768,65536};
    unsigned ni;
    /* bench() uses global buf; redirect via memcpy for tbuf sweeps */
    printf("== %s ==\n%-8s %10s %10s %10s %10s\n", tag, "n", "scalar", "lane2", "lane4", "lane8");
    for (ni = 0; ni < sizeof(ns)/sizeof(ns[0]); ni++) {
        unsigned n = ns[ni];
        double s, h2, h4, h8;
        if (d != buf) memcpy(buf, d, n > sizeof buf ? sizeof buf : n);
        s = bench(hist_scalar, n); h2 = bench(hist_2, n);
        h4 = bench(hist_4, n); h8 = bench(hist_8, n);
        printf("%-8u %10.3f %10.3f %10.3f %10.3f\n", n, s, h2, h4, h8);
    }
    { unsigned c2 = 0, c4 = 0, c8 = 0, i;
      double ps=0, p2=0, p4=0, p8=0;
      for (i = 0; i < sizeof(ns)/sizeof(ns[0]); i++) {
          unsigned n = ns[i];
          double s, h2, h4, h8;
          if (d != buf) memcpy(buf, d, n > sizeof buf ? sizeof buf : n);
          s = bench(hist_scalar, n); h2 = bench(hist_2, n);
          h4 = bench(hist_4, n); h8 = bench(hist_8, n);
          if (!c2 && h2 < s && p2 < ps && i > 0) c2 = ns[i-1];
          if (!c4 && h4 < s && p4 < ps && i > 0) c4 = ns[i-1];
          if (!c8 && h8 < s && p8 < ps && i > 0) c8 = ns[i-1];
          ps = s; p2 = h2; p4 = h4; p8 = h8;
      }
      printf("XOVER-%s lane2=%u lane4=%u lane8=%u (0=none-in-range)\n", tag, c2, c4, c8);
    }
}

int main(void) {
    unsigned ni;
    int bad = 0;
    for (ni = 0; ni < sizeof buf; ni++) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; buf[ni] = (unsigned char)(rng >> 11); }
    /* skewed text-like: 80% low-nibble (repeats), 20% full byte */
    for (ni = 0; ni < sizeof tbuf; ni++) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; tbuf[ni] = (rng & 7) < 6 ? (unsigned char)(0x20 + (rng & 0x0F)) : (unsigned char)(rng >> 11); }
    /* correctness: all arms == scalar, both inputs */
    { unsigned n;
      for (n = 1; n <= 32768; n = n * 3 + 1) {
          hist_scalar(buf, n, ref);
          hist_2(buf, n, f0); if (memcmp(ref, f0, sizeof ref)) { printf("MISMATCH h2-rand n=%u\n", n); bad = 1; }
          hist_4(buf, n, f0); if (memcmp(ref, f0, sizeof ref)) { printf("MISMATCH h4-rand n=%u\n", n); bad = 1; }
          hist_8(buf, n, f0); if (memcmp(ref, f0, sizeof ref)) { printf("MISMATCH h8-rand n=%u\n", n); bad = 1; }
          hist_scalar(tbuf, n, ref);
          hist_2(tbuf, n, f0); if (memcmp(ref, f0, sizeof ref)) { printf("MISMATCH h2-skew n=%u\n", n); bad = 1; }
          hist_4(tbuf, n, f0); if (memcmp(ref, f0, sizeof ref)) { printf("MISMATCH h4-skew n=%u\n", n); bad = 1; }
          hist_8(tbuf, n, f0); if (memcmp(ref, f0, sizeof ref)) { printf("MISMATCH h8-skew n=%u\n", n); bad = 1; }
      }
      printf("correct=%s\n", bad ? "FAIL" : "OK");
    }
    sweep(buf, "uniform");
    sweep(tbuf, "skewed");
    return bad;
}
