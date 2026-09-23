/* sweep.c — delta sweep + tail dumps for forged decoded_size anomaly */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define ALG5 ((compression_algorithm)0xE05)
static uint32_t xs(uint32_t*s){uint32_t x=*s;x^=x<<13;x^=x>>17;x^=x<<5;*s=x;return x;}
static uint32_t r32(const uint8_t*p){return p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);}
static void w32(uint8_t*p,uint32_t v){p[0]=v&0xff;p[1]=(v>>8)&0xff;p[2]=(v>>16)&0xff;p[3]=(v>>24)&0xff;}
static void gen_alpha(uint8_t*d,size_t n,int alpha,uint32_t seed){uint32_t st=seed;for(size_t i=0;i<n;i++){uint32_t v=xs(&st);d[i]=(alpha>=256)?(uint8_t)(v>>9):(uint8_t)((v>>7)%alpha);}}
static void gen_mixed(uint8_t*d,size_t n){static const char*st_="The quick brown fox jumps over the lazy dog. Pack my box! ";size_t sl=strlen(st_);uint32_t s2=0x9e3779b9u;for(size_t i=0;i<n;i++){size_t seg=(i/32768)%2;if(seg==0)d[i]=(uint8_t)st_[i%sl];else d[i]=(uint8_t)(xs(&s2)>>9);}}
static void test_stream(const char*label,uint8_t*src,size_t sn,long* deltas,int nd){
    size_t enc_cap=sn+300000;uint8_t*enc=malloc(enc_cap);
    size_t en=compression_encode_buffer(enc,enc_cap,src,sn,NULL,ALG5);
    if(!en){printf("SW-SETUP %s ENCFAIL\n",label);free(enc);return;}
    uint32_t t=r32(enc+1);
    printf("SW-SETUP %s sn=%zu en=%zu tag0=%02x ds0=%u\n",label,sn,en,enc[0],t);
    /* dump first block header/footer for context */
    if(enc[0]==0x01&&en>=9){
        uint16_t bo=enc[5]|(enc[6]<<8),fo=enc[7]|(enc[8]<<8);
        printf("SW-HDR %s bo=%u fo=%u blklen=%u",label,bo,fo,fo+10);
        if((size_t)fo+10<=en){
            uint8_t*f=enc+fo;
            uint16_t fl=f[0]|(f[1]<<8),tc=f[2]|(f[3]<<8),lc=f[4]|(f[5]<<8),lic=f[6]|(f[7]<<8),dc=f[8]|(f[9]<<8);
            printf(" flags=0x%04x tc=%u lc=%u lic=%u dc=%u",fl,tc,lc,lic,dc);
        }
        printf("\n");
    }
    for(int i=0;i<nd;i++){
        long d=deltas[i];
        long fv=(long)t+d;
        if(fv<0||fv>0xFFFFFFFFL){printf("SW %s delta=%ld SKIP OOR\n",label,d);continue;}
        uint32_t forged=(uint32_t)fv;
        uint8_t*mut=malloc(en);memcpy(mut,enc,en);w32(mut+1,forged);
        size_t cap=sn+4096+64;if(cap<1024*1024)cap=1024*1024;
        /* for plus deltas need cap>=sn+d to observe true ret */
        if((long)cap<(long)sn+d)cap=sn+d+64;
        uint8_t*dec=malloc(cap);memset(dec,0xEE,cap);
        size_t dr=compression_decode_buffer(dec,cap,mut,en,NULL,ALG5);
        size_t ncorr=0;
        if(dr>0&&dr<=cap){size_t cm=dr<sn?dr:sn;while(ncorr<cm&&dec[ncorr]==src[ncorr])ncorr++;}
        printf("SW %s delta=%ld forged=%u ret=%zu cap=%zu ncorr=%zu/%zu",label,d,forged,dr,cap,ncorr,sn);
        if(dr>0&&dr<=cap&&dr>16){
            /* tail 16 of output */
            printf(" tail16=");
            for(size_t k=(dr>=16?dr-16:0);k<dr;k++)printf("%02x%s",dec[k],(k+1==dr)?"":" ");
            /* if plus: extra bytes beyond sn */
            if((long)dr>(long)sn){
                printf(" extra%d=", (int)(dr-sn));
                for(size_t k=sn;k<dr;k++)printf("%02x%s",dec[k],(k+1==dr)?"":" ");
            }
        }
        printf("\n");
        free(dec);free(mut);
    }
    free(enc);
}
int main(void){
    long deltas[]={-1000,-100,-10,-5,-4,-3,-2,-1,1,2,3,4,5,10,100,1000};
    int nd=sizeof(deltas)/sizeof(deltas[0]);
    /* A: ALPHA16 256K comp-first uniform */
    {size_t sn=262144;uint8_t*src=malloc(sn);gen_alpha(src,sn,16,0x12345678u);test_stream("ALPHA16-256K",src,sn,deltas,nd);free(src);}
    /* B: MIXED 256K comp-first mixed */
    {size_t sn=262144;uint8_t*src=malloc(sn);gen_mixed(src,sn);test_stream("MIXED-256K",src,sn,deltas,nd);free(src);}
    /* C: MIXED small single-block? 8K */
    {size_t sn=8192;uint8_t*src=malloc(sn);gen_mixed(src,sn);test_stream("MIXED-8K",src,sn,deltas,nd);free(src);}
    /* D: ALPHA16 small single-block 8K */
    {size_t sn=8192;uint8_t*src=malloc(sn);gen_alpha(src,sn,16,0x12345678u);test_stream("ALPHA16-8K",src,sn,deltas,nd);free(src);}
    return 0;
}
