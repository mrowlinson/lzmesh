#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <time.h>
#include <errno.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static void wr32le(uint8_t *p,uint32_t v){p[0]=v;p[1]=v>>8;p[2]=v>>16;p[3]=v>>24;}
static double now_s(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec*1e-9;}
static void craft(uint8_t *o,uint32_t ds){
    uint8_t t[27]={0x01,0,0,0,0,0x10,0x00,0x10,0x00,0x41,0x07,0xff,0,0,0,0,
        0x09,0x00,0x01,0x00,0x05,0x00,0x01,0x00,0x00,0x00,0xff};
    wr32le(t+1,ds); wr32le(t+12,ds-10); memcpy(o,t,27);
}
int main(void){
    uint32_t dslist[]={0x7FFFFFFFUL,0x80000000UL,0x80000001UL,0x80000005UL,0xFFFFFFFEUL,0xFFFFFFFFUL};
    for(size_t i=0;i<sizeof dslist/sizeof dslist[0];i++){
        uint32_t ds=dslist[i]; size_t n=(size_t)ds;
        uint8_t blk[27]; craft(blk,ds);
        uint8_t *dst=mmap(NULL,n,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANON,-1,0);
        if(dst==MAP_FAILED){printf("ds=0x%08X mmap FAIL\n",ds);continue;}
        double t0=now_s();
        size_t r=compression_decode_buffer(dst,n,blk,27,NULL,COMPRESSION_LZMESH);
        double t1=now_s();
        printf("ds=0x%08X cap=%zu -> %zu time=%.4fs %s\n",ds,n,r,t1-t0,
            r==n?"SUCCESS":r==0?"ZERO":"PARTIAL");
        munmap(dst,n);
    }
    return 0;
}
