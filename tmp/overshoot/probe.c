/* probe.c — own dlopen harness, no link, no sibling read */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>
typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);
static void *readfile(const char *p,size_t *n){
  FILE *f=fopen(p,"rb"); if(!f){perror(p);exit(1);}
  fseek(f,0,SEEK_END); long s=ftell(f); fseek(f,0,SEEK_SET);
  uint8_t *b=malloc(s?s:1); if(s&&fread(b,1,s,f)!=(size_t)s){perror("read");exit(1);}
  fclose(f); *n=s; return b;
}
int main(int argc,char **argv){
  if(argc!=4){fprintf(stderr,"usage: %s in.bin out.lz alghex\n",argv[0]);return 2;}
  size_t n; uint8_t *in=readfile(argv[1],&n);
  unsigned alg; sscanf(argv[3],"%x",&alg);
  void *h=dlopen("/usr/lib/libcompression.dylib",RTLD_NOW);
  if(!h){fprintf(stderr,"dlopen fail %s\n",dlerror());return 1;}
  enc_fn E=dlsym(h,"compression_encode_buffer");
  dec_fn D=dlsym(h,"compression_decode_buffer");
  sz_fn ES=dlsym(h,"compression_encode_scratch_buffer_size");
  sz_fn DS=dlsym(h,"compression_decode_scratch_buffer_size");
  if(!E||!D||!ES||!DS){fprintf(stderr,"dlsym fail\n");return 1;}
  size_t esz=ES((compression_algorithm)alg), dsz=DS((compression_algorithm)alg);
  void *escr=esz?malloc(esz):NULL, *dscr=dsz?malloc(dsz):NULL;
  size_t enc_cap=n+65536+1024;
  uint8_t *enc=malloc(enc_cap);
  size_t e=E(enc,enc_cap,in,n,escr,(compression_algorithm)alg);
  if(!e){printf("enc=0 dec=0 match=0 enc_scratch=%zu dec_scratch=%zu\n",esz,dsz);return 0;}
  FILE *f=fopen(argv[2],"wb"); fwrite(enc,1,e,f); fclose(f);
  uint8_t *dec=malloc(n?n:1);
  size_t d=D(dec,n,enc,e,dscr,(compression_algorithm)alg);
  int m=(d==n&&memcmp(in,dec,n)==0);
  printf("enc=%zu dec=%zu match=%d enc_scratch=%zu dec_scratch=%zu\n",e,d,m,esz,dsz);
  return 0;
}
