/* survey.c — find content that yields multi-block LZMESH streams (own harness) */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define ALG5 ((compression_algorithm)0xE05)
static uint32_t xs(uint32_t *s){uint32_t x=*s;x^=x<<13;x^=x>>17;x^=x<<5;*s=x;return x;}
static uint16_t r16(const uint8_t*p){return p[0]|(p[1]<<8);}
static uint32_t r32(const uint8_t*p){return p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);}
static int walk(const uint8_t*s,size_t n,int*out_nb,uint64_t*out_sum,size_t*d0,int*t0){
    size_t pos=0;int nb=0;uint64_t sum=0;int first_tag=-1;size_t first_ds=0;
    while(1){
        if(pos>=n) return 1;
        uint8_t t=s[pos];
        if(t==0xFF){*out_nb=nb;*out_sum=sum;*d0=first_ds;*t0=first_tag;return (pos==n-1)?0:3;}
        if(t==0x00){if(pos+5>n)return 2;uint32_t ds=r32(s+pos+1);if(nb==0){first_tag=t;first_ds=ds;}nb++;sum+=ds;pos+=5+ds;}
        else if(t==0x01){if(pos+9>n)return 3;uint32_t ds=r32(s+pos+1);uint16_t fo=r16(s+pos+7);if(nb==0){first_tag=t;first_ds=ds;}nb++;sum+=ds;pos+=(size_t)fo+10;}
        else return 4;
        if(nb>5000)return 5; if(pos>n)return 6;
    }
}
static void gen_alpha(uint8_t*d,size_t n,int alpha,uint32_t seed){
    uint32_t st=seed;
    for(size_t i=0;i<n;i++){
        uint32_t v=xs(&st);
        if(alpha>=256) d[i]=(uint8_t)(v>>9);
        else d[i]=(uint8_t)((v>>7)%alpha);
    }
}
static void gen_mixed(uint8_t*d,size_t n){
    /* 32K TEXT + 32K RAND alternating */
    static const char*sent="The quick brown fox jumps over the lazy dog. Pack my box! ";
    size_t sl=strlen(sent); uint32_t st=0x9e3779b9u;
    for(size_t i=0;i<n;i++){
        size_t seg=(i/32768)%2;
        if(seg==0) d[i]=(uint8_t)sent[i%sl];
        else d[i]=(uint8_t)(xs(&st)>>9);
    }
}
int main(void){
    int alphas[]={2,4,8,16,32,64,128,256};
    size_t sizes[]={65536,262144,524288,1048576};
    printf("# alpha/size -> LZMESH blocks\n");
    for(size_t ai=0;ai<sizeof(alphas)/sizeof(alphas[0]);ai++){
        for(size_t zi=0;zi<sizeof(sizes)/sizeof(sizes[0]);zi++){
            int a=alphas[ai];size_t sn=sizes[zi];
            uint8_t*src=malloc(sn);uint8_t*enc=malloc(sn+300000);
            gen_alpha(src,sn,a,0x12345678u);
            size_t en=compression_encode_buffer(enc,sn+300000,src,sn,NULL,ALG5);
            int nb=-1,t0=-9;uint64_t sum=0;size_t d0=0;int wr=-1;
            if(en>0) wr=walk(enc,en,&nb,&sum,&d0,&t0);
            printf("SURV\talpha=%d\tsn=%zu\ten=%zu\tnb=%d\tsum=%llu\ttag0=%02x\tds0=%zu\twr=%d\n",
                a,sn,en,nb,(unsigned long long)sum,(t0<0?0xEE:t0),d0,wr);
            /* self check */
            if(en>0){
                uint8_t*dec=malloc(sn+64);
                size_t dr=compression_decode_buffer(dec,sn+64,enc,en,NULL,ALG5);
                int ok=(dr==sn&&!memcmp(dec,src,sn));
                if(!ok) printf("SURV-SELF-FAIL\talpha=%d sn=%zu dr=%zu ok=%d\n",a,sn,dr,ok);
                free(dec);
            }
            free(src);free(enc);
        }
    }
    /* mixed */
    for(size_t zi=0;zi<sizeof(sizes)/sizeof(sizes[0]);zi++){
        size_t sn=sizes[zi];
        uint8_t*src=malloc(sn);uint8_t*enc=malloc(sn+300000);
        gen_mixed(src,sn);
        size_t en=compression_encode_buffer(enc,sn+300000,src,sn,NULL,ALG5);
        int nb=-1,t0=-9;uint64_t sum=0;size_t d0=0;int wr=-1;
        if(en>0) wr=walk(enc,en,&nb,&sum,&d0,&t0);
        printf("SURV\tMIXED\tsn=%zu\ten=%zu\tnb=%d\tsum=%llu\ttag0=%02x\tds0=%zu\twr=%d\n",
            sn,en,nb,(unsigned long long)sum,(t0<0?0xEE:t0),d0,wr);
        free(src);free(enc);
    }
    return 0;
}
