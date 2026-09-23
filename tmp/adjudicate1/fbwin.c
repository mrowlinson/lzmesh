#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint32_t u32le(uint8_t*p){return p[0]|p[1]<<8|p[2]<<16|p[3]<<24;}
static uint16_t u16le(uint8_t*p){return p[0]|p[1]<<8;}
int main(void){
    /* mixed: text head 500B + rand tail; sweep n for kept-multis with small delta */
    for(size_t n=1000;n<300000;){
        uint8_t *in=malloc(n),*enc=malloc(n+100000);
        uint64_t rng=n*2654435761ULL+11;
        #define RND (rng^=rng<<13,rng^=rng>>7,rng^=rng<<17,(uint8_t)rng)
        const char *w="the quick brown fox jumps over lazy dog. ";
        size_t wl=strlen(w);
        for(size_t i=0;i<500&&i<n;i++) in[i]=w[i%wl];
        for(size_t i=500;i<n;i++) in[i]=RND;
        size_t e=compression_encode_buffer(enc,n+100000,in,n,NULL,(compression_algorithm)0xE05);
        size_t pos=0,blsum=0;int nb=0,nraw=0;
        while(pos<e){uint8_t t=enc[pos];if(t==0xFF)break;
            else if(t==0x00){uint32_t ds=u32le(enc+pos+1);blsum+=5+ds;pos+=5+ds;nb++;nraw++;}
            else if(t==0x01){uint16_t fo=u16le(enc+pos+7);blsum+=fo+10;pos+=fo+10;nb++;}
            else break;}
        long delta=(long)blsum-(long)n;
        if(nb>1) printf("n=%zu e=%zu nb=%d nraw=%d blsum=%zu delta=%ld\n",n,e,nb,nraw,blsum,delta);
        free(in);free(enc);
        n += (n<20000?500:(n<100000?2000:5000));
    }
    return 0;
}
