/* A2-noise check: same 27B zeros stream, Apple decode x60, min/med/max spread. */
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <stddef.h>
#include <mach/mach_time.h>
#include <compression.h>
static mach_timebase_info_data_t g_tb;
static uint64_t now_ns(void){return mach_absolute_time()*g_tb.numer/g_tb.denom;}
static unsigned char z[262144], blob[1024], out[262144], scr[16<<20], ds[65536+4096], tail[4096];
static int cmp(const void*a,const void*b){uint64_t x=*(uint64_t*)a,y=*(uint64_t*)b;return(x>y)-(x<y);}
int main(void){
    setbuf(stdout,NULL);
    mach_timebase_info(&g_tb);
    memset(z,0,sizeof z);
    size_t nb=compression_encode_buffer(blob,sizeof blob,z,sizeof z,scr,0xE05);
    printf("blob=%zu\n",nb);
    uint64_t t[60];
    for(int i=0;i<60;i++){uint64_t t0=now_ns();size_t c=compression_decode_buffer(out,sizeof out,blob,nb,ds,COMPRESSION_LZMESH);t[i]=now_ns()-t0;if(c!=sizeof out)printf("SHORT %zu\n",c);}
    qsort(t,60,sizeof t[0],cmp);
    printf("min=%llu med=%llu max=%llu max/min=%.2f\n",(unsigned long long)t[0],(unsigned long long)t[30],(unsigned long long)t[59],(double)t[59]/(double)t[0]);
    return 0;
}
