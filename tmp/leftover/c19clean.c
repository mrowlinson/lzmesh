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
static void wr16le(uint8_t *p, uint16_t v){ p[0]=v&0xff; p[1]=(v>>8)&0xff; }
static size_t encb(uint8_t *d,size_t dc,uint8_t *s,size_t sc,int sel){ return compression_encode_buffer(d,dc,s,sc,NULL,(compression_algorithm)sel); }
static size_t decb(uint8_t *d,size_t dc,uint8_t *s,size_t sc,int sel){ return compression_decode_buffer(d,dc,s,sc,NULL,(compression_algorithm)sel); }
static void hex(uint8_t *b,size_t n){ for(size_t i=0;i<n;i++) printf("%02x%s",b[i],i+1<n?" ":""); printf("\n"); }
int main(void){
    size_t n=200; uint8_t *in=malloc(n);
    for(size_t i=0;i<100;i++) in[i]="AB"[i%2];
    for(size_t i=100;i<200;i++) in[i]="CD"[(i-100)%2];
    size_t cap=n+8192; uint8_t *enc=malloc(cap); size_t e=encb(enc,cap,in,n,0xE05);
    printf("BASE e=%zu: ",e); hex(enc,e);
    uint32_t ds=rd32le(enc+1); uint16_t bso=rd16le(enc+5), fo=rd16le(enc+7);
    uint8_t *f=enc+fo;
    printf(" ds=%u bso=%u fo=%u fl=0x%04x tc=%u lc=%u litc=%u dc=%u bslen=%d\n",
        ds,bso,fo,rd16le(f),rd16le(f+2),rd16le(f+4),rd16le(f+6),rd16le(f+8),fo-bso);
    printf(" byte_region: "); for(int i=0;i<bso-9;i++) printf("%02x ",enc[9+i]); printf("\n");
    // baseline
    { uint8_t *d=malloc(1000); size_t r=decb(d,1000,enc,e,0xE05);
      printf("base cap1000 -> %zu match=%d\n",r,r==n&&memcmp(d,in,n)==0); free(d); }
    // dc+1 (1->2, C12: 2<=2 passes)
    { uint8_t *fe=malloc(e); memcpy(fe,enc,e); wr16le(fe+fo+8,2);
      printf("FORGE dc1->2 (C12 2<=2 ok): ");
      for(int t=0;t<3;t++){ size_t dc=t==0?100:(t==1?199:1000);
        uint8_t *d=malloc(1000); memset(d,0xCC,1000); size_t r=decb(d,dc,fe,e,0xE05);
        int pre=(r>0&&r<=n)?(memcmp(d,in,r)==0):0;
        printf(" cap%zu->%zu pre=%d;",dc,r,pre); free(d); }
      printf("\n"); free(fe); }
    // dc+2 (1->3, C12 3<=2 fails -> upfront reject even when truncated?)
    { uint8_t *fe=malloc(e); memcpy(fe,enc,e); wr16le(fe+fo+8,3);
      uint8_t *d=malloc(1000); memset(d,0xCC,1000); size_t r=decb(d,100,fe,e,0xE05);
      printf("FORGE dc1->3 (C12 3<=2 FAIL) cap100 -> %zu (expect 0 upfront)\n",r); free(d); free(fe); }
    // litc+1 on this base? lit RAW 4->5 (needs byte_region byte -> overrun, not C18). Skip.
    // tc+1 (2->3, REPEAT? No, tok RAW here. tc+1 without insertion -> over-read. Skip, use REPEAT bases.)
    free(in); free(enc); return 0;
}
