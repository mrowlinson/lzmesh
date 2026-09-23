/* FLUSH7 2-vector gate smoke (minted in-harness, wall-compliant).
 * V1 R10R1-analog (B1-side, FLUSH6 head-hex): must ACCEPT (LZ_U3_OK).
 * V2 REV-8-analog (Q1 N-kill, s01-signature L0[4..6] intact): must REFUSE.
 * Calls static gates directly via #include (gate-level, not full decode).
 */
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#include "lzmesh_dec.c"

int main(void) {
    int rc = 0;
    /* V1: B1 R10R1-analog. ds=31 bo=fo=15 modes=0x40 cnt3=0 tok=0xca L=0.
     * Old path: tok arms, L=0 outside [27,28] -> FAIL. New: modes lane
     * (0x40>>6)&7==1 nonzero -> SKIP -> OK. */
    {
        uint8_t blk[32];
        uint16_t cnt[4];
        uint32_t i;
        int r;
        for (i = 0; i < (uint32_t)sizeof blk; i++) {
            blk[i] = (uint8_t)0;
        }
        blk[9] = (uint8_t)0x00;
        blk[10] = (uint8_t)0xca;
        blk[11] = (uint8_t)0x00;
        blk[12] = (uint8_t)0x07;
        blk[13] = (uint8_t)0x86;
        blk[14] = (uint8_t)0x0b;
        cnt[0] = (uint16_t)2;
        cnt[1] = (uint16_t)1;
        cnt[2] = (uint16_t)3;
        cnt[3] = (uint16_t)0;
        r = lz_u6v_b1_gate((uint32_t)31, blk, (uint32_t)15, (uint32_t)15,
                           (uint32_t)0x0040, cnt, 1);
        printf("V1 R10R1-analog B1: %s (ret=%d)\n",
               r == LZ_U3_OK ? "ACCEPT" : "REFUSE", r);
        if (r != LZ_U3_OK) {
            rc = 1;
        }
    }
    /* V2: Q1 REV-8 N-kill analog. 51B lanes, s01 L0 (b4=02 even-nonzero,
     * b5=00, b6=10 pow2, b8=02 T=0-lo-set), all heads tag-00 (N=0 vs 1).
     * Pre-gate arms (signature intact), A1 exactly-N -> FAIL. */
    {
        struct lz_u3_lanes lanes;
        uint8_t l0[10] = { (uint8_t)0x09, (uint8_t)0x00, (uint8_t)0x00,
            (uint8_t)0x00, (uint8_t)0x02, (uint8_t)0x00, (uint8_t)0x10,
            (uint8_t)0x00, (uint8_t)0x02, (uint8_t)0x00 };
        uint8_t h1[2] = { (uint8_t)0x00, (uint8_t)0x00 };
        uint8_t h2[2] = { (uint8_t)0x00, (uint8_t)0x00 };
        uint8_t h3[2] = { (uint8_t)0x00, (uint8_t)0x00 };
        uint8_t h4[2] = { (uint8_t)0x00, (uint8_t)0x00 };
        uint8_t h5[2] = { (uint8_t)0x00, (uint8_t)0x00 };
        uint8_t h6[2] = { (uint8_t)0x00, (uint8_t)0x00 };
        uint8_t h7[2] = { (uint8_t)0x00, (uint8_t)0x00 };
        int r;
        memset(&lanes, 0, sizeof lanes);
        lanes.l[0].p = l0;
        lanes.l[0].len = (uint32_t)10;
        lanes.l[1].p = h1;
        lanes.l[1].len = (uint32_t)2;
        lanes.l[2].p = h2;
        lanes.l[2].len = (uint32_t)2;
        lanes.l[3].p = h3;
        lanes.l[3].len = (uint32_t)2;
        lanes.l[4].p = h4;
        lanes.l[4].len = (uint32_t)2;
        lanes.l[5].p = h5;
        lanes.l[5].len = (uint32_t)2;
        lanes.l[6].p = h6;
        lanes.l[6].len = (uint32_t)2;
        lanes.l[7].p = h7;
        lanes.l[7].len = (uint32_t)2;
        r = lz_u6v_q1_gate(&lanes, (uint32_t)0, 1);
        printf("V2 REV8-Nkill-analog Q1: %s (ret=%d)\n",
               r == LZ_U3_OK ? "ACCEPT" : "REFUSE", r);
        if (r == LZ_U3_OK) {
            rc = 1;
        }
    }
    if (rc == 0) {
        printf("SMOKE PASS\n");
    } else {
        printf("SMOKE FAIL\n");
    }
    return rc;
}
