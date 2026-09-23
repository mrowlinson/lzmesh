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

static void gen_az(uint8_t *b, size_t n, unsigned seed){
  unsigned s=seed;
  for(size_t i=0;i<n;i++){ s=s*1103515245+12345; b[i]='a'+((s>>16)%26); }
}

int main(void){
  // A: HUFF single block n=10000
  size_t n=10000;
  uint8_t *in=malloc(n); gen_az(in,n,999);
  size_t ecap=n+65536+1024;
  uint8_t *enc0=malloc(ecap);
  size_t e=compression_encode_buffer(enc0,ecap,in,n,NULL,COMPRESSION_LZMESH);
  printf("enc=%zu\n",e);
  uint8_t *dec=malloc(n+256);

  // T1: N trail 0..32, zeros
  for(int N=0;N<=32;N++){
    size_t el2=e+N; uint8_t *e2=malloc(el2); memcpy(e2,enc0,e); memset(e2+e,0,N);
    size_t d=compression_decode_buffer(dec,n,e2,el2,NULL,COMPRESSION_LZMESH);
    int m=(d==n&&memcmp(dec,in,n)==0);
    printf("TRAILZ N=%d ret=%zu match=%d %s\n",N,d,m,(d==n&&m)?"ACCEPT":"?");
    free(e2);
  }
  // T2: trail content = 0xFF bytes (extra END markers)
  for(int N=1;N<=4;N++){
    size_t el2=e+N; uint8_t *e2=malloc(el2); memcpy(e2,enc0,e); memset(e2+e,0xFF,N);
    size_t d=compression_decode_buffer(dec,n,e2,el2,NULL,COMPRESSION_LZMESH);
    int m=(d==n&&memcmp(dec,in,n)==0);
    printf("TRAILFF N=%d ret=%zu match=%d %s\n",N,d,m,(d==n&&m)?"ACCEPT":"?");
    free(e2);
  }
  // T3: append second valid stream after ff (should ignore tail)
  {
    size_t el2=e+e; uint8_t *e2=malloc(el2); memcpy(e2,enc0,e); memcpy(e2+e,enc0,e);
    size_t d=compression_decode_buffer(dec,n,e2,el2,NULL,COMPRESSION_LZMESH);
    int m=(d==n&&memcmp(dec,in,n)==0);
    printf("APPEND2 ret=%zu match=%d %s\n",d,m,(d==n&&m)?"ACCEPT-IGNORES-TAIL":"?");
    free(e2);
  }
  // T4: trunc T=1 with oversized dst (n+100) and undersized (n-1)
  for(int T=0;T<=2;T++){
    size_t el2=e-T;
    size_t dcap_big=n+100, dcap_small=n-1;
    uint8_t *db=malloc(dcap_big), *ds=malloc(dcap_small);
    size_t dbig=compression_decode_buffer(db,dcap_big,enc0,el2,NULL,COMPRESSION_LZMESH);
    size_t dsmall=compression_decode_buffer(ds,dcap_small,enc0,el2,NULL,COMPRESSION_LZMESH);
    printf("TRUNC-DC T=%d big_ret=%zu small_ret=%zu\n",T,dbig,dsmall);
    free(db);free(ds);
  }
  // T5: RAW stream trunc with oversized dst
  {
    size_t nr=10000; uint8_t *inr=malloc(nr);
    unsigned s=4242; for(size_t i=0;i<nr;i++){ s=s*1103515245+12345; inr[i]=(s>>16)&0xFF; }
    uint8_t *encr=malloc(nr+1024); size_t er=compression_encode_buffer(encr,nr+1024,inr,nr,NULL,COMPRESSION_LZMESH);
    printf("raw enc=%zu\n",er);
    for(int T=0;T<=2;T++){
      size_t el2=er-T;
      uint8_t *db=malloc(nr+100);
      size_t dbig=compression_decode_buffer(db,nr+100,encr,el2,NULL,COMPRESSION_LZMESH);
      size_t dexact=compression_decode_buffer(db,nr,encr,el2,NULL,COMPRESSION_LZMESH);
      printf("RAW-TRUNC-DC T=%d big100_ret=%zu exact_ret=%zu\n",T,dbig,dexact);
      free(db);
    }
    free(inr);free(encr);
  }
  // T6: guard page - place valid HUFF stream ending exactly at page boundary, decode
  {
    signal(SIGSEGV,h); signal(SIGBUS,h);
    long ps=getpagesize();
    size_t pages=2;
    uint8_t *map=mmap(NULL,ps*pages,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANON,-1,0);
    if(map==MAP_FAILED){ printf("mmap fail\n"); }
    else {
      // protect second page
      mprotect(map+ps,ps,PROT_NONE);
      // copy enc0 so it ends at map+ps (boundary)
      if(e < (size_t)ps){
        uint8_t *base=map+ps-e;
        memcpy(base,enc0,e);
        uint8_t *dec2=malloc(n);
        faulted=0;
        if(sigsetjmp(jb,1)==0){
          size_t d=compression_decode_buffer(dec2,n,base,e,NULL,COMPRESSION_LZMESH);
          int m=(d==n&&memcmp(dec2,in,n)==0);
          printf("GUARD-HUFF end-at-boundary ret=%zu match=%d fault=%d %s\n",d,m,faulted,(d==n&&m&&!faulted)?"ACCEPT-NOFAULT":"?");
        } else {
          printf("GUARD-HUFF end-at-boundary FAULTED (over-read past input end)\n");
        }
        free(dec2);
        // same but with 8 trailing zeros still within page (end 8 before boundary)
        if(e+8<(size_t)ps){
          uint8_t *base2=map+ps-(e+8);
          memcpy(base2,enc0,e); memset(base2+e,0,8);
          uint8_t *dec3=malloc(n);
          faulted=0;
          if(sigsetjmp(jb,1)==0){
            size_t d=compression_decode_buffer(dec3,n,base2,e+8,NULL,COMPRESSION_LZMESH);
            int m=(d==n&&memcmp(dec3,in,n)==0);
            printf("GUARD-HUFF 8trail ret=%zu match=%d fault=%d\n",d,m,faulted);
          } else printf("GUARD-HUFF 8trail FAULTED\n");
          free(dec3);
        }
      } else printf("GUARD skip: enc %zu >= pagesize %ld\n",e,ps);
      mprotect(map+ps,ps,PROT_READ|PROT_WRITE);
      munmap(map,ps*pages);
    }
    signal(SIGSEGV,SIG_DFL); signal(SIGBUS,SIG_DFL);
  }
  // T7: empty input stream (just ff) + trailing
  {
    uint8_t ff=0xFF;
    uint8_t *db=malloc(16);
    for(int N=0;N<=4;N++){
      size_t el2=1+N; uint8_t *e2=malloc(el2); e2[0]=0xFF; memset(e2+1,0x41,N);
      size_t d=compression_decode_buffer(db,16,e2,el2,NULL,COMPRESSION_LZMESH);
      printf("EMPTY-TRAIL N=%d ret=%zu (expect 0)\n",N,d);
      free(e2);
    }
    // empty with no bytes?
    size_t d0=compression_decode_buffer(db,16,NULL,0,NULL,COMPRESSION_LZMESH);
    printf("EMPTY-ZERO ret=%zu\n",d0);
    free(db);
  }
  free(in);free(enc0);free(dec);
  return 0;
}
