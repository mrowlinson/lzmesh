// isolate ib=0 range check: craft all-zero fields (lanes 0..6=0, lane7=pay) with ib=1, then flip ib to 0 (same partition) -> reject implies range check
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint64_t rs=956;
static uint64_t xr(void){uint64_t x=rs;x^=x>>12;x^=x<<25;x^=x>>27;rs=x;return x*0x2545F4914F6CDD1DULL;}
static inline uint16_t r16(const uint8_t*p){return p[0]|(p[1]<<8);}
int main(void){
    size_t n=512; uint8_t *in=malloc(n); for(size_t i=0;i<n;i++)in[i]=i&0xFF;
    size_t cap=n+70000; uint8_t *enc=malloc(cap); uint8_t *dec=malloc(n);
    size_t e=compression_encode_buffer(enc,cap,in,n,NULL,COMPRESSION_LZMESH);
    printf("base enc=%zu bo=%u fo=%u region=%d\n",e,r16(enc+5),r16(enc+7),r16(enc+7)-r16(enc+5));
    // base: bo269 fo274 region5 pay1 lanes[1,0..] - suffix for 1 distance from lane0
    // To get same-partition for ib0, need lanes all zero. But base needs lane0=1 for suffix.
    // Instead: find a block with all-zero fields naturally? Search brute: kind with 8 distances where only lane7 needs suffix?
    // Alternative: use period3 empty? No region.
    // Simplest: craft block where distance suffix from lane7 only: need 8 distances, first 7 with sb=0, 8th with sb>0.
    // Hard to force via input. Instead test: all-zero fields with ib=1 on base that would fail anyway? 
    // Let's just forge base lanes to all-zero with ib=1, see if decode rejects (lane mismatch), then flip to ib=0 (same all-zero) and compare.
    // If both reject, no info. Need a base where all-zero lanes would still decode (i.e., suffix from lane7).
    // Try brute search for natural all-zero-fields blocks (lanes 0..6 all 0, lane7=pay>0).
    int found=0;
    for(int trial=0;trial<5000 && !found;trial++){
        // varied inputs
        size_t nn=2000+(trial*37)%18000;
        uint8_t *tin=malloc(nn); rs=100000+trial;
        for(size_t i=0;i<nn;i++)tin[i]=xr()%64;
        size_t c2=nn+70000; uint8_t *e2=malloc(c2);
        size_t ee=compression_encode_buffer(e2,c2,tin,nn,NULL,COMPRESSION_LZMESH);
        if(ee==0){free(tin);free(e2);continue;}
        size_t pos=0;
        while(pos<ee){
            uint8_t tag=e2[pos];
            if(tag==0xFF)break;
            else if(tag==0x00){pos+=5+(e2[pos+1]|(e2[pos+2]<<8)|(e2[pos+3]<<16)|(e2[pos+4]<<24));}
            else if(tag==0x01){uint16_t bo=r16(e2+pos+5),fo=r16(e2+pos+7);
                size_t region=(fo>=bo)?fo-bo:0;
                if(region>0 && region<100){
                    uint8_t last=e2[pos+fo-1]; int ib=last>>3;
                    size_t isz=(7*ib+12)/8; if(isz<4)isz=4;
                    if(region>isz){
                        size_t pay=region-isz;
                        // extract
                        const uint8_t *idx=e2+pos+bo+pay;
                        int allzero=1;
                        for(int i=0;i<7;i++){
                            uint64_t bit=(uint64_t)i*ib; size_t by=bit/8; int sh=bit%8;
                            uint64_t acc=0; for(int k=0;k<5;k++){uint64_t v=0; if(by+k<isz)v=idx[by+k]; acc|=v<<(8*k);} acc>>=sh;
                            uint64_t mask=(ib>=64)?~0ULL:((1ULL<<ib)-1);
                            if((acc&mask)!=0){allzero=0;break;}
                        }
                        if(allzero && pay>0){
                            printf("NATURAL-ALLZERO trial=%d nn=%zu region=%zu ib=%d pay=%zu\n",trial,nn,region,ib,pay);
                            found=1; break;
                        }
                    }
                }
                pos+=fo+10;
            } else break;
        }
        free(tin);free(e2);
    }
    if(!found) printf("no natural all-zero found in 5000\n");
    return 0;
}
