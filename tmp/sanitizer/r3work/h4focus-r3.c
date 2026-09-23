/* h4focus-r3.c — R3 throwaway H4-focus driver (NOT a port change).
 * White-box: includes the M38 dec TU, calls lz_u6v_q1_gate directly with
 * crafted 51-shape lane structs (L0[8] sweep x N/tag11/edge configs +
 * near-miss b8 pairs + random gate fuzz). Black-box: public-API
 * single-byte sweeps at input offsets 0..31 over valid COMP frames +
 * low-offset random mutants. ASan+UBSan watch everything.
 * Usage: h4focus-r3 [black_iters] (default 50000)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include "lzmesh.h"
#include "src/lzmesh_dec.c" /* white-box: same TU, instrumented */

static unsigned long long h4_rng;
static unsigned long long h4_next64(void) {
    h4_rng ^= h4_rng >> 12; h4_rng ^= h4_rng << 25; h4_rng ^= h4_rng >> 27;
    return h4_rng * 0x2545F4914F6CDD1DULL;
}
static unsigned h4_upto(unsigned n) { return n ? (unsigned)(h4_next64() % n) : 0; }

/* ---- white-box helpers: build a 51-shape lanes struct ---- */
static uint8_t h4_l0[16];
static uint8_t h4_lx[8][8];
static struct lz_u3_lanes h4_lanes;

static void h4_mk51(unsigned b8, const unsigned char heads[7]) {
    int k;
    memset(h4_l0, 0, sizeof h4_l0);
    h4_l0[0] = 0x09; h4_l0[4] = 0x02; h4_l0[5] = 0x00; h4_l0[6] = 0x01;
    h4_l0[8] = (uint8_t)b8;
    h4_lanes.l[0].p = h4_l0; h4_lanes.l[0].len = 10; h4_lanes.l[0].bitpos = 0;
    for (k = 1; k < 8; k++) {
        h4_lx[k][0] = heads[k - 1]; h4_lx[k][1] = 0xAA;
        h4_lanes.l[k].p = h4_lx[k]; h4_lanes.l[k].len = 2;
        h4_lanes.l[k].bitpos = 0;
    }
}

/* heads with exactly n of tags {1,2}, rest 0; t11 puts a tag-3 at slot 0 */
static void h4_heads(unsigned n, int t11, unsigned char out[7]) {
    int k;
    for (k = 0; k < 7; k++) out[k] = 0x00;
    for (k = 0; k < (int)n && k < 7; k++) out[k] = (k & 1) ? 0x02 : 0x01;
    if (t11) out[6] = 0x03;
}

int main(int argc, char **argv) {
    unsigned long black_n = (argc > 1) ? strtoul(argv[1], 0, 0) : 50000;
    unsigned char heads[7];
    unsigned b8, n, t11, i;
    unsigned long w_calls = 0, w_fail = 0, w_ok = 0;
    unsigned long spec_bad = 0;
    h4_rng = 0x14F0C5EEDULL;
    /* W1: L0[8] full sweep x N(0..7) x t11(0/1), sig base */
    for (n = 0; n <= 7; n++) {
        for (t11 = 0; t11 <= 1; t11++) {
            h4_heads(n, (int)t11, heads);
            for (b8 = 0; b8 < 256; b8++) {
                int v;
                h4_mk51(b8, heads);
                v = lz_u6v_q1_gate(&h4_lanes, 0, 1);
                w_calls++;
                if (v == LZ_U3_OK) w_ok++;
                else { w_fail++; printf("W1 FAILCELL n=%u t11=%u b8=%02x\n", n, t11, b8); }
                /* spec per H4 comment: FAIL iff b8==00 && !t11 && nn==1,
                 * where nn counts tags {1,2} over lanes 1..7. Note: when
                 * t11==1 the tag-3 sits at slot 6, so nn counts slots 0..5
                 * only; our n<=7 construction keeps nn==n for slots used. */
                if (b8 == 0x00 && t11 == 0 && n == 1 && v != LZ_U3_FAIL)
                    spec_bad++;
            }
        }
    }
    printf("W1 sweep calls=%lu ok=%lu fail=%lu spec_bad=%lu\n",
           w_calls, w_ok, w_fail, spec_bad);

    /* W2: near-miss b8 pairs/triples over random configs */
    {
        static const unsigned b8set[6] = { 0x00, 0x01, 0x02, 0x04, 0x06, 0xFF };
        unsigned long pairs = 0, flips = 0;
        unsigned long triple_fail00_only = 0;
        for (i = 0; i < 2048; i++) {
            int v[6];
            unsigned b;
            for (b = 0; b < 7; b++) {
                unsigned t = h4_upto(4);
                heads[b] = (unsigned char)(t | (h4_upto(256) & 0xFC));
            }
            for (b = 0; b < 6; b++) {
                h4_mk51(b8set[b], heads);
                v[b] = lz_u6v_q1_gate(&h4_lanes, 0, 1);
                w_calls++;
                if (v[b] == LZ_U3_OK) w_ok++; else w_fail++;
            }
            pairs++;
            if (v[0] != v[2] || v[0] != v[4]) flips++;
            if (v[0] == LZ_U3_FAIL && v[2] == LZ_U3_OK && v[4] == LZ_U3_OK)
                triple_fail00_only++;
        }
        printf("W2 nearmiss pairs=%lu flips=%lu fail00_only=%lu\n",
               pairs, flips, triple_fail00_only);
    }

    /* W3: edge shapes */
    {
        unsigned long e_calls = 0;
        int v;
        /* L0 len 7/8 (H4 early-OK), len 10 sig */
        unsigned lens[3] = { 7, 8, 10 };
        for (i = 0; i < 3; i++) {
            h4_heads(1, 0, heads);
            h4_mk51(0x00, heads);
            h4_lanes.l[0].len = lens[i];
            v = lz_u6v_q1_gate(&h4_lanes, 0, 1);
            e_calls++;
            printf("W3 len=%u b8=00 N=1 -> %s\n", lens[i],
                   v == LZ_U3_OK ? "OK" : "FAIL");
        }
        /* NULL / empty lane k=1..7 (fail-open OK expected) */
        for (i = 1; i < 8; i++) {
            h4_heads(1, 0, heads);
            h4_mk51(0x00, heads);
            h4_lanes.l[i].p = NULL; h4_lanes.l[i].len = 0;
            v = lz_u6v_q1_gate(&h4_lanes, 0, 1);
            e_calls++;
            if (v != LZ_U3_OK)
                printf("W3 NULL-lane%u -> FAIL (unexpected)\n", i);
        }
        /* entry guards */
        h4_heads(1, 0, heads);
        h4_mk51(0x00, heads);
        printf("W3 guards null=%d nohuf=%d dc1=%d (1=OK expected)\n",
               lz_u6v_q1_gate(NULL, 0, 1),
               lz_u6v_q1_gate(&h4_lanes, 0, 0),
               lz_u6v_q1_gate(&h4_lanes, 1, 1));
        e_calls += 3;
        /* non-sig triples (pre-H4 branch context): b4 odd / b5!=0 / b6 non-pow2 */
        {
            static const unsigned char t[4][3] = {
                { 0x03, 0x00, 0x01 }, { 0x02, 0x07, 0x01 },
                { 0x02, 0x00, 0x03 }, { 0x00, 0x00, 0x00 }
            };
            for (i = 0; i < 4; i++) {
                h4_heads(1, 0, heads);
                h4_mk51(0x00, heads);
                h4_l0[4] = t[i][0]; h4_l0[5] = t[i][1]; h4_l0[6] = t[i][2];
                v = lz_u6v_q1_gate(&h4_lanes, 0, 1);
                e_calls++;
                printf("W3 nonsig %02x%02x%02x -> %s\n", t[i][0], t[i][1],
                       t[i][2], v == LZ_U3_OK ? "OK" : "FAIL");
            }
        }
        /* keyed 09-run non-sig context (N-check path above H4) */
        h4_heads(1, 0, heads);
        h4_mk51(0x02, heads);
        h4_l0[0] = 0x09; h4_l0[4] = 0x02; h4_l0[5] = 0x04; h4_l0[6] = 0x00;
        v = lz_u6v_q1_gate(&h4_lanes, 0, 1);
        e_calls++;
        printf("W3 keyed09 N=1 -> %s (OK expected)\n",
               v == LZ_U3_OK ? "OK" : "FAIL");
        w_calls += e_calls; /* counted loose; verdicts above */
    }

    /* W4: random gate fuzz (shapes + bytes) */
    {
        unsigned long f_calls = 0, f_fail = 0;
        for (i = 0; i < 200000; i++) {
            int v;
            unsigned sh = h4_upto(5);
            unsigned l0l = 10, lxl = 2;
            int k;
            if (sh == 1) { l0l = 11; lxl = 3; }
            else if (sh == 2) { l0l = 13; lxl = 5; }
            else if (sh == 3) { l0l = h4_upto(16); lxl = h4_upto(8); }
            for (k = 0; k < 16; k++) h4_l0[k] = (uint8_t)h4_next64();
            h4_lanes.l[0].p = h4_l0; h4_lanes.l[0].len = l0l;
            h4_lanes.l[0].bitpos = 0;
            for (k = 1; k < 8; k++) {
                h4_lx[k][0] = (uint8_t)h4_next64();
                h4_lx[k][1] = (uint8_t)h4_next64();
                h4_lanes.l[k].p = h4_lx[k]; h4_lanes.l[k].len = lxl;
                h4_lanes.l[k].bitpos = 0;
                if (sh == 4 && h4_upto(8) == 0) {
                    h4_lanes.l[k].p = NULL; h4_lanes.l[k].len = 0;
                }
            }
            v = lz_u6v_q1_gate(&h4_lanes, h4_upto(2), h4_upto(2));
            f_calls++;
            if (v != LZ_U3_OK) f_fail++;
        }
        w_calls += f_calls;
        printf("W4 fuzz calls=%lu fail=%lu\n", f_calls, f_fail);
    }
    printf("W-TOTAL gate_calls=%lu\n", w_calls);

    /* ---- black-box: offset sweeps 0..31 x 256 over vendored frames ---- */
    {
        static uint8_t h4_fr[2][16384], h4_mut[16384], h4_out[1 << 20];
        static const char *h4_paths[2] = {
            "tests/unit/vectors/n004096.bin", "tests/unit/vectors/n001000.bin"
        };
        size_t h4_flen[2] = { 0, 0 };
        size_t dsz = lzmesh_decode_scratch_size();
        void *h4_ds = dsz ? malloc(dsz) : NULL;
        unsigned long muts = 0, acc = 0, ref = 0;
        int s;
        for (s = 0; s < 2; s++) {
            FILE *f = fopen(h4_paths[s], "rb");
            if (f) {
                h4_flen[s] = fread(h4_fr[s], 1, sizeof h4_fr[s], f);
                fclose(f);
            }
            printf("B seed%d len=%zu tag=%02x\n", s, h4_flen[s],
                   h4_flen[s] ? h4_fr[s][0] : 0);
        }
        for (s = 0; s < 2; s++) {
            size_t w = h4_flen[s], off;
            unsigned v;
            if (w == 0 || w > sizeof h4_mut) continue;
            for (off = 0; off < 32 && off < w; off++) {
                for (v = 0; v < 256; v++) {
                    size_t ds, cap, g;
                    memcpy(h4_mut, h4_fr[s], w);
                    h4_mut[off] = (uint8_t)v;
                    ds = lzmesh_decoded_size(h4_mut, w);
                    cap = (ds == 0) ? 64 : (ds > sizeof h4_out ? sizeof h4_out : ds);
                    g = lzmesh_decode(h4_out, cap, h4_mut, w,
                                      (muts & 1) ? h4_ds : NULL);
                    muts++;
                    if (g > 0) acc++; else ref++;
                }
            }
        }
        /* low-offset random mutants (1-3 bytes @ 0..16) */
        for (i = 0; i < black_n; i++) {
            size_t w, m, ds, cap, g;
            int k;
            s = (int)h4_upto(2);
            w = h4_flen[s];
            if (w < 17) continue;
            memcpy(h4_mut, h4_fr[s], w);
            m = 1 + h4_upto(3);
            for (k = 0; (unsigned)k < m; k++)
                h4_mut[h4_upto(17)] = (uint8_t)h4_next64();
            ds = lzmesh_decoded_size(h4_mut, w);
            cap = (ds == 0) ? 64 : (ds > sizeof h4_out ? sizeof h4_out : ds);
            g = lzmesh_decode(h4_out, cap, h4_mut, w, (i & 1) ? h4_ds : NULL);
            muts++;
            if (g > 0) acc++; else ref++;
        }
        free(h4_ds);
        printf("B-TOTAL mutants=%lu acc=%lu ref=%lu\n", muts, acc, ref);
    }
    printf("H4DONE\n");
    return 0;
}
