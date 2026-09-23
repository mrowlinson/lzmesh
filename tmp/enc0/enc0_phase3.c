/* enc0_phase3.c — NULL-ample crash test + header-stage ladder 7..20 + 2nd-block dump */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <sys/wait.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
#define ALG_E00 ((compression_algorithm)0xE00)
static uint64_t rs; static uint64_t xs(void){uint64_t x=rs;x^=x>>12;x^=x<<25;x^=x>>27;rs=x;return x*0x2545F4914F6CDD1DULL;}
static void fr(uint64_t s){rs=s;}
static void fill_alpha(uint8_t*b,size_t n,int a,uint64_t s){fr(s);for(size_t i=0;i<n;i++)b[i]=(uint8_t)(xs()%(uint64_t)a);}
static void fill_text(uint8_t*b,size_t n,uint64_t s){
    static const char*W[]={"the ","quick ","brown ","fox ","jumps ","over ","lazy ","dog ","lorem ","ipsum ","dolor ","sit ","amet ","mesh ","block ","huffman ","lazy ","parse "};
    int nw=sizeof(W)/sizeof(W[0]);fr(s);size_t o=0;
    while(o<n){const char*w=W[xs()%(uint64_t)nw];size_t wl=strlen(w);
        if((xs()%17)==0){size_t nb=1+xs()%8;for(size_t k=0;k<nb&&o<n;k++,o++)b[o]=(uint8_t)(xs()&0xFF);}
        else{for(size_t k=0;k<wl&&o<n;k++,o++)b[o]=(uint8_t)w[k];}}}
static size_t ample_size(size_t n){return n+65536+16;}
static void null_fork(const char*lab,uint8_t*d,size_t c,const uint8_t*s,size_t sl,compression_algorithm a){
    int p[2];pipe(p);pid_t pid=fork();
    if(pid==0){close(p[0]);size_t r=compression_encode_buffer(d,c,s,sl,NULL,a);ssize_t w=write(p[1],&r,sizeof r);(void)w;close(p[1]);_exit(0);}
    close(p[1]);size_t r=0;int got=(read(p[0],&r,sizeof r)==(ssize_t)sizeof r);close(p[0]);int st=0;waitpid(pid,&st,0);
    if(WIFEXITED(st)&&WEXITSTATUS(st)==0&&got)printf("NULL3 %s ret=%zu crash=0\n",lab,r);
    else if(WIFSIGNALED(st))printf("NULL3 %s crash=1 sig=%d\n",lab,WTERMSIG(st));
    else printf("NULL3 %s crash=1 st=%d got=%d\n",lab,st,got);
    fflush(stdout);
}
int main(void){
    printf("phase3 start\n");
    static uint8_t tiny[256];memset(tiny,'X',256);
    static uint8_t r100[100];fill_alpha(r100,100,256,0xDEAD2ULL);
    /* NULL-ample: cap >= needed, non-empty, NULL dst -> crash or 0? */
    null_fork("E05/dstNULL-cap1000-src100rand",NULL,1000,r100,100,COMPRESSION_LZMESH);
    null_fork("E05/dstNULL-cap106-src100rand",NULL,106,r100,100,COMPRESSION_LZMESH);
    null_fork("E05/dstNULL-cap105-src100rand",NULL,105,r100,100,COMPRESSION_LZMESH);
    null_fork("E00/dstNULL-cap1000-src100rand",NULL,1000,r100,100,ALG_E00);
    null_fork("E05/dstNULL-cap7-src1byte",NULL,7,tiny,1,COMPRESSION_LZMESH);
    null_fork("E05/dstNULL-cap6-src1byte",NULL,6,tiny,1,COMPRESSION_LZMESH);
    /* header-stage ladder 7..20 for text300k E05 first block + E00 */
    size_t nT=300000;uint8_t*bT=malloc(nT);fill_text(bT,nT,0xC0FFEE1ULL);
    for(int ai=0;ai<2;ai++){
        compression_algorithm alg=ai==0?COMPRESSION_LZMESH:ALG_E00;const char*an=ai==0?"E05":"E00";
        size_t asz=ample_size(nT);uint8_t*ample=malloc(asz);
        size_t need=compression_encode_buffer(ample,asz,bT,nT,NULL,alg);
        printf("HDR c=text300k a=%s need=%zu ample0_20:",an,need);
        for(int i=0;i<20;i++)printf(" %02x",ample[i]);printf("\n");
        for(size_t cap=7;cap<=20;cap++){
            uint8_t*dst=malloc(asz);memset(dst,0xA5,asz);
            size_t ret=compression_encode_buffer(dst,cap,bT,nT,NULL,alg);
            size_t ext=0;for(size_t i=0;i<cap;i++)if(dst[i]!=0xA5)ext=i+1;
            printf("HDR a=%s cap=%zu ret=%zu ext=%zu dst:",an,cap,ret,ext);
            for(size_t i=0;i<cap;i++)printf(" %02x",dst[i]);
            printf("\n");free(dst);
        }
        free(ample);
    }
    /* incompressible 20k second-block dump at cap=need-2 */
    {
        size_t nR=20000;uint8_t*bR=malloc(nR);fill_alpha(bR,nR,256,0xDEAD1ULL);
        size_t asz=ample_size(nR);uint8_t*ample=malloc(asz);
        size_t need=compression_encode_buffer(ample,asz,bR,nR,NULL,COMPRESSION_LZMESH);
        printf("RAW20K need=%zu ample0_9:",need);for(int i=0;i<9;i++)printf(" %02x",ample[i]);printf("\n");
        size_t cap=need-2;uint8_t*dst=malloc(asz);memset(dst,0xA5,asz);
        size_t ret=compression_encode_buffer(dst,cap,bR,nR,NULL,COMPRESSION_LZMESH);
        size_t ext=0;for(size_t i=0;i<cap;i++)if(dst[i]!=0xA5)ext=i+1;
        printf("RAW20K cap=%zu ret=%zu ext=%zu\n",cap,ret,ext);
        /* walk dst first block */
        if(ext>=5){uint32_t ds0=dst[1]|(dst[2]<<8)|(dst[3]<<16)|(dst[4]<<24);
            printf("RAW20K dstblk0 tag=%02x ds=%u len=%u\n",dst[0],ds0,5+ds0);
            size_t b0len=5+(size_t)ds0;
            if(b0len+16<=cap){printf("RAW20K dst[%zu..%zu]:",b0len,b0len+16);
                for(size_t i=b0len;i<b0len+16;i++)printf(" %02x",dst[i]);printf("\n");}
            /* check first block payload vs src prefix */
            int pm = memcmp(dst+5,bR,ds0<ext-5?ds0:ext-5)==0;
            printf("RAW20K blk0 payload_vs_src=%d\n",pm);
        }
        free(dst);free(ample);free(bR);
    }
    /* 1-byte NULL-ample done above; also empty dstNULL cap1 */
    null_fork("E05/dstNULL-cap1-srcEMPTY",NULL,1,tiny,0,COMPRESSION_LZMESH);
    printf("phase3 done\n");
    return 0;
}
