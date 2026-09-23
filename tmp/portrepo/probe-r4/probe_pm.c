#include <stdio.h>
#include "lzmesh_enc.c"
int main(void) {
    /* m30-E freqs */
    uint32_t f[256] = {0};
    uint8_t lens[256];
    unsigned q;
    f[65]=300; f[66]=12; f[88]=1; f[89]=1; f[90]=1;
    printf("w23(256,10)=%u\n", lzmesh_pack1_w23(256u,10u));
    for (q=3;q<=6;q++) {
        unsigned r = lzmesh_pack1_solve(f,256u,q,lens);
        printf("solve(%u)=%u",q,r);
        if (r) printf(" A=%u B=%u X=%u Y=%u Z=%u",lens[65],lens[66],lens[88],lens[89],lens[90]);
        printf("\n");
    }
    /* textlike freqs from text1k.bin */
    { FILE *fp=fopen("../../encbatt/text1k.bin","rb");
      static uint8_t buf[2000]; size_t n=fread(buf,1,sizeof buf,fp); fclose(fp);
      size_t i; uint32_t g[256]={0};
      for(i=0;i<n;i++) g[buf[i]]++;
      printf("text freqs:"); for(i=0;i<256;i++) if(g[i]) printf(" %u:%u",(unsigned)i,g[i]); printf("\n");
      for (q=3;q<=6;q++) {
        unsigned r=lzmesh_pack1_solve(g,256u,q,lens);
        printf("tsolve(%u)=%u",q,r);
        if(r){for(i=0;i<256;i++) if(lens[i]) printf(" %u:%u",(unsigned)i,lens[i]);}
        printf("\n");
      }
    }
    return 0;
}
