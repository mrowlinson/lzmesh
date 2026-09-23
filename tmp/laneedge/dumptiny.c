#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint64_t rng_state=0;
static uint64_t xrand64(void){uint64_t x=rng_state;x^=x>>12;x^=x<<25;x^=x>>27;rng_state=x;return x*0x2545F4914F6CDD1DULL;}
static inline uint16_t rd16(const uint8_t*p){return p[0]|(p[1]<<8);}
static inline uint32_t rd32(const uint8_t*p){return p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24);}
int main(void){
    // reproduce kind8 n512 seed956: ascending bytes
    size_t n=512; uint8_t *in=malloc(n); for(size_t i=0;i<n;i++) in[i]=i&0xFF;
    size_t cap=n+65536+1024; uint8_t *enc=malloc(cap);
    size_t e=compression_encode_buffer(enc,cap,in,n,NULL,COMPRESSION_LZMESH);
    printf("enc=%zu\n",e);
    for(size_t i=0;i<e;i++){printf("%02x%s",enc[i],(i+1)%16==0?"\n":" ");} printf("\n");
    uint16_t bo=rd16(enc+5),fo=rd16(enc+7);
    printf("bo=%u fo=%u region=%d\n",bo,fo,fo-bo);
    printf("payload bytes:");
    // region=5 isz=4 pay=1: payload at bo, index at bo+1
    for(int i=0;i<fo-bo;i++) printf(" %02x",enc[bo+i]);
    printf("\nfooter:"); for(int i=0;i<10;i++) printf(" %02x",enc[fo+i]);
    printf("\n");
    // kind7 lowent seed1067
    rng_state=1067; if(!rng_state) rng_state=1;
    // our gen kind7: 90% A else rand; need same sequence as laneedge.c (rng_seed then loop)
    // laneedge rng_seed sets state=seed, xrand64 as above. replicate:
    rng_state=1067;
    uint8_t *in2=malloc(n);
    for(size_t i=0;i<n;i++) in2[i]=(xrand64()%10==0)?(uint8_t)(xrand64()%256):(uint8_t)'A';
    size_t e2=compression_encode_buffer(enc,cap,in2,n,NULL,COMPRESSION_LZMESH);
    printf("enc2=%zu\n",e2);
    uint16_t bo2=rd16(enc+5),fo2=rd16(enc+7);
    printf("bo2=%u fo2=%u region=%d\n",bo2,fo2,fo2-bo2);
    printf("region bytes:"); for(int i=0;i<fo2-bo2;i++) printf(" %02x",enc[bo2+i]);
    printf("\nfooter2:"); for(int i=0;i<10;i++) printf(" %02x",enc[fo2+i]);
    printf("\nfull2:\n"); for(size_t i=0;i<e2;i++){printf("%02x%s",enc[i],(i+1)%16==0?"\n":" ");}
    printf("\n");
    return 0;
}
