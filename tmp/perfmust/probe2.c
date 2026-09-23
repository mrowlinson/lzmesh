#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <stddef.h>
#include <time.h>
#include <compression.h>
extern size_t lzmesh_encode(void*, size_t, const void*, size_t, void*, int);
extern size_t lzmesh_decode(void*, size_t, const void*, size_t, void*);
static unsigned char src[1024], enc[2048], scr[16<<20];
static uint64_t now_ns(void){struct timespec ts;clock_gettime(CLOCK_MONOTONIC,&ts);return (uint64_t)ts.tv_sec*1000000000ULL+(uint64_t)ts.tv_nsec;}
int main(void){
    for(int i=0;i<1024;i++)src[i]=(unsigned char)(i*31+7);
    size_t cap=sizeof enc;
    /* clock overhead */
    for(int i=0;i<5;i++){uint64_t a=now_ns();uint64_t b=now_ns();printf("clockpair diff=%llu\n",(unsigned long long)(b-a));}
    /* single call */
    for(int i=0;i<5;i++){uint64_t a=now_ns();size_t c=lzmesh_encode(enc,cap,src,1024,scr,5);uint64_t b=now_ns();printf("port1 enc=%zu diff=%llu\n",c,(unsigned long long)(b-a));}
    /* inner=20 loop exactly like bench */
    for(int r=0;r<5;r++){uint64_t a=now_ns();size_t c=0;for(int k=0;k<20;k++)c=lzmesh_encode(enc,cap,src,1024,scr,5);uint64_t b=now_ns();printf("port20 enc=%zu diff=%llu per=%llu\n",c,(unsigned long long)(b-a),(unsigned long long)(b-a)/20);}
    /* apple single */
    for(int i=0;i<3;i++){uint64_t a=now_ns();size_t c=compression_encode_buffer(enc,cap,src,1024,scr,0xE05);uint64_t b=now_ns();printf("apple1 enc=%zu diff=%llu\n",c,(unsigned long long)(b-a));}
    return 0;
}
