#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint16_t rd16(const uint8_t *p){ return (uint16_t)(p[0]|(p[1]<<8)); }
static uint32_t rd32(const uint8_t *p){ return (uint32_t)(p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24)); }
static void gen_az(uint8_t *b, size_t n, unsigned seed){
  unsigned s=seed;
  for(size_t i=0;i<n;i++){ s=s*1103515245+12345; b[i]='a'+((s>>16)%26); }
}
int main(void){
  size_t n=10000; uint8_t *in=malloc(n); gen_az(in,n,999);
  size_t ecap=n+65536+1024; uint8_t *enc0=malloc(ecap);
  size_t e=compression_encode_buffer(enc0,ecap,in,n,NULL,COMPRESSION_LZMESH);
  uint16_t fo=rd16(enc0+7); size_t blen=(size_t)fo+10;
  printf("e=%zu blen=%zu\n",e,blen);
  // GAP with exact dst (n) vs big dst (n+100)
  for(int G=1;G<=8;G++){
    size_t el2=blen+(size_t)G+1;
    uint8_t *e2=malloc(el2); memcpy(e2,enc0,blen); memset(e2+blen,0,G); e2[el2-1]=0xFF;
    uint8_t *dx=malloc(n), *db=malloc(n+100);
    size_t rx=compression_decode_buffer(dx,n,e2,el2,NULL,COMPRESSION_LZMESH);
    size_t rb=compression_decode_buffer(db,n+100,e2,el2,NULL,COMPRESSION_LZMESH);
    printf("GAPZERO G=%d exact_ret=%zu big_ret=%zu\n",G,rx,rb);
    free(e2);free(dx);free(db);
  }
  // TRAIL with big dst (should still accept, stop at ff)
  for(int N=0;N<=8;N+=8){
    size_t el2=e+N; uint8_t *e2=malloc(el2); memcpy(e2,enc0,e); memset(e2+e,0x99,N);
    uint8_t *db=malloc(n+100);
    size_t rb=compression_decode_buffer(db,n+100,e2,el2,NULL,COMPRESSION_LZMESH);
    printf("TRAIL-BIG N=%d big_ret=%zu (expect %zu)\n",N,rb,n);
    free(e2);free(db);
  }
  // GAP with valid raw block bridging? block + raw(1 byte 'Z') + ff, big dst
  {
    // raw block: 00 01 00 00 00 5A (6 bytes) then ff
    size_t el2=blen+6+1; uint8_t *e2=malloc(el2); memcpy(e2,enc0,blen);
    e2[blen]=0x00; e2[blen+1]=1; e2[blen+2]=0; e2[blen+3]=0; e2[blen+4]=0; e2[blen+5]='Z'; e2[blen+6]=0xFF;
    uint8_t *db=malloc(n+100);
    size_t rb=compression_decode_buffer(db,n+100,e2,el2,NULL,COMPRESSION_LZMESH);
    int pref=(rb==n+1&&memcmp(db,in,n)==0&&db[n]=='Z');
    printf("GAP-VALIDRAW big_ret=%zu expect=%zu pref_ok=%d\n",rb,n+1,pref);
    free(e2);free(db);
  }
  free(in);free(enc0);
  return 0;
}
