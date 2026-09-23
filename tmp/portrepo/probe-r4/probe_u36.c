#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "lzmesh_enc.c"
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "rb");
    static uint8_t buf[70000];
    size_t n = fread(buf, 1, sizeof buf, f);
    fclose(f);
    uint8_t lens[256], mlens[11], vals[256];
    uint16_t codes[256], mcodes[11];
    uint8_t idxbuf[24], lenb5[5];
    unsigned bitc[8], laneb[8], used, idxsz;
    uint64_t ctot;
    uint32_t lenB, lenC, modes, bo, fo;
    printf("n=%zu is_run=%d\n", n, lzmesh_u9_is_run(buf, n));
    printf("u36_want=%d\n", lzmesh_u36_want(buf, n, 0));
    if (!lzmesh_u35_lengths(buf, n, lens, codes, mlens, mcodes, vals, &used, bitc, &ctot, LZMESH_U36_NCAP)) { printf("LENGTHS-FAIL\n"); return 0; }
    printf("lengths ok used=%u ctot=%llu\n", used, (unsigned long long)ctot);
    { unsigned fi; for (fi=0;fi<256;fi++) if (lens[fi]) printf(" L sym=%u len=%u", fi, lens[fi]); printf("\n"); }
    { unsigned fi; printf("MLENS:"); for (fi=0;fi<11;fi++) printf(" %u", mlens[fi]); printf("\n"); }
    { unsigned k; for (k=0;k<8;k++) printf(" lane%u bits=%u", k, bitc[k]); printf("\n"); }
    if (!lzmesh_u35_layout(n, bitc, &lenB, &lenC, &modes, &bo, &fo, laneb, idxbuf, 24, lenb5, &idxsz, 1)) {
        printf("LAYOUT-FAIL\n");
        unsigned k; for (k=0;k<8;k++) { unsigned c=bitc[k],L=(c+7)/8,m=c&7,kk=(8-m)&7;
            printf(" lane%u L=%u kk=%u kr=%d pad=%u btab=%u\n",k,L,kk,lzmesh_u4_k_in_range(kk),lzmesh_pack1_pad0(0u,k),lzmesh_pack1_btab(L,kk)); }
        printf("tot vs 8n: %llu vs %llu\n",(unsigned long long)ctot,(unsigned long long)8*n);
        return 0;
    }
    printf("layout ok modes=%04x bo=%u fo=%u lenB=%u lenC=%u idxsz=%u\n", modes, bo, fo, lenB, lenC, idxsz);
    printf("comp_keep=%d\n", lzmesh_u7_comp_keep((uint32_t)n, fo, (size_t)fo+10u, n, (uint32_t)n, bo, (uint32_t)n, 1));
    return 0;
}
