/* finalx.c — second-block forge sample, wide-minus content, non-LZMESH cross */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define ALG5 ((compression_algorithm)0xE05)
static uint32_t xs(uint32_t*s){uint32_t x=*s;x^=x<<13;x^=x>>17;x^=x<<5;*s=x;return x;}
static uint32_t r32(const uint8_t*p){return p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);}
static uint16_t r16(const uint8_t*p){return p[0]|(p[1]<<8);}
static void w32(uint8_t*p,uint32_t v){p[0]=v&0xff;p[1]=(v>>8)&0xff;p[2]=(v>>16)&0xff;p[3]=(v>>24)&0xff;}
static void gen_alpha(uint8_t*d,size_t n,int a,uint32_t s){uint32_t st=s;for(size_t i=0;i<n;i++){uint32_t v=xs(&st);d[i]=(a>=256)?(uint8_t)(v>>9):(uint8_t)((v>>7)%a);}}
static void gen_text(uint8_t*d,size_t n){static const char*s="The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs! ";size_t sl=strlen(s);for(size_t i=0;i<n;i++)d[i]=s[i%sl];}
int main(void){
    printf("# SECOND-BLOCK forge (extra, ALPHA16-256K blk1 ds)\n");
    {
        size_t sn=262144;uint8_t*src=malloc(sn);gen_alpha(src,sn,16,0x12345678u);
        size_t cap=sn+300000;uint8_t*enc=malloc(cap);size_t en=compression_encode_buffer(enc,cap,src,sn,NULL,ALG5);
        /* find blk1 offset: blk0 len = fo+10 */
        uint16_t fo0=r16(enc+7);size_t b1off=(size_t)fo0+10;
        uint32_t t1=r32(enc+b1off+1);
        printf("SETUP b1off=%zu tag=%02x ds1=%u\n",b1off,enc[b1off],t1);
        long ds[]={-2,-1,1,2};
        for(int i=0;i<4;i++){
            uint8_t*mut=malloc(en);memcpy(mut,enc,en);w32(mut+b1off+1,(uint32_t)((long)t1+ds[i]));
            size_t dc=sn+4096;uint8_t*dec=malloc(dc);
            size_t dr=compression_decode_buffer(dec,dc,mut,en,NULL,ALG5);
            size_t nc=0;if(dr>0){size_t cm=dr<sn?dr:sn;while(nc<cm&&dec[nc]==src[nc])nc++;}
            printf("BLK1 delta=%ld ret=%zu ncorr=%zu/%zu\n",ds[i],dr,nc,sn);
            free(dec);free(mut);
        }
        free(src);free(enc);
    }
    printf("# WIDE-MINUS content check RUN4K -10\n");
    {
        size_t sn=4096;uint8_t*src=malloc(sn);memset(src,'A',sn);
        size_t cap=sn+300000;uint8_t*enc=malloc(cap);size_t en=compression_encode_buffer(enc,cap,src,sn,NULL,ALG5);
        uint32_t t=r32(enc+1);
        uint8_t*mut=malloc(en);memcpy(mut,enc,en);w32(mut+1,t-10);
        size_t dc=sn+4096;uint8_t*dec=malloc(dc);
        size_t dr=compression_decode_buffer(dec,dc,mut,en,NULL,ALG5);
        size_t nc=0;if(dr>0){size_t cm=dr<sn?dr:sn;while(nc<cm&&dec[nc]==src[nc])nc++;}
        printf("RUN4K-10 ret=%zu ncorr=%zu/%zu (expect 4086/4086 correct prefix)\n",dr,nc,sn);
        free(src);free(enc);free(mut);free(dec);
    }
    printf("# NON-LZMESH cross (S4.7.b: LZFSE on ZLIB?)\n");
    {
        size_t sn=4096;uint8_t*src=malloc(sn);gen_text(src,sn);
        compression_algorithm A[]={(compression_algorithm)0x205,(compression_algorithm)0x801,(compression_algorithm)0x100,(compression_algorithm)0x306};
        const char*N[]={"ZLIB","LZFSE","LZ4","LZMA"};
        size_t cap=sn+100000;
        for(int i=0;i<4;i++){
            uint8_t*enc=malloc(cap);size_t en=compression_encode_buffer(enc,cap,src,sn,NULL,A[i]);
            if(!en){printf("X %s ENCFAIL\n",N[i]);free(enc);continue;}
            for(int j=0;j<4;j++){
                if(i==j)continue;
                size_t dc=1024*1024;uint8_t*dec=malloc(dc);memset(dec,0xEE,dc);
                size_t dr=compression_decode_buffer(dec,dc,enc,en,NULL,A[j]);
                size_t nc=0;if(dr>0&&dr<=dc){size_t cm=dr<sn?dr:sn;while(nc<cm&&dec[nc]==src[nc])nc++;}
                printf("X %s->%s en=%zu ret=%zu ncorr=%zu first8=",N[i],N[j],en,dr,nc);
                if(dr>0&&dr<=dc){for(size_t k=0;k<8&&k<dr;k++)printf("%02x%s",dec[k],(k+1==8||k+1==dr)?"":" ");}else printf("(none)");
                printf("\n");
                free(dec);
            }
            free(enc);
        }
        free(src);
    }
    return 0;
}
