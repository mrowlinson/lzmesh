/* hunthuff.c — find smallest input producing a HUFFMAN (mode 2) substream. */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint16_t rd16(const uint8_t *p){return p[0]|(p[1]<<8);}
static uint32_t rd32(const uint8_t *p){return p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);}
static int has_huff(const uint8_t *s,size_t n,char *out,size_t oc){
    size_t pos=0; int found=0; out[0]=0;
    while(pos<n){
        uint8_t tag=s[pos];
        if(tag==0xFF)break;
        else if(tag==0x00){uint32_t ds=rd32(s+pos+1);pos+=5+ds;}
        else if(tag==0x01){
            uint16_t fto=rd16(s+pos+7);
            const uint8_t *f=s+pos+fto;
            uint16_t fl=rd16(f);
            int m0=fl&7,m1=(fl>>3)&7,m2=(fl>>6)&7,m3=(fl>>9)&7;
            char b[16];snprintf(b,sizeof b,"%d%d%d%d ",m0,m1,m2,m3);
            strncat(out,b,oc-strlen(out)-1);
            if(m0==2||m1==2||m2==2||m3==2)found=1;
            pos+=fto+10;
        } else break;
    }
    return found;
}
int main(void){
    uint8_t *in=malloc(2<<20),*enc=malloc((2<<20)+65536);
    char modes[256];
    srand(1234);
    /* text scales */
    const char *t="The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs. ";
    size_t tl=strlen(t);
    for(size_t n=1000;n<=1000000;n*=2){
        for(size_t i=0;i<n;i++)in[i]=t[i%tl];
        size_t e=compression_encode_buffer(enc,(2<<20)+65536,in,n,NULL,COMPRESSION_LZMESH);
        int h=e?has_huff(enc,e,modes,sizeof modes):-1;
        printf("text n=%zu e=%zu huff=%d modes=%s\n",n,e,h,modes);
        if(h==1&&n<=20000)break;
    }
    /* random alphabets */
    for(int a=16;a<=256;a*=2)for(size_t n=5000;n<=200000;n*=4){
        for(size_t i=0;i<n;i++)in[i]=rand()%a;
        size_t e=compression_encode_buffer(enc,(2<<20)+65536,in,n,NULL,COMPRESSION_LZMESH);
        int h=e?has_huff(enc,e,modes,sizeof modes):-1;
        printf("rnd a=%d n=%zu e=%zu huff=%d modes=%s\n",a,n,e,h,modes);
    }
    free(in);free(enc);
    return 0;
}
