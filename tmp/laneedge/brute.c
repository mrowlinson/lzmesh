// brute hunt for ib=3 and max ib: many seeds, report ib histogram + max region
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint64_t rs;
static uint64_t xr(void){uint64_t x=rs;x^=x>>12;x^=x<<25;x^=x>>27;rs=x;return x*0x2545F4914F6CDD1DULL;}
static inline uint16_t r16(const uint8_t*p){return p[0]|(p[1]<<8);}
static inline uint32_t r32(const uint8_t*p){return p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24);}
static int flog2(uint32_t v){int r=0;while(v>>=1)r++;return r;}
int main(int argc,char**argv){
    int mode=atoi(argv[1]); // 0: ib3 hunt small, 1: max hunt large
    int hist[32]={0}; int ncomp=0,nempty=0;
    int maxib=-1; size_t maxreg=0; char maxdesc[256]={0};
    long total=0;
    for(int iter=0;iter<(mode==0?3000:600);iter++){
        int kind; size_t n; int ga,gb; uint64_t seed;
        if(mode==0){
            // small blocks varied
            int pick=iter%6;
            if(pick==0){kind=3;n=2000+(xr()%18000);ga=2+(xr()%62);gb=0;}
            else if(pick==1){kind=5;n=4000+(xr()%16000);ga=32+(xr()%224);gb=1000+(xr()%60000);}
            else if(pick==2){kind=4;n=2000+(xr()%18000);ga=0;gb=0;}
            else if(pick==3){kind=7;n=2000+(xr()%18000);ga=0;gb=0;}
            else if(pick==4){kind=2;n=500+(xr()%8000);ga=3+(xr()%61);gb=0;}
            else {kind=8;n=1000+(xr()%9000);ga=0;gb=0;}
            rs=(uint64_t)(iter*7919+12345); seed=rs;
            // regen with seed for determinism
            rs=seed;
        } else {
            // large: maximize region
            int pick=iter%4;
            if(pick==0){kind=3;ga=32+(iter%160);n=50000+(iter%60000);}
            else if(pick==1){kind=4;n=50000+(iter%80000);ga=0;}
            else if(pick==2){kind=3;ga=64;n=100000; }
            else {kind=5;ga=64+(iter%192);gb=1024+(iter%8192);n=60000+(iter%40000);}
            seed=1000000+iter; rs=seed;
        }
        // generate
        uint8_t *in=malloc(n);
        rs=seed;
        if(kind==3){for(size_t i=0;i<n;i++)in[i]=xr()% (uint64_t)ga;}
        else if(kind==4){const char*w[]={"the ","quick ","brown ","fox ","jumps ","over ","lazy ","dog ","lorem ","ipsum ","dolor ","sit ","amet ","pack ","my ","box ","with ","five ","dozen ","liquor ","jugs ",""};int nw=21;size_t o=0;while(o<n){const char*s=w[xr()% (uint64_t)nw];while(*s&&o<n)in[o++]=*s++;}}
        else if(kind==5){for(size_t i=0;i<n;i++)in[i]=xr()%256;for(size_t i=gb;i+(size_t)ga<=n;i+=(size_t)ga+7)memcpy(in+i,in+i-gb,ga);}
        else if(kind==7){for(size_t i=0;i<n;i++)in[i]=(xr()%10==0)?xr()%256:'A';}
        else if(kind==2){for(size_t i=0;i<n;i++)in[i]='A'+(i%ga);}
        else if(kind==8){for(size_t i=0;i<n;i++)in[i]=i&0xFF;}
        else {memset(in,'A',n);}
        size_t cap=n+70000; uint8_t *enc=malloc(cap);
        size_t e=compression_encode_buffer(enc,cap,in,n,NULL,COMPRESSION_LZMESH);
        if(e==0){free(in);free(enc);continue;}
        // walk
        size_t pos=0;
        while(pos<e){
            uint8_t tag=enc[pos];
            if(tag==0xFF)break;
            else if(tag==0x00){ if(pos+5>e)break; pos+=5+r32(enc+pos+1); }
            else if(tag==0x01){ if(pos+9>e)break; uint16_t bo=r16(enc+pos+5),fo=r16(enc+pos+7);
                size_t region=(fo>=bo)?(fo-bo):0;
                ncomp++; total++;
                if(region==0){nempty++;}
                else { uint8_t last=enc[pos+fo-1]; int ib=last>>3; if(ib>=0&&ib<32)hist[ib]++;
                    if(ib>maxib){maxib=ib;}
                    if(region>maxreg){maxreg=region; snprintf(maxdesc,sizeof maxdesc,"kind=%d n=%zu ga=%d gb=%d seed=%llu ib=%d region=%zu",kind,n,ga,gb,(unsigned long long)seed,ib,region);}
                    if(ib==3){ printf("IB3 kind=%d n=%zu ga=%d gb=%d seed=%llu region=%zu\n",kind,n,ga,gb,(unsigned long long)seed,region); fflush(stdout); }
                }
                pos+=fo+10;
            } else break;
        }
        free(in);free(enc);
    }
    printf("mode=%d ncomp=%d nempty=%d maxib=%d maxreg=%zu maxdesc=%s\n",mode,ncomp,nempty,maxib,maxreg,maxdesc);
    printf("hist:");
    for(int i=0;i<32;i++) if(hist[i]) printf(" %d:%d",i,hist[i]);
    printf("\n");
    return 0;
}
