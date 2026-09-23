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

// returns decode result size; also fills match flag (1 if output equals orig)
static size_t try_decode(const uint8_t *enc, size_t elen, uint8_t *dec, size_t dcap,
                         const uint8_t *orig, size_t n, int *match){
  size_t d=compression_decode_buffer(dec,dcap,enc,elen,NULL,COMPRESSION_LZMESH);
  *match = (d==n && n<=dcap && memcmp(dec,orig,n)==0);
  return d;
}

int main(void){
  // Build 3 corpus streams:
  // A: HUFFMAN single-block (az, n=10000)
  // B: HUFFMAN multi-block (az, n=60000)
  // C: RAW/REPEAT-only: run 'A'*10000 (empty bitstream) + incompressible raw
  struct { const char *name; int kind; size_t n; unsigned seed; } cases[]={
    {"HUFF-1BLK",4,10000,999},
    {"HUFF-3BLK",4,60000,999},
    {"REPEAT-EMPTY-BS",0,10000,0},
    {"RAW-INCOMP",-1,10000,0}, // random bytes -> raw block
  };
  for(unsigned ci=0;ci<sizeof(cases)/sizeof(cases[0]);ci++){
    const char *nm=cases[ci].name; size_t n=cases[ci].n;
    uint8_t *in=malloc(n);
    if(cases[ci].kind==0) memset(in,'A',n);
    else if(cases[ci].kind==4) gen_az(in,n,cases[ci].seed);
    else { unsigned s=4242; for(size_t i=0;i<n;i++){ s=s*1103515245+12345; in[i]=(s>>16)&0xFF; } }
    size_t ecap=n+65536+1024;
    uint8_t *enc=malloc(ecap+32);
    uint8_t *dec=malloc(n?n:1);
    size_t e=compression_encode_buffer(enc,ecap,in,n,NULL,COMPRESSION_LZMESH);
    printf("=== %s n=%zu enc=%zu\n",nm,n,e);
    if(e==0){ printf("  encode FAIL\n"); free(in);free(enc);free(dec); continue; }
    // framing summary: find last block start + footer
    // quick walk to last block
    size_t pos=0,last_start=0,last_blen=0,last_bo=0,last_fo=0; uint8_t last_tag=0;
    while(1){
      uint8_t t=enc[pos];
      if(t==0xFF) break;
      last_start=pos; last_tag=t;
      if(t==0x00){ uint32_t ds=rd32(enc+pos+1); last_blen=5+ds; last_bo=last_fo=0; pos+=last_blen; }
      else if(t==0x01){ uint32_t ds=rd32(enc+pos+1); uint16_t bo=rd16(enc+pos+5),fo=rd16(enc+pos+7);
        (void)ds; last_bo=bo; last_fo=fo; last_blen=(size_t)fo+10; pos+=last_blen; }
      else break;
    }
    size_t ffpos=pos;
    printf("  lastblk@%zu tag=0x%02x blen=%zu bo=%zu fo=%zu ffpos=%zu endok=%d\n",
      last_start,last_tag,last_blen,last_bo,last_fo,ffpos,(int)(ffpos+1==e));
    size_t k_bs = 0, k_blk=0; // for last block
    if(last_tag==0x01){ k_bs = e-(last_start+last_fo); k_blk = e-(last_start+last_blen); }
    else { k_blk = e-(last_start+last_blen); }
    printf("  k_blk=%zu k_bs=%zu (baseline, Ntrail=0)\n",k_blk,k_bs);

    // Exp1: N trailing bytes 0..12 after ff, content zeros vs 0xAA
    for(int N=0;N<=12;N++){
      for(int pat=0;pat<2;pat++){
        size_t el2=e+N;
        uint8_t *e2=malloc(el2);
        memcpy(e2,enc,e);
        memset(e2+e, pat?0xAA:0x00, N);
        int m=0;
        // need dec buffer sized n
        memset(dec,0xCC,n);
        size_t d=try_decode(e2,el2,dec,n,in,n,&m);
        printf("  TRAIL N=%2d pat=%s elen=%zu dec_ret=%zu match=%d %s\n",
          N, pat?"AA":"00", el2, d, m, (d==n&&m)?"ACCEPT":(d==0?"REJECT0":(d==n?"LENOK-DIFF":"PARTIAL?")));
        free(e2);
      }
    }
    // Exp1b: content sensitivity with random trailing (N=8), 4 trials
    for(int t=0;t<4;t++){
      size_t N=8, el2=e+N;
      uint8_t *e2=malloc(el2); memcpy(e2,enc,e);
      unsigned s=1000+t*77; for(size_t i=0;i<N;i++){ s=s*1103515245+12345; e2[e+i]=(s>>16)&0xFF; }
      int m=0; size_t d=try_decode(e2,el2,dec,n,in,n,&m);
      printf("  TRAIL-RAND trial=%d elen=%zu dec_ret=%zu match=%d\n",t,el2,d,m);
      free(e2);
    }
    // Exp2: truncation: cut T bytes off end (T=0..12), incl removing ff
    for(int T=0;T<=12;T++){
      if((size_t)T>e) break;
      size_t el2=e-T;
      int m=0;
      size_t d=try_decode(enc,el2,dec,n,in,n,&m);
      // compute k for last block under truncation (may cut into block)
      printf("  TRUNC T=%2d elen=%zu dec_ret=%zu match=%d %s\n",T,el2,d,m,
        (d==n&&m)?"ACCEPT":(d==0?"REJECT0":(d==n?"LENOK-DIFF":"PARTIAL")));
    }
    // Exp2b: k sweep keeping ff valid: strip N bytes from *before* ff? i.e., truncate block tail
    // then re-append ff. This shortens footer/index region while keeping terminator.
    // For COMP last block: remove J bytes from end of block (J=0..12), then append ff.
    // elen = last_start+last_blen-J+1. k_blk=1 always, k_bs=11-J.
    if(last_tag==0x01){
      for(int J=0;J<=12;J++){
        if((size_t)J>=last_blen) break;
        size_t el2=last_start+last_blen-(size_t)J+1;
        uint8_t *e2=malloc(el2);
        memcpy(e2,enc,last_start+last_blen-(size_t)J);
        e2[el2-1]=0xFF;
        int m=0;
        size_t d=try_decode(e2,el2,dec,n,in,n,&m);
        long kbs2=(long)last_fo+10-(long)J+1-10; // = 11-J? check: e2-(last_start+fo)= blen-J+1-fo = 11-J
        // = (last_blen - J +1) - fo
        printf("  CUTBK J=%2d elen=%zu k_bs=%ld dec_ret=%zu match=%d %s\n",J,el2,kbs2,d,m,
          (d==n&&m)?"ACCEPT":(d==0?"REJECT0":(d==n?"LENOK-DIFF":"PARTIAL")));
        free(e2);
      }
    } else {
      // raw last block: same cutback
      for(int J=0;J<=12;J++){
        if((size_t)J>=last_blen) break;
        size_t el2=last_start+last_blen-(size_t)J+1;
        uint8_t *e2=malloc(el2);
        memcpy(e2,enc,last_start+last_blen-(size_t)J);
        e2[el2-1]=0xFF;
        int m=0;
        size_t d=try_decode(e2,el2,dec,n,in,n,&m);
        printf("  CUTBK-RAW J=%2d elen=%zu dec_ret=%zu match=%d %s\n",J,el2,d,m,
          (d==n&&m)?"ACCEPT":(d==0?"REJECT0":(d==n?"LENOK-DIFF":"PARTIAL")));
        free(e2);
      }
    }
    free(in);free(enc);free(dec);
  }
  return 0;
}
