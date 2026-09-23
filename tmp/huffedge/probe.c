/* huffedge probe - own harness, live host codec */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static void usage(void){fprintf(stderr,"usage: probe enc <in> <out> [level 0|1|5|9]\n       probe dec <in> <out>\n       probe sizes\n");exit(2);}
static uint8_t *readfile(const char *p,size_t *n){
  FILE *f=fopen(p,"rb"); if(!f){perror(p);exit(1);}
  fseek(f,0,SEEK_END); long s=ftell(f); fseek(f,0,SEEK_SET);
  if(s<0)s=0; uint8_t *b=malloc(s>0?s:1); if(!b){perror("malloc");exit(1);}
  if(s>0 && fread(b,1,s,f)!=(size_t)s){perror("fread");exit(1);}
  fclose(f); *n=(size_t)s; return b;
}
static void writefile(const char *p,uint8_t *b,size_t n){
  FILE *f=fopen(p,"wb"); if(!f){perror(p);exit(1);}
  if(n>0 && fwrite(b,1,n,f)!=n){perror("fwrite");exit(1);}
  fclose(f);
}
int main(int argc,char **argv){
  if(argc<2)usage();
  if(!strcmp(argv[1],"sizes")){
    printf("dec_scratch=%zu enc_scratch=%zu\n",
      compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
      compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    return 0;
  }
  if(!strcmp(argv[1],"enc")){
    if(argc<4)usage();
    size_t in_n; uint8_t *in=readfile(argv[2],&in_n);
    int level=5; if(argc>=5)level=atoi(argv[4]);
    compression_algorithm algo=(compression_algorithm)(0xE00|level);
    size_t out_cap=in_n+1024+16; if(out_cap<1024)out_cap=1024;
    /* multi-block streams can exceed in+6 transiently? give headroom */
    if(in_n>1000000)out_cap=in_n+65536;
    uint8_t *out=malloc(out_cap);
    size_t e=compression_encode_buffer(out,out_cap,in,in_n,NULL,algo);
    fprintf(stderr,"enc level=%d in=%zu out=%zu\n",level,in_n,e);
    if(e>0)writefile(argv[3],out,e);
    else fprintf(stderr,"encode returned 0\n");
    printf("%zu\n",e);
    return 0;
  }
  if(!strcmp(argv[1],"dec")){
    if(argc<4)usage();
    size_t in_n; uint8_t *in=readfile(argv[2],&in_n);
    size_t out_cap=64*1024*1024;
    uint8_t *out=malloc(out_cap);
    size_t d=compression_decode_buffer(out,out_cap,in,in_n,NULL,COMPRESSION_LZMESH);
    fprintf(stderr,"dec in=%zu out=%zu\n",in_n,d);
    if(d>0)writefile(argv[3],out,d);
    printf("%zu\n",d);
    return 0;
  }
  usage(); return 2;
}
