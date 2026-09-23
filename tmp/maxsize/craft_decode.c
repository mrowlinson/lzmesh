#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#include <errno.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint32_t rd32le(const uint8_t *p){return p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24);}
static void wr32le(uint8_t *p,uint32_t v){p[0]=v;p[1]=v>>8;p[2]=v>>16;p[3]=v>>24;}

/* template: 27-byte pure-run block, ds + length u32 patched for target ds.
   layout: 0:01, 1-4:ds, 5-6:bso=16, 7-8:fo=16, 9:41,10:07,11:ff,12-15:u32 extra=ds-10,
   16-17:0900,18-19:0100,20-21:0500,22-23:0100,24-25:0000,26:ff */
static void craft(uint8_t *o, uint32_t ds){
    uint8_t t[27]={0x01,0,0,0,0, 0x10,0x00,0x10,0x00, 0x41,0x07,0xff,0,0,0,0,
        0x09,0x00,0x01,0x00,0x05,0x00,0x01,0x00,0x00,0x00,0xff};
    wr32le(t+1,ds);
    uint32_t extra = ds - 10; /* ds-1-2-7 */
    wr32le(t+12,extra);
    memcpy(o,t,27);
}

int main(void){
    /* validate craft on small sizes first */
    uint32_t small[]={22,64,1000,4096,10000,1000000};
    for(size_t i=0;i<sizeof small/sizeof small[0];i++){
        uint32_t ds=small[i];
        uint32_t extra=ds-10;
        if(extra<255){
            printf("small ds=%u extra=%u (<255, single-byte form, skip craft; encoder uses 1-byte)\n",ds,extra);
            continue;
        }
        uint8_t blk[27]; craft(blk,ds);
        uint8_t *dst=malloc(ds);
        size_t r=compression_decode_buffer(dst,ds,blk,27,NULL,COMPRESSION_LZMESH);
        int ok=(r==ds&&dst[0]=='A'&&dst[ds-1]=='A');
        printf("craft-validate ds=%u -> dec=%zu %s\n",ds,r,ok?"OK":"FAIL");
        /* compare against real encoder output for same n */
        {
            uint8_t *in=malloc(ds); memset(in,'A',ds);
            uint8_t *enc=malloc(ds+64);
            size_t e=compression_encode_buffer(enc,ds+64,in,ds,NULL,COMPRESSION_LZMESH);
            int match=(e==27&&memcmp(enc,blk,27)==0);
            printf("  vs encoder enc=%zu byte-identical=%d\n",e,match);
            if(!match&&e==27){
                printf("  encoder:"); for(int k=0;k<27;k++) printf(" %02x",enc[k]); printf("\n");
                printf("  craft:  "); for(int k=0;k<27;k++) printf(" %02x",blk[k]); printf("\n");
            }
            free(in);free(enc);
        }
        free(dst);
    }
    /* decisive huge consistent blocks */
    uint32_t huge[]={0x7FFFFFFFUL,0x80000000UL,0x80000001UL,0x80000005UL,0xFFFFFFFEUL,0xFFFFFFFFUL};
    for(size_t i=0;i<sizeof huge/sizeof huge[0];i++){
        uint32_t ds=huge[i];
        size_t n=(size_t)ds;
        printf("\n--- consistent huge ds=0x%08X (%u, %.3f GiB) ---\n",ds,ds,(double)n/1073741824.0);
        uint8_t blk[27]; craft(blk,ds);
        printf("blk:"); for(int k=0;k<27;k++) printf(" %02x",blk[k]); printf("\n");
        uint8_t *dst=mmap(NULL,n,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANON,-1,0);
        if(dst==MAP_FAILED){printf("dst mmap FAIL errno=%d, SKIP\n",errno);continue;}
        size_t r=compression_decode_buffer(dst,n,blk,27,NULL,COMPRESSION_LZMESH);
        printf("decode cap=%zu -> %zu %s\n",n,r,
            r==n?"SUCCESS-full":r==0?"ZERO-reject":"PARTIAL?");
        if(r==n){
            int ok=(dst[0]=='A'&&dst[n-1]=='A'&&dst[n/2]=='A');
            printf("spot %s\n",ok?"OK":"FAIL");
        }
        munmap(dst,n);
    }
    return 0;
}
