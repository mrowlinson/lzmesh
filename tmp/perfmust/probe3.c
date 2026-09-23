#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <stddef.h>
#include <mach/mach_time.h>
#include <compression.h>
static mach_timebase_info_data_t g_tb;
static uint64_t now_ns(void){return mach_absolute_time()*g_tb.numer/g_tb.denom;}
static uint64_t g_rng;
static uint64_t next64(void){uint64_t x=g_rng;x^=x>>12;x^=x<<25;x^=x>>27;g_rng=x;return x*(uint64_t)0x2545F4914F6CDD1DULL;}
static const char *kWords[] = {"time","packet","window","forest","river","mountain","cipher","bridge","lantern","harbor","copper","signal","meadow","stone","cloud","engine","garden","harvest","island","jungle","kernel","ladder","magnet","needle","orchard","pilot","quartz","radar","saddle","temple","umbra","valley","winter","yellow","zebra","anchor","boulder","canyon","drift","ember","flint","glacier","hammer","ivory","juniper","kettle","lumen","marble","north","onyx","prairie","quarry","ridge","summit","thunder","union","voyage","willow","xenon","yonder","zephyr","amber","basalt","cinder","dune","elm","fjord"};
#define NWORDS (sizeof kWords/sizeof kWords[0])
static unsigned char src[262144], enc[300000], scr[16<<20];
int main(void){
    mach_timebase_info(&g_tb);
    g_rng = 0*0x9E3779B97F4A7C15ULL+0x12345ULL;
    size_t pos=0,n=262144;
    while(pos<n){const char*w=kWords[next64()%NWORDS];size_t wl=strlen(w);if(pos+wl+2>n)break;memcpy(src+pos,w,wl);pos+=wl;uint64_t r=next64()%16;if(r==0){src[pos++]='.';src[pos++]=' ';}else if(r==1)src[pos++]='\n';else src[pos++]=' ';}
    while(pos<n)src[pos++]='x';
    uint64_t a=now_ns(),b=now_ns();printf("clockpair=%llu (tick ns=%u/%u)\n",(unsigned long long)(b-a),g_tb.numer,g_tb.denom);
    int algs[4]={0xE00,0xE01,0xE05,0xE09};
    for(int li=0;li<4;li++){
        size_t c0=compression_encode_buffer(enc,sizeof enc,src,n,scr,algs[li]);
        uint64_t t0=now_ns();
        size_t c=compression_encode_buffer(enc,sizeof enc,src,n,scr,algs[li]);
        uint64_t t1=now_ns();
        printf("L%d bytes=%zu (cold %zu) hot_ns=%llu MB/s=%.0f\n",li==0?0:li==1?1:li==2?5:9,c,c0,(unsigned long long)(t1-t0),(double)n/((double)(t1-t0)/1e9)/1e6);
    }
    return 0;
}
