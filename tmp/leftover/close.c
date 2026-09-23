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
int main(void){
    // tc2lc2 buffer: A100 base, tc1->2 lc1->2
    { size_t n=100; uint8_t *in=malloc(n); memset(in,'A',n);
      size_t cap=n+8192; uint8_t *enc=malloc(cap); size_t e=encb(enc,cap,in,n,0xE05);
      uint16_t fo=rd16le(enc+7);
      uint8_t *fe=malloc(e); memcpy(fe,enc,e); wr16le(fe+fo+2,2); wr16le(fe+fo+4,2);
      uint8_t *d=malloc(1000); memset(d,0xCC,1000); size_t r=decb(d,1000,fe,e,0xE05);
      printf("tc2lc2 cap1000 -> %zu d[99]=%02x d[100]=%02x d[101]=%02x d[198]=%02x\n",r,d[99],d[100],d[101],d[198]);
      free(d); free(fe); free(in); free(enc); }
    // lit RAW insertion C18: A50B50 lit2->3, insert 'C' after AB, bso/fo+1
    { size_t n=100; uint8_t *in=malloc(n); memset(in,'A',50); memset(in+50,'B',50);
      size_t cap=n+8192; uint8_t *enc=malloc(cap); size_t e=encb(enc,cap,in,n,0xE05);
      uint16_t bso=rd16le(enc+5), fo=rd16le(enc+7);
      printf("A50B50 base e=%zu bso=%u fo=%u\n",e,bso,fo);
      size_t ne=e+1; uint8_t *neenc=malloc(ne);
      memcpy(neenc,enc,9);
      // byte_region old: 41 42 07 47 28 (lit2 tok2 len1)
      // new: 41 42 43 07 47 28 (lit3 tok2 len1) insert 43 at pos2
      memcpy(neenc+9, enc+9, 2); neenc[9+2]=0x43; memcpy(neenc+9+3, enc+9+2, 3);
      memcpy(neenc+9+6, enc+fo, 10); wr16le(neenc+9+6+6, 3); // litc 2->3
      neenc[9+6+10]=0xFF; wr16le(neenc+5,bso+1); wr16le(neenc+7,fo+1);
      uint8_t *d=malloc(1000); memset(d,0xCC,1000); size_t r=decb(d,1000,neenc,ne,0xE05);
      printf("lit-insert 2->3 cap1000 -> %zu (expect 0 C18)\n",r);
      // truncated
      memset(d,0xCC,1000); r=decb(d,50,neenc,ne,0xE05);
      printf("lit-insert cap50 -> %zu prefix=%d (expect 50 skip)\n",r,r==50&&memcmp(d,in,50)==0);
      free(d); free(neenc); free(in); free(enc); }
    return 0;
}
