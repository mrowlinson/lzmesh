#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){
    size_t n=(size_t)atoll(argv[1]); const char *corpus=argv[2];
    static uint8_t in[1<<20], enc[1<<20], dec[1<<20], scr[65536];
    if(!strcmp(corpus,"A")) memset(in,'A',n);
    else { uint64_t rng=1; for(size_t i=0;i<n;i++){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;in[i]=(uint8_t)(rng%4+0x40);} }
    size_t e=compression_encode_buffer(enc,sizeof enc,in,n,NULL,(compression_algorithm)0xE05);
    fprintf(stderr,"enc=%zu\n",e);
    memset(scr,0xCC,sizeof scr);
    memset(dec,0xDD,sizeof dec);
    size_t d=compression_decode_buffer(dec,sizeof dec,enc,e,scr,(compression_algorithm)0xE05);
    fprintf(stderr,"dec=%zu match=%d\n",d,memcmp(in,dec,n)==0);
    return 0;
}
