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
static sigjmp_buf jb; static volatile int f;
static void h(int s){ f=1; siglongjmp(jb,1); }
static uint16_t rd16(const uint8_t *p){ return (uint16_t)(p[0]|(p[1]<<8)); }
static void gen_az(uint8_t *b, size_t n, unsigned seed){
  unsigned s=seed;
  for(size_t i=0;i<n;i++){ s=s*1103515245+12345; b[i]='a'+((s>>16)%26); }
}
int main(void){
  size_t n=10000; uint8_t *in=malloc(n); gen_az(in,n,999);
  size_t ecap=n+65536+1024; uint8_t *enc0=malloc(ecap);
  size_t e=compression_encode_buffer(enc0,ecap,in,n,NULL,COMPRESSION_LZMESH);
  uint16_t fo=rd16(enc0+7); size_t blen=(size_t)fo+10;
  // gap content sensitivity, exact dst (gap unparsed, but in look-ahead range)
  uint8_t pats[4]={0x00,0xFF,0xAA,0x55};
  for(int pi=0;pi<4;pi++){
    for(int G=1;G<=8;G+=7){
      size_t el2=blen+G+1; uint8_t *e2=malloc(el2);
      memcpy(e2,enc0,blen); memset(e2+blen,pats[pi],G); e2[el2-1]=0xFF;
      uint8_t *dx=malloc(n);
      size_t r=compression_decode_buffer(dx,n,e2,el2,NULL,COMPRESSION_LZMESH);
      int m=(r==n&&memcmp(dx,in,n)==0);
      printf("GAP-PAT %02X G=%d ret=%zu match=%d\n",pats[pi],G,r,m);
      free(e2);free(dx);
    }
  }
  // trail content sensitivity, big dst (trail unparsed, in remaining buffer)
  for(int pi=0;pi<4;pi++){
    size_t N=8, el2=e+N; uint8_t *e2=malloc(el2);
    memcpy(e2,enc0,e); memset(e2+e,pats[pi],N);
    uint8_t *db=malloc(n+100);
    size_t r=compression_decode_buffer(db,n+100,e2,el2,NULL,COMPRESSION_LZMESH);
    int m=(r==n&&memcmp(db,in,n)==0);
    printf("TRAIL-PAT-BIG %02X ret=%zu match=%d\n",pats[pi],r,m);
    free(e2);free(db);
  }
  // RAW guard at boundary
  {
    signal(SIGSEGV,h); signal(SIGBUS,h);
    long ps=getpagesize();
    size_t nr=10000; uint8_t *inr=malloc(nr);
    unsigned s=4242; for(size_t i=0;i<nr;i++){ s=s*1103515245+12345; inr[i]=(s>>16)&0xFF; }
    uint8_t *encr=malloc(nr+1024); size_t er=compression_encode_buffer(encr,nr+1024,inr,nr,NULL,COMPRESSION_LZMESH);
    uint8_t *map=mmap(NULL,ps*2,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANON,-1,0);
    if(map!=MAP_FAILED){
      mprotect(map+ps,ps,PROT_NONE);
      // RAW valid ending at boundary? er=10006 > ps=16384? No, 10006<16384, fits.
      if(er<(size_t)ps){
        uint8_t *base=map+ps-er; memcpy(base,encr,er);
        uint8_t *d=malloc(nr); f=0;
        if(sigsetjmp(jb,1)==0){
          size_t r=compression_decode_buffer(d,nr,base,er,NULL,COMPRESSION_LZMESH);
          int m=(r==nr&&memcmp(d,inr,nr)==0);
          printf("GUARD-RAW ret=%zu match=%d fault=%d\n",r,m,f);
        } else printf("GUARD-RAW FAULTED\n");
        free(d);
      } else printf("GUARD-RAW skip er=%zu ps=%ld\n",er,ps);
      // REPEAT empty-bs at boundary
      {
        size_t nrep=10000; uint8_t *inrep=malloc(nrep); memset(inrep,'A',nrep);
        uint8_t *encrep=malloc(1024); size_t erep=compression_encode_buffer(encrep,1024,inrep,nrep,NULL,COMPRESSION_LZMESH);
        uint8_t *base=map+ps-erep; memcpy(base,encrep,erep);
        uint8_t *d=malloc(nrep); f=0;
        if(sigsetjmp(jb,1)==0){
          size_t r=compression_decode_buffer(d,nrep,base,erep,NULL,COMPRESSION_LZMESH);
          int m=(r==nrep&&memcmp(d,inrep,nrep)==0);
          printf("GUARD-REPEAT e=%zu ret=%zu match=%d fault=%d\n",erep,r,m,f);
        } else printf("GUARD-REPEAT FAULTED\n");
        free(d);free(inrep);free(encrep);
      }
      mprotect(map+ps,ps,PROT_READ|PROT_WRITE); munmap(map,ps*2);
    }
    free(inr);free(encr);
    signal(SIGSEGV,SIG_DFL); signal(SIGBUS,SIG_DFL);
  }
  free(in);free(enc0);
  return 0;
}
