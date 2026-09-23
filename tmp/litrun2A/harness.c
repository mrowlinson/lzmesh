/* litrun2A harness: dlopen TARGET_DYLIB, call compression_decode_buffer */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef size_t (*dec_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,int);
int main(int argc,char**argv){
  if(argc<3){fprintf(stderr,"usage: %s <in.bin> <dstcap> [dylib]\n",argv[0]);return 2;}
  const char* inpath=argv[1];
  size_t dstcap=(size_t)strtoul(argv[2],0,10);
  const char* dylib=NULL;
  if(argc>=4) dylib=argv[3];
  else dylib=getenv("TARGET_DYLIB");
  if(!dylib||!dylib[0]) dylib="/usr/lib/libcompression.dylib";
  FILE*f=fopen(inpath,"rb");
  if(!f){perror("fopen in");return 3;}
  fseek(f,0,SEEK_END); long slen=ftell(f); fseek(f,0,SEEK_SET);
  uint8_t*src=(uint8_t*)malloc(slen>0?slen:1);
  if(slen>0&&fread(src,1,slen,f)!=(size_t)slen){perror("fread");return 4;}
  fclose(f);
  void*h=dlopen(dylib,RTLD_NOW);
  if(!h){fprintf(stderr,"dlopen fail %s: %s\n",dylib,dlerror());return 5;}
  dec_fn dec=(dec_fn)dlsym(h,"compression_decode_buffer");
  if(!dec){fprintf(stderr,"dlsym fail: %s\n",dlerror());return 6;}
  uint8_t*dst=(uint8_t*)malloc(dstcap>0?dstcap:1);
  memset(dst,0xCC,dstcap>0?dstcap:1);
  size_t ret=dec(dst,dstcap,src,(size_t)slen,NULL,0xE05);
  printf("ret=%zu srclen=%ld dstcap=%zu dylib=%s\n",ret,slen,dstcap,dylib);
  /* fnv1a of returned prefix for log */
  unsigned long long fnv=1469598103934665603ULL;
  for(size_t i=0;i<ret&&i<dstcap;i++){fnv^=dst[i];fnv*=1099511628211ULL;}
  printf("fnv=%016llx\n",fnv);
  /* first 16 out bytes */
  printf("outhead=");
  for(size_t i=0;i<ret&&i<16;i++) printf("%02x",dst[i]);
  printf("\n");
  free(src); free(dst);
  return 0;
}
