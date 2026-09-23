#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static void wr32le(uint8_t *p,uint32_t v){p[0]=v;p[1]=v>>8;p[2]=v>>16;p[3]=v>>24;}
int main(void){
    uint8_t blk[27]={0x01,0,0,0,0,0x10,0x00,0x10,0x00,0x41,0x07,0xff,0,0,0,0,0x09,0x00,0x01,0x00,0x05,0x00,0x01,0x00,0x00,0x00,0xff};
    wr32le(blk+1,0x7FFFFFFFUL); wr32le(blk+12,0x7FFFFFFFUL-10);
    size_t caps[]={1073741824UL,100UL,2147483647UL};
    for(int i=0;i<3;i++){
        size_t c=caps[i];
        uint8_t *d=mmap(NULL,c,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANON,-1,0);
        size_t r=compression_decode_buffer(d,c,blk,27,NULL,COMPRESSION_LZMESH);
        printf("ds=0x7FFFFFFF cap=%zu -> %zu %s\n",c,r,r==c?"CAP":r==0?"ZERO":"OTHER");
        munmap(d,c);
    }
    return 0;
}
