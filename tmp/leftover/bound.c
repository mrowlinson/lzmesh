#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint32_t rd32le(uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint16_t rd16le(uint8_t *p){ return (uint16_t)p[0]|((uint16_t)p[1]<<8); }
static void wr32le(uint8_t *p, uint32_t v){ p[0]=v&0xff; p[1]=(v>>8)&0xff; p[2]=(v>>16)&0xff; p[3]=(v>>24)&0xff; }
static void wr16le(uint8_t *p, uint16_t v){ p[0]=v&0xff; p[1]=(v>>8)&0xff; }
static size_t encb(uint8_t *d,size_t dc,uint8_t *s,size_t sc,int sel){ return compression_encode_buffer(d,dc,s,sc,NULL,(compression_algorithm)sel); }
static size_t decb(uint8_t *d,size_t dc,uint8_t *s,size_t sc,int sel){ return compression_decode_buffer(d,dc,s,sc,NULL,(compression_algorithm)sel); }
int main(void){
    // A100 base for +2, ds+-2
    size_t n=100; uint8_t *in=malloc(n); memset(in,'A',n);
    size_t cap=n+8192; uint8_t *enc=malloc(cap); size_t e=encb(enc,cap,in,n,0xE05);
    uint16_t fo=rd16le(enc+7);
    printf("A100 e=%zu\n",e);
    struct {const char*nm;int off;int d;} ts[]={
        {"litc+2",6,2},{"lc+2",4,2},{"tc+2",2,2},{"litc+10",6,10}, {NULL,0,0}};
    for(int i=0;ts[i].nm;i++){ uint8_t *fe=malloc(e); memcpy(fe,enc,e);
        wr16le(fe+fo+ts[i].off, rd16le(fe+fo+ts[i].off)+ts[i].d);
        uint8_t *d=malloc(1000); size_t r=decb(d,1000,fe,e,0xE05);
        printf("%s -> %zu\n",ts[i].nm,r); free(d); free(fe); }
    // ds +-2
    for(int dd=-2;dd<=2;dd++){ if(dd==0) continue;
        uint8_t *fe=malloc(e); memcpy(fe,enc,e); wr32le(fe+1, 100+dd);
        uint8_t *d=malloc(1000); memset(d,0xCC,1000); size_t r=decb(d,1000,fe,e,0xE05);
        printf("ds%+d (ds=%d) cap1000 -> %zu %s\n",dd,100+dd,r,
            r==0?"REJECT":(r==(size_t)(100+dd)&&dd<0?"CLAMP-ACCEPT":"?"));
        free(d); free(fe); }
    free(in); free(enc);
    // A50B50 lc+1 (len REPEAT 2->3)
    { size_t n2=100; uint8_t *in2=malloc(n2); memset(in2,'A',50); memset(in2+50,'B',50);
      uint8_t *enc2=malloc(n2+8192); size_t e2=encb(enc2,n2+8192,in2,n2,0xE05);
      uint16_t fo2=rd16le(enc2+7);
      printf("A50B50 e2=%zu tc=%u lc=%u\n",e2,rd16le(enc2+fo2+2),rd16le(enc2+fo2+4));
      uint8_t *fe=malloc(e2); memcpy(fe,enc2,e2); wr16le(fe+fo2+4,3);
      uint8_t *d=malloc(1000); size_t r=decb(d,1000,fe,e2,0xE05);
      printf("A50B50 lc2->3 -> %zu (expect 0)\n",r); free(d); free(fe);
      // litc? lit RAW, skip. dc? 0->1 RAW would overrun, skip.
      free(in2); free(enc2); }
    return 0;
}
