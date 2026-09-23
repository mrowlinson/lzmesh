/* gramspot-r2.c — R2 structure-aware grammar spot (NOT a port change).
 * Grammar sourced PORT-SIDE ONLY: test_framing.c header comment (S2.1-S2.4
 * pins), lzmesh.h API contract, lzmesh_dec.c u1/u6h comments.
 * Pinned grammar: tags {00 RAW, 01 COMP, FF END}; RAW = 00+u32ds+bytes+FF;
 * COMP = 01+u32ds+u16bo+u16fo+...+5xu16 footer, block len fo+10,
 * gates fo<ds, bo<=fo, bo>=9, ds!=0; sizer needs exact END landing,
 * decoder stops at END and ignores trailing.
 * Phase A: exhaustive boundary sweeps. Phase B: seeded structured-random.
 * Usage: gramspot-r2 [seed] [phaseB-iters]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "lzmesh.h"

#define DST_CAP (4u << 20)
static uint8_t dst[DST_CAP], frame[70000], enc[70000], zsrc[4096];

static unsigned long long rng;
static unsigned long long nx(void) {
    rng ^= rng >> 12; rng ^= rng << 25; rng ^= rng >> 27;
    return rng * 0x2545F4914F6CDD1DULL;
}
static size_t rup(size_t n) { return n ? (size_t)(nx() % n) : 0; }

static void *g_ds;
static unsigned long long nvec, nacc, nref, nds_nz;
static size_t maxds;

static void w16(uint8_t *p, unsigned v) { p[0] = v & 0xFF; p[1] = v >> 8; }
static void w32(uint8_t *p, unsigned long v) {
    p[0] = v & 0xFF; p[1] = (v >> 8) & 0xFF;
    p[2] = (v >> 16) & 0xFF; p[3] = (v >> 24) & 0xFF;
}

/* One vector through sizer + decode x4 cap/scratch shapes. */
static void vec(const uint8_t *b, size_t n) {
    nvec++;
    size_t ds = lzmesh_decoded_size(b, n);
    if (ds > maxds) maxds = ds;
    if (ds) nds_nz++;
    for (int s = 0; s < 4; s++) {
        size_t cap = ds == 0 ? (const size_t[]){0, 1, 64, 4096}[s]
                   : ds > DST_CAP ? DST_CAP
                   : (s == 2 ? ds / 2 : s == 3 ? ds + 1024 : ds);
        if ((s == 3) && ds + 1024 > DST_CAP) cap = DST_CAP;
        if (cap > 0) memset(dst, 0xA5, cap < 4096 ? cap : 4096);
        size_t g = lzmesh_decode(dst, cap, b, n, (s & 1) ? g_ds : NULL);
        if (g) nacc++; else nref++;
    }
}

static const unsigned long DS_V[] = { 0, 1, 2, 9, 21, 22, 23, 255, 256,
    1000, 4096, 65535, 65536, 16777215, 16777216, 2147483647UL,
    2147483648UL, 4294967295UL };
static const unsigned B16_V[] = { 0, 1, 2, 8, 9, 10, 11, 12, 13, 22, 23,
    255, 256, 4096, 65534, 65535 };

int main(int argc, char **argv) {
    rng = (argc > 1) ? strtoull(argv[1], 0, 0) : 0x6AA9ULL;
    if (!rng) rng = 0x6AA9ULL;
    unsigned long long phB = (argc > 2) ? strtoull(argv[2], 0, 0) : 50000;
    size_t dsz = lzmesh_decode_scratch_size();
    g_ds = dsz ? malloc(dsz) : NULL;

    /* self-encoded COMP bases: shapes x levels */
    static const int LV[4] = { 0xE00, 0xE01, 0xE05, 0xE09 };
    uint8_t bases[4][256];
    size_t blen[4];
    for (int i = 0; i < 4; i++) {
        size_t n = (i == 3) ? 300 : 22;
        for (size_t k = 0; k < n; k++)
            zsrc[k] = i == 0 ? 0 : i == 1 ? (uint8_t)(k & 7)
                    : i == 2 ? (uint8_t)(nx() & 0xFF) : (uint8_t)(32 + k % 95);
        blen[i] = lzmesh_encode(bases[i], sizeof bases[i], zsrc, n, NULL, LV[i]);
    }

    /* A1: RAW sweeps: ds x payload-shape x END-shape x trailing */
    for (size_t di = 0; di < sizeof DS_V / sizeof *DS_V; di++) {
        unsigned long ds = DS_V[di];
        for (int pay = 0; pay < 4; pay++) {
            size_t pn = ds > 60000 ? 60000 : (size_t)ds;
            if (pay == 1 && pn > 0) pn--;          /* short */
            if (pay == 2 && pn < 60000) pn++;      /* long */
            if (pay == 3) pn = pn > 10 ? 10 : pn;  /* tiny */
            frame[0] = 0x00; w32(frame + 1, ds);
            for (size_t k = 0; k < pn; k++) frame[5 + k] = (uint8_t)k;
            for (int e = 0; e < 3; e++) {
                size_t n = 5 + pn;
                if (e == 0) frame[n++] = 0xFF;
                else if (e == 1) frame[n++] = 0x00; /* wrong END */
                /* e==2: missing END */
                vec(frame, n);
                if (e == 0) { /* trailing variants */
                    frame[n] = 0x00; vec(frame, n + 1);
                    memset(frame + n, 0xAB, 5); vec(frame, n + 5);
                    frame[n] = 0xFF; vec(frame, n + 1); /* double END */
                }
            }
        }
    }
    /* A2: tag sweep: all 256 first-tags over RAW-1 + COMP-zeros22 bodies */
    { static const uint8_t r1[7] = { 0, 1, 0, 0, 0, 0x41, 0xFF };
      for (int t = 0; t < 256; t++) {
          memcpy(frame, r1, 7); frame[0] = (uint8_t)t; vec(frame, 7);
          if (blen[0]) {
              size_t n = blen[0] < sizeof frame ? blen[0] : sizeof frame;
              memcpy(frame, bases[0], n); frame[0] = (uint8_t)t; vec(frame, n);
          }
      } }
    /* A3: COMP header field sweeps on each base: bo x fo x ds */
    for (int b = 0; b < 4; b++) {
        if (!blen[b] || blen[b] > sizeof frame - 12) continue;
        for (size_t bi = 0; bi < sizeof B16_V / sizeof *B16_V; bi++)
            for (size_t fi = 0; fi < sizeof B16_V / sizeof *B16_V; fi++)
                for (int dsv = 0; dsv < 8; dsv++) {
                    static const unsigned long D[] = { 0, 1, 9, 21, 22, 23,
                        256, 65535 };
                    size_t n = blen[b];
                    memcpy(frame, bases[b], n);
                    w32(frame + 1, D[dsv]);
                    w16(frame + 5, B16_V[bi]); w16(frame + 7, B16_V[fi]);
                    vec(frame, n);
                    /* exact-END-landing variant: pad/truncate to fo+11 */
                    unsigned fo = B16_V[fi];
                    if (fo + 11 < sizeof frame && fo + 11 > 12) {
                        size_t m = fo + 11;
                        memcpy(frame, bases[b], n < m ? n : m);
                        w32(frame + 1, D[dsv]);
                        w16(frame + 5, B16_V[bi]); w16(frame + 7, fo);
                        if (m > n) memset(frame + n, 0, m - n);
                        frame[m - 1] = 0xFF;
                        vec(frame, m);
                    }
                }
    }
    /* A4: footer sweeps: 5xu16 tail fields over each base */
    for (int b = 0; b < 4; b++) {
        if (!blen[b] || blen[b] < 20) continue;
        size_t n = blen[b];
        for (int f = 0; f < 5; f++)
            for (size_t vi = 0; vi < sizeof B16_V / sizeof *B16_V; vi++) {
                memcpy(frame, bases[b], n);
                w16(frame + n - 11 + f * 2, B16_V[vi]);
                vec(frame, n);
            }
        /* all-footer boundary combos */
        for (size_t c = 0; c < 64; c++) {
            memcpy(frame, bases[b], n);
            for (int f = 0; f < 5; f++)
                w16(frame + n - 11 + f * 2, (c >> f) & 1 ? 65535 : 0);
            vec(frame, n);
        }
    }
    /* A5: bit flips across first COMP base header+footer */
    if (blen[0]) {
        size_t n = blen[0];
        for (size_t i = 0; i < 12 && i < n; i++)
            for (int bit = 0; bit < 8; bit++) {
                memcpy(frame, bases[0], n);
                frame[i] ^= (uint8_t)(1 << bit); vec(frame, n);
            }
        for (size_t i = n > 11 ? n - 11 : 0; i < n; i++)
            for (int bit = 0; bit < 8; bit++) {
                memcpy(frame, bases[0], n);
                frame[i] ^= (uint8_t)(1 << bit); vec(frame, n);
            }
    }
    /* A6: multi-block chains */
    { static const uint8_t r1[7] = { 0, 1, 0, 0, 0, 0x41, 0xFF };
      static const uint8_t r2[8] = { 0, 2, 0, 0, 0, 0x42, 0x43, 0xFF };
      uint8_t blk[3][64]; size_t bl[3];
      memcpy(blk[0], r1, 7); bl[0] = 6;         /* RAW-1 sans END */
      memcpy(blk[1], r2, 8); bl[1] = 7;         /* RAW-2 sans END */
      bl[2] = 0;
      if (blen[0] && blen[0] <= 64) { memcpy(blk[2], bases[0], blen[0]); bl[2] = blen[0]; }
      for (int a = 0; a < 3; a++) for (int c = 0; c < 3; c++) {
          if (!bl[a] || !bl[c]) continue;
          size_t n = 0;
          memcpy(frame, blk[a], bl[a]); n += bl[a];
          memcpy(frame + n, blk[c], bl[c]); n += bl[c];
          frame[n++] = 0xFF; vec(frame, n);       /* A+B+END */
          vec(frame, n - 1);                        /* missing END */
          { size_t m = n; frame[m++] = 0xFF; vec(frame, m); } /* dbl END */
          /* garbage 2nd block */
          memcpy(frame, blk[a], bl[a]);
          for (int k = 0; k < 12; k++) frame[bl[a] + k] = (uint8_t)(0x10 + k);
          frame[bl[a] + 12] = 0xFF; vec(frame, bl[a] + 13);
      }
      /* 3-block + empty-blocks edges */
      memcpy(frame, blk[0], bl[0]); memcpy(frame + bl[0], blk[1], bl[1]);
      memcpy(frame + bl[0] + bl[1], blk[0], bl[0]);
      frame[bl[0] + bl[1] + bl[0]] = 0xFF;
      vec(frame, bl[0] + bl[1] + bl[0] + 1);
      { static const uint8_t e1[] = { 0xFF }; vec(e1, 1); }       /* bare END */
      { static const uint8_t e2[] = { 0xFF, 0xFF }; vec(e2, 2); } /* dbl END */
      vec(NULL, 0);                                                /* empty */
    }

    /* Phase B: structured-random: random valid-ish skeletons + field noise */
    for (unsigned long long i = 0; i < phB; i++) {
        int nb = 1 + rup(3);
        size_t n = 0;
        for (int b = 0; b < nb && n + 20 < sizeof frame; b++) {
            int tag = rup(10);
            if (tag < 4) { /* RAW-ish */
                unsigned long ds = rup(12) < 9 ? rup(3000)
                    : DS_V[rup(sizeof DS_V / sizeof *DS_V)];
                size_t pn = ds > 6000 ? 6000 : (size_t)ds;
                if (rup(4) == 0 && pn) pn = rup(pn + 1);
                frame[n++] = rup(20) ? 0x00 : (uint8_t)rup(256);
                w32(frame + n, rup(20) ? ds : (unsigned long)nx()); n += 4;
                for (size_t k = 0; k < pn && n < sizeof frame; k++)
                    frame[n++] = (uint8_t)nx();
            } else if (tag < 8 && blen[0]) { /* COMP-ish from base */
                size_t m = blen[0];
                if (m + n >= sizeof frame) break;
                memcpy(frame + n, bases[rup(4) % 4 == 0 ? 0 : rup(4) < 4 ? (int)rup(4) : 0], m);
                int muts = rup(5);
                for (int mm = 0; mm < muts; mm++) {
                    size_t at = rup(m);
                    frame[n + at] = (uint8_t)nx();
                }
                if (rup(3) == 0) w32(frame + n + 1, (unsigned long)nx());
                if (rup(3) == 0) w16(frame + n + 5, (unsigned)nx());
                if (rup(3) == 0) w16(frame + n + 7, (unsigned)nx());
                n += m;
            } else { /* raw noise block */
                size_t m = 1 + rup(40);
                if (m + n >= sizeof frame) break;
                for (size_t k = 0; k < m; k++) frame[n++] = (uint8_t)nx();
            }
        }
        if (rup(5)) frame[n++] = 0xFF;
        if (rup(6) == 0) { size_t t = rup(8); for (size_t k = 0; k < t; k++) frame[n++] = (uint8_t)nx(); }
        vec(frame, n);
    }
    printf("GRAM nvec=%llu acc=%llu ref=%llu dsnz=%llu maxds=%zu\n",
           nvec, nacc, nref, nds_nz, maxds);
    return 0;
}
