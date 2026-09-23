#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint32_t xs(uint32_t*s){uint32_t x=*s;x^=x<<13;x^=x>>17;x^=x<<5;*s=x;return x;}
int main(void){
    struct{const char*n;int k;}cs[]={{"RUN4K",0},{"TEXT4K",1},{"RAND4K",2},{"ALPHA16-256K",3},{"TEXT256K",4}};
    for(int ci=0;ci<5;ci++){
        size_t sn=(ci>=3)?262144:4096;uint8_t*src=malloc(sn);
        if(cs[ci].k==0)memset(src,'A',sn);
        else if(cs[ci].k==1||cs[ci].k==4){static const char*s="The quick brown fox jumps over the lazy dog. Pack my box! ";size_t sl=strlen(s);for(size_t i=0;i<sn;i++)src[i]=s[i%sl];}
        else if(cs[ci].k==2){uint32_t st=0x12345678u;for(size_t i=0;i<sn;i++)src[i]=(uint8_t)(xs(&st)>>9);}
        else{uint32_t st=0x12345678u;for(size_t i=0;i<sn;i++)src[i]=(uint8_t)((xs(&st)>>7)%16);}
        size_t cap=sn+300000;uint8_t*z=malloc(cap);size_t zen=compression_encode_buffer(z,cap,src,sn,NULL,(compression_algorithm)0x205);
        size_t dc=4*1024*1024;uint8_t*dec=malloc(dc);
        size_t drf=compression_decode_buffer(dec,dc,z,zen,NULL,(compression_algorithm)0x801);
        size_t dr4=compression_decode_buffer(dec,dc,z,zen,NULL,(compression_algorithm)0x100);
        size_t drm=compression_decode_buffer(dec,dc,z,zen,NULL,(compression_algorithm)0x306);
        printf("ZLIB(%s en=%zu)-> LZFSE=%zu LZ4=%zu LZMA=%zu first4=%02x%02x%02x%02x\n",cs[ci].n,zen,drf,dr4,drm,z[0],z[1],z[2],z[3]);
        free(src);free(z);free(dec);
    }
    return 0;
}
