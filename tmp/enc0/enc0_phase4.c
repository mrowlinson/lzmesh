/* enc0_phase4.c — footer dump + byte-region atomicity thresholds */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
#define ALG_E00 ((compression_algorithm)0xE00)
static uint64_t rs; static uint64_t xs(void){uint64_t x=rs;x^=x>>12;x^=x<<25;x^=x>>27;rs=x;return x*0x2545F4914F6CDD1DULL;}
static void fill_text(uint8_t*b,size_t n,uint64_t s){
    static const char*W[]={"the ","quick ","brown ","fox ","jumps ","over ","lazy ","dog ","lorem ","ipsum ","dolor ","sit ","amet ","mesh ","block ","huffman ","lazy ","parse "};
    int nw=sizeof(W)/sizeof(W[0]);rs=s;size_t o=0;
    while(o<n){const char*w=W[xs()%(uint64_t)nw];size_t wl=strlen(w);
        if((xs()%17)==0){size_t nb=1+xs()%8;for(size_t k=0;k<nb&&o<n;k++,o++)b[o]=(uint8_t)(xs()&0xFF);}
        else{for(size_t k=0;k<wl&&o<n;k++,o++)b[o]=(uint8_t)w[k];}}}
int main(void){
    size_t nT=300000;uint8_t*bT=malloc(nT);fill_text(bT,nT,0xC0FFEE1ULL);
    for(int ai=0;ai<2;ai++){
        compression_algorithm alg=ai==0?COMPRESSION_LZMESH:ALG_E00;const char*an=ai==0?"E05":"E00";
        size_t asz=nT+65536+16;uint8_t*ample=malloc(asz);
        size_t need=compression_encode_buffer(ample,asz,bT,nT,NULL,alg);
        /* first block header */
        uint32_t ds=ample[1]|(ample[2]<<8)|(ample[3]<<16)|(ample[4]<<24);
        uint16_t bo=ample[5]|(ample[6]<<8), fo=ample[7]|(ample[8]<<8);
        printf("FTR a=%s need=%zu blk0 ds=%u bo=%u fo=%u blen=%u\n",an,need,ds,bo,fo,fo+10);
        uint8_t*f=ample+fo;
        uint16_t flags=f[0]|(f[1]<<8),tc=f[2]|(f[3]<<8),lc=f[4]|(f[5]<<8),lic=f[6]|(f[7]<<8),dc=f[8]|(f[9]<<8);
        int m0=flags&7,m1=(flags>>3)&7,m2=(flags>>6)&7,m3=(flags>>9)&7;
        printf("FTR a=%s flags=%04x m=(%d,%d,%d,%d) tc=%u lc=%u lic=%u dc=%u\n",an,flags,m0,m1,m2,m3,tc,lc,lic,dc);
        size_t br=0;int cnt[4]={lic,tc,lc,dc};int modes[4]={m0,m1,m2,m3};
        for(int i=0;i<4;i++){if(modes[i]==0)br+=cnt[i];else if(modes[i]==1)br+=1;}
        printf("FTR a=%s byte_region_computed=%zu (bo-9=%u)\n",an,br,bo-9);
        /* caps: 9, 9+first-substream, bo-1, bo, fo-1, fo, blen-1, blen */
        size_t firstss = modes[0]==0?(size_t)lic:(modes[0]==1?1:0);
        size_t caps[]={9,9+firstss,9+firstss-1,(size_t)bo-1,(size_t)bo,(size_t)fo-1,(size_t)fo,(size_t)fo+9,(size_t)fo+10};
        for(size_t ci=0;ci<sizeof(caps)/sizeof(caps[0]);ci++){
            size_t cap=caps[ci];
            uint8_t*dst=malloc(asz);memset(dst,0xA5,asz);
            size_t ret=compression_encode_buffer(dst,cap,bT,nT,NULL,alg);
            size_t ext=0;for(size_t i=0;i<cap;i++)if(dst[i]!=0xA5)ext=i+1;
            printf("THR a=%s cap=%zu ret=%zu ext=%zu tag0=%02x\n",an,cap,ret,ext,cap>0?dst[0]:0xA5);
            free(dst);
        }
        free(ample);
    }
    printf("phase4 done\n");
    return 0;
}
