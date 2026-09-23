#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint64_t rng;
static uint64_t rnd(void){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}
int main(int argc,char**argv){
    int level=atoi(argv[1]); size_t D=(size_t)atoll(argv[2]), L=(size_t)atoll(argv[3]);
    size_t P=8192; /* 4k text + 4k rand */
    size_t n=P+L;
    uint8_t *in=malloc(n),*in2=malloc(n),*enc=malloc(n+100000);
    const char *w="the quick brown fox jumps over lazy dog. ";
    size_t wl=strlen(w);
    rng=0xC0A1+level;
    for(size_t i=0;i<4096;i++) in[i]=w[i%wl];
    for(size_t i=4096;i<P;i++) in[i]=(uint8_t)rnd();
    memcpy(in+P,in+P-D,L); /* planted copy at distance D */
    size_t e=compression_encode_buffer(enc,n+100000,in,n,NULL,(compression_algorithm)(0xE00|level));
    /* baseline: suffix re-randomized */
    memcpy(in2,in,n);
    for(size_t i=0;i<L;i++) in2[P+i]=(uint8_t)(rnd()^0xA5);
    size_t e2=compression_encode_buffer(enc,n+100000,in2,n,NULL,(compression_algorithm)(0xE00|level));
    printf("plantmix D=%zu L=%zu e_copy=%zu e_nocopy=%zu gain=%zd\n",D,L,e,e2,(ssize_t)e2-(ssize_t)e);
    return 0;
}
