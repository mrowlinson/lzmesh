#include <stdio.h>
#include "lzmesh_enc.c"
/* print per-q: data maxlen distinct verdict; then meta per-qm. argv1=input */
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
        if (!r) { printf("M q%u FAIL\n",q); continue; }
        { uint64_t data=0; unsigned mx=0, seen[11]={0}, nd=0;
          for (i=0;i<256;i++) if(lens[i]) { data+=(uint64_t)freq[i]*lens[i]; if(lens[i]>mx)mx=lens[i]; if(!seen[lens[i]]){seen[lens[i]]=1;nd++;} }
          printf("M q%u data=%llu maxlen=%u distinct=%u\n",q,(unsigned long long)data,mx,nd);
        }
    }
    return 0;
}
