#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static void usage(const char *a){ fprintf(stderr,"usage: %s <in> <out> [selector-hex] [decode-check:0/1]\n",a); }

int main(int argc, char **argv){
  if(argc<3){ usage(argv[0]); return 2; }
  const char *inpath=argv[1], *outpath=argv[2];
  unsigned sel=0xE05;
  if(argc>=4) sel=(unsigned)strtoul(argv[3],NULL,0);
  int docheck=1;
  if(argc>=5) docheck=atoi(argv[4]);
  FILE *f=fopen(inpath,"rb");
  if(!f){ perror("fopen in"); return 1; }
  fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
  if(n<0) n=0;
  uint8_t *in=(uint8_t*)malloc(n?n:1);
  if(n && fread(in,1,n,f)!=(size_t)n){ perror("fread"); return 1; }
  fclose(f);
  size_t enc_cap=(size_t)n+1024*1024+64;
  if(enc_cap<1024) enc_cap=1024;
  uint8_t *enc=(uint8_t*)malloc(enc_cap);
  size_t e=compression_encode_buffer(enc,enc_cap,in,(size_t)n,NULL,(compression_algorithm)sel);
  // e==0 can mean failure OR incompressible? record.
  FILE *g=fopen(outpath,"wb");
  if(!g){ perror("fopen out"); return 1; }
  if(e) fwrite(enc,1,e,g);
  fclose(g);
  size_t dsc=compression_decode_scratch_buffer_size((compression_algorithm)sel);
  size_t esc=compression_encode_scratch_buffer_size((compression_algorithm)sel);
  int ok=-1;
  size_t d=0;
  if(docheck && e>0){
    uint8_t *dec=(uint8_t*)malloc(n?n:1);
    d=compression_decode_buffer(dec,(size_t)n,enc,e,NULL,(compression_algorithm)sel);
    if(n==0) ok=(e==1 && enc[0]==0xFF)?1:0;
    else ok=(d==(size_t)n && memcmp(in,dec,n)==0)?1:0;
    free(dec);
  }
  // Also try decode with 0xE05 regardless of encode selector (selector-independence check)
  int ok05=-1; size_t d05=0;
  if(docheck && e>0 && sel!=0xE05){
    uint8_t *dec=(uint8_t*)malloc(n?n:1);
    d05=compression_decode_buffer(dec,(size_t)n,enc,e,NULL,(compression_algorithm)0xE05);
    ok05=(d05==(size_t)n && (n==0 || memcmp(in,dec,n)==0))?1:0;
    free(dec);
  }
  fprintf(stdout,"in=%ld enc=%zu dec=%zu match=%d dec05=%zu match05=%d dec_scratch=%zu enc_scratch=%zu sel=0x%x\n",
    n,e,d,ok,d05,ok05,dsc,esc,sel);
  free(in); free(enc);
  return 0;
}
