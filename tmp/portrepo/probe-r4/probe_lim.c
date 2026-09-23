#include <stdio.h>
#include "lzmesh_enc.c"
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "rb");
    static uint8_t buf[70000];
    size_t n = fread(buf, 1, sizeof buf, f);
    fclose(f);
    uint32_t freq[256] = {0};
    uint8_t lens[256];
    size_t i; unsigned q, used=0;
    for (i=0;i<n;i++) freq[buf[i]]++;
    for (i=0;i<256;i++) if(freq[i]) used++;
    printf("n=%u used=%u\n", (unsigned)n, used);
    for (q=2;q<=10;q++) {
        unsigned r = lzmesh_pack1_solve(freq,256u,q,lens);
        printf("q%u: r=%u", q, r);
        if (r) { for(i=0;i<256;i++) if(lens[i]) printf(" %u:%u",(unsigned)i,lens[i]); }
        printf("\n");
    }
    return 0;
}
