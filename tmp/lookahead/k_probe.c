#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#include <signal.h>
#include <setjmp.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static sigjmp_buf jb; static volatile int faulted;
static void h(int s){ faulted=1; siglongjmp(jb,1); }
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
  uint32_t ds=rd32(enc0+1); uint16_t bo=rd16(enc0+5), fo=rd16(enc0+7);
  size_t rs=(size_t)fo-(size_t)bo;
  uint8_t last=enc0[fo-1]; unsigned ib=last>>3; size_t isz=(7u*ib+12)/8; if(isz<4)isz=4;
  size_t payload=rs-isz;
  printf("HUFF1 e=%zu ds=%u bo=%u fo=%u rs=%zu ib=%u isz=%zu payload=%zu\n",e,ds,bo,fo,rs,ib,isz,payload);
  printf("k_bs=%zu k_payload=%zu k_blk=%zu\n", e-fo, e-(bo+payload), e-(fo+10));
  uint8_t *dec=malloc(n);
  // CUTBK corrected k
  for(int J=0;J<=12;J++){
    size_t blen=(size_t)fo+10;
    size_t el2=blen-(size_t)J+1;
    uint8_t *e2=malloc(el2); memcpy(e2,enc0,blen-(size_t)J); e2[el2-1]=0xFF;
    size_t d=compression_decode_buffer(dec,n,e2,el2,NULL,COMPRESSION_LZMESH);
    long kbs=(long)el2-(long)fo, kpay=(long)el2-(long)(bo+payload), kblk=1;
    printf("CUTBK J=%d elen=%zu k_bs=%ld k_pay=%ld k_blk=%ld ret=%zu %s\n",J,el2,kbs,kpay,kblk,d,(d==n)?"ACCEPT":"REJECT0");
    free(e2);
  }
  // GAP between block end and ff: block + G zeros + ff
  for(int G=1;G<=8;G++){
    size_t blen=(size_t)fo+10;
    size_t el2=blen+(size_t)G+1;
    uint8_t *e2=malloc(el2); memcpy(e2,enc0,blen); memset(e2+blen,0,G); e2[el2-1]=0xFF;
    size_t d=compression_decode_buffer(dec,n,e2,el2,NULL,COMPRESSION_LZMESH);
    printf("GAPZERO G=%d elen=%zu ret=%zu %s\n",G,el2,d,(d==n)?"ACCEPT":"REJECT0");
    free(e2);
  }
  // GAP with 0xFF? block + ff + ff (already tested as TRAILFF, accept). block + 0x00-valid-raw + ff?
  // Multi-block truncation: build 60000 stream, cut after first block
  {
    size_t n2=60000; uint8_t *in2=malloc(n2); gen_az(in2,n2,999);
    uint8_t *enc2=malloc(n2+65536+1024); size_t e2=compression_encode_buffer(enc2,n2+65536+1024,in2,n2,NULL,COMPRESSION_LZMESH);
    // walk to get first block
    uint32_t ds1=rd32(enc2+1); uint16_t fo1=rd16(enc2+7); size_t blen1=(size_t)fo1+10;
    printf("MB e2=%zu blen1=%zu ds1=%u\n",e2,blen1,ds1);
    uint8_t *d2=malloc(n2);
    // first block only, no ff
    size_t d_noff=compression_decode_buffer(d2,ds1,enc2,blen1,NULL,COMPRESSION_LZMESH);
    printf("MB-FIRST-NOFF ret=%zu (ds1=%u)\n",d_noff,ds1);
    // first block + ff
    uint8_t *e3=malloc(blen1+1); memcpy(e3,enc2,blen1); e3[blen1]=0xFF;
    memset(d2,0,n2);
    size_t d_ff=compression_decode_buffer(d2,ds1,e3,blen1+1,NULL,COMPRESSION_LZMESH);
    int m=(d_ff==ds1&&memcmp(d2,in2,ds1)==0);
    printf("MB-FIRST-FF ret=%zu match_prefix=%d\n",d_ff,m);
    // first block + ff with full dst (n2)
    memset(d2,0xCC,n2);
    size_t d_full=compression_decode_buffer(d2,n2,e3,blen1+1,NULL,COMPRESSION_LZMESH);
    printf("MB-FIRST-FF-FULLDST ret=%zu (expect %u)\n",d_full,ds1);
    free(in2);free(enc2);free(e3);free(d2);
  }
  // Guard: truncated (no ff) at boundary - fault or clean 0?
  {
    signal(SIGSEGV,h); signal(SIGBUS,h);
    long ps=getpagesize();
    uint8_t *map=mmap(NULL,ps*2,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANON,-1,0);
    if(map!=MAP_FAILED){
      mprotect(map+ps,ps,PROT_NONE);
      // HUFF no-ff (e-1 bytes) ending at boundary
      size_t et=e-1;
      if(et<(size_t)ps){
        uint8_t *base=map+ps-et;
        memcpy(base,enc0,et);
        uint8_t *dec2=malloc(n);
        faulted=0;
        if(sigsetjmp(jb,1)==0){
          size_t d=compression_decode_buffer(dec2,n,base,et,NULL,COMPRESSION_LZMESH);
          printf("GUARD-TRUNC-NOFF ret=%zu fault=%d %s\n",d,faulted,(d==0&&!faulted)?"CLEAN-REJECT":"?");
        } else printf("GUARD-TRUNC-NOFF FAULTED\n");
        free(dec2);
      }
      // CUTBK J=5 + ff at boundary
      {
        size_t blen=(size_t)fo+10; int J=5;
        size_t el2=blen-J+1;
        if(el2<(size_t)ps){
          uint8_t *base=map+ps-el2;
          memcpy(base,enc0,blen-J); base[el2-1]=0xFF;
          uint8_t *dec2=malloc(n);
          faulted=0;
          if(sigsetjmp(jb,1)==0){
            size_t d=compression_decode_buffer(dec2,n,base,el2,NULL,COMPRESSION_LZMESH);
            printf("GUARD-CUTBK5 ret=%zu fault=%d %s\n",d,faulted,(d==0&&!faulted)?"CLEAN-REJECT":"?");
          } else printf("GUARD-CUTBK5 FAULTED\n");
          free(dec2);
        }
      }
      mprotect(map+ps,ps,PROT_READ|PROT_WRITE);
      munmap(map,ps*2);
    }
    signal(SIGSEGV,SIG_DFL); signal(SIGBUS,SIG_DFL);
  }
  free(in);free(enc0);free(dec);
  return 0;
}
