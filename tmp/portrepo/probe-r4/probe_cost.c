#include <stdio.h>
#include "lzmesh_enc.c"
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "rb");
    static uint8_t buf[70000];
    size_t n = fread(buf, 1, sizeof buf, f);
    fclose(f);
    uint32_t freq[256] = {0};
    uint8_t lens[256];
    size_t i; unsigned q;
    for (i=0;i<n;i++) freq[buf[i]]++;
    for (q=2;q<=10;q++) {
        unsigned r = lzmesh_pack1_solve(freq,256u,q,lens);
        if (!r) { printf("q%u: FAIL\n",q); continue; }
        { uint64_t data=0; unsigned mx=0, j, seen[11]={0}, nd=0;
          for (i=0;i<256;i++) if(lens[i]) { data+=(uint64_t)freq[i]*lens[i]; if(lens[i]>mx)mx=lens[i]; }
          for (i=0;i<256;i++) if(lens[i]&&!seen[lens[i]]) { seen[lens[i]]=1; nd++; }
          /* table est: 65 + meta-cost via port meta solve at w23(11,5) */
          uint32_t mf[11]={0}; uint8_t ml[11]; uint64_t mc=0;
          /* vals = lens of used groups; approx: count lens values over nonzero syms only? NO - need groups. Use full: */
          for (j=0;j<32;j++) { unsigned g=0,k; for(k=0;k<8;k++) if(lens[j*8+k]) g=1; if(g) for(k=0;k<8;k++) mf[lens[j*8+k]]++; }
          if (lzmesh_pack1_lengths(mf,11u,5u,ml)) { for(j=0;j<11;j++) mc+=(uint64_t)mf[j]*ml[j]; }
          printf("q%u: data=%llu maxlen=%u distinct=%u metabits=%llu est65=%llu\n",q,(unsigned long long)data,mx,nd,(unsigned long long)mc,(unsigned long long)(data+65+mc));
          (void)j;
        }
    }
    return 0;
}
