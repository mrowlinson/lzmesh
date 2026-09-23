#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint16_t rd16le(uint8_t *p){ return (uint16_t)(p[0]|(p[1]<<8)); }
static void wr16le(uint8_t *p, uint16_t v){ p[0]=v&0xff; p[1]=(v>>8)&0xff; }
int main(void){
    size_t n=64; uint8_t *in=malloc(n); memset(in,'A',n);
    size_t ec=n+4096; uint8_t *enc=malloc(ec);
    size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
    uint16_t bo=rd16le(enc+5),fo=rd16le(enc+7);
    for(int gap=10;gap<=500;gap*=5){
        size_t ne=e+gap; uint8_t *m=malloc(ne);
        memcpy(m,enc,bo); memset(m+bo,0x55,gap); memcpy(m+bo+gap,enc+bo,e-bo);
        wr16le(m+5,bo+gap); wr16le(m+7,fo+gap);
        size_t dcap=n+64; uint8_t *d=malloc(dcap);
        size_t r=compression_decode_buffer(d,dcap,m,ne,NULL,COMPRESSION_LZMESH);
        printf("gap=%d bo %u->%u fo %u->%u -> %s ret=%zu\n",gap,bo,bo+gap,fo,fo+gap,r==0?"REJECT":"ACCEPT",r);
        free(m);free(d);
        if(gap==500) break;
    }
    free(in);free(enc);
    return 0;
}
