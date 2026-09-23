#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <stddef.h>
#include <mach/mach_time.h>
#include <compression.h>
static mach_timebase_info_data_t g_tb;
static uint64_t now_ns(void){return mach_absolute_time()*g_tb.numer/g_tb.denom;}
static unsigned char z[262144], blob[1024], out[262144], scr[16<<20], ds[65536+4096];
int main(void){
    setbuf(stdout,NULL);
    mach_timebase_info(&g_tb);
    memset(z,0,sizeof z);
    size_t nb=compression_encode_buffer(blob,sizeof blob,z,sizeof z,scr,0xE05);
    printf("blob=%zu\n",nb);
    for(int i=0;i<60;i++){
        uint64_t t0=now_ns();
        size_t c=compression_decode_buffer(out,sizeof out,blob,nb,ds,COMPRESSION_LZMESH);
        uint64_t dt=now_ns()-t0;
        printf("i=%d c=%zu dt=%llu\n",i,c,(unsigned long long)dt);
    }
    return 0;
}
