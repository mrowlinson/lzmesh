/* firstblock.c — probe control of first-block type in multi-block streams */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define ALG5 ((compression_algorithm)0xE05)
static uint32_t xs(uint32_t*s){uint32_t x=*s;x^=x<<13;x^=x>>17;x^=x<<5;*s=x;return x;}
static uint16_t r16(const uint8_t*p){return p[0]|(p[1]<<8);}
static uint32_t r32(const uint8_t*p){return p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);}
static void walkdump(const uint8_t*s,size_t n){
    size_t pos=0;int nb=0;uint64_t sum=0;
    while(1){
        if(pos>=n){printf("  walk: truncated\n");return;}
        uint8_t t=s[pos];
        if(t==0xFF){printf("  walk: nb=%d sum=%llu endpos=%zu total=%zu %s\n",nb,(unsigned long long)sum,pos,n,(pos==n-1)?"OK":"TRAILING");return;}
        if(t==0x00){uint32_t ds=r32(s+pos+1);printf("  blk%d raw ds=%u off=%zu len=%zu\n",nb,ds,pos,(size_t)5+ds);nb++;sum+=ds;pos+=5+ds;}
        else if(t==0x01){uint32_t ds=r32(s+pos+1);uint16_t bo=r16(s+pos+5),fo=r16(s+pos+7);printf("  blk%d comp ds=%u bo=%u fo=%u off=%zu len=%zu\n",nb,ds,bo,fo,pos,(size_t)fo+10);nb++;sum+=ds;pos+=(size_t)fo+10;}
        else{printf("  walk: bad tag %02x at %zu\n",t,pos);return;}
        if(nb>40){printf("  ... truncated\n");return;}
    }
}
static void gen_alpha(uint8_t*d,size_t n,int alpha,uint32_t seed){uint32_t st=seed;for(size_t i=0;i<n;i++){uint32_t v=xs(&st);d[i]=(alpha>=256)?(uint8_t)(v>>9):(uint8_t)((v>>7)%alpha);}}
int main(void){
    /* Case F1: 64K RAND256 head + 256K alpha16 tail */
    {
        size_t sn=320*1024;uint8_t*src=malloc(sn);uint8_t*enc=malloc(sn+300000);
        gen_alpha(src,64*1024,256,0x1111u);gen_alpha(src+64*1024,256*1024,16,0x2222u);
        size_t en=compression_encode_buffer(enc,sn+300000,src,sn,NULL,ALG5);
        printf("F1 RAND64K+ALPHA16-256K sn=%zu en=%zu\n",sn,en);if(en)walkdump(enc,en);
        free(src);free(enc);
    }
    /* Case F2: 256K alpha16 head + 64K RAND256 tail */
    {
        size_t sn=320*1024;uint8_t*src=malloc(sn);uint8_t*enc=malloc(sn+300000);
        gen_alpha(src,256*1024,16,0x2222u);gen_alpha(src+256*1024,64*1024,256,0x1111u);
        size_t en=compression_encode_buffer(enc,sn+300000,src,sn,NULL,ALG5);
        printf("F2 ALPHA16-256K+RAND64K sn=%zu en=%zu\n",sn,en);if(en)walkdump(enc,en);
        free(src);free(enc);
    }
    /* Case F3: pure alpha16 256K (baseline multi comp-first) */
    {
        size_t sn=256*1024;uint8_t*src=malloc(sn);uint8_t*enc=malloc(sn+300000);
        gen_alpha(src,sn,16,0x2222u);
        size_t en=compression_encode_buffer(enc,sn+300000,src,sn,NULL,ALG5);
        printf("F3 ALPHA16-256K sn=%zu en=%zu\n",sn,en);if(en)walkdump(enc,en);
        free(src);free(enc);
    }
    /* Case F4: TEXT 4K + RAND256 256K (small comp head, big rand tail) */
    {
        size_t sn=260*1024;uint8_t*src=malloc(sn);uint8_t*enc=malloc(sn+300000);
        static const char*sent="The quick brown fox jumps over the lazy dog. ";
        size_t sl=strlen(sent);for(size_t i=0;i<4096;i++)src[i]=sent[i%sl];
        gen_alpha(src+4096,sn-4096,256,0x3333u);
        size_t en=compression_encode_buffer(enc,sn+300000,src,sn,NULL,ALG5);
        printf("F4 TEXT4K+RAND256K sn=%zu en=%zu\n",sn,en);if(en)walkdump(enc,en);
        free(src);free(enc);
    }
    return 0;
}
