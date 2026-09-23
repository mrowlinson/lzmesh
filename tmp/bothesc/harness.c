/* bothesc harness: black-box Apple decoder via dlopen */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((int)0xE05)
#endif
typedef size_t (*decode_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
static void hexdump(const uint8_t *b, size_t n) {
  for (size_t i=0;i<n;i++) {
    printf("%02x", b[i]);
    if (i+1<n) printf(" ");
  }
  printf("\n");
}
int main(int argc, char **argv) {
  if (argc<3) {
    fprintf(stderr,"usage: %s <input.bin> <dst_cap> [dylib] [algo]\n",argv[0]);
    return 2;
  }
  const char *inpath=argv[1];
  size_t cap=(size_t)strtoul(argv[2],0,0);
  const char *dylib = argc>=4?argv[3]:"/usr/lib/libcompression.dylib";
  int algo = argc>=5?(int)strtoul(argv[4],0,0):COMPRESSION_LZMESH;
  FILE *f=fopen(inpath,"rb");
  if(!f){perror("fopen");return 2;}
  fseek(f,0,SEEK_END); long sz=ftell(f); fseek(f,0,SEEK_SET);
  uint8_t *src=malloc(sz?sz:1);
  if(sz>0 && fread(src,1,sz,f)!=(size_t)sz){perror("fread");return 2;}
  fclose(f);
  void *h=dlopen(dylib,RTLD_NOW);
  if(!h){fprintf(stderr,"dlopen fail %s: %s\n",dylib,dlerror());return 2;}
  decode_fn dec=(decode_fn)dlsym(h,"compression_decode_buffer");
  if(!dec){fprintf(stderr,"dlsym fail: %s\n",dlerror());return 2;}
  uint8_t *dst=malloc(cap?cap:1);
  memset(dst,0xAA,cap?cap:1);
  size_t r=dec(dst,cap,src,(size_t)sz,NULL,algo);
  printf("ret=%zu cap=%zu src=%ld\n",r,cap,sz);
  if(r>0 && r<=cap){
    size_t lim=r>256?256:r;
    printf("out_hex_first%zu=",lim);
    hexdump(dst,lim);
    if(r>256){printf("out_hex_last16=");hexdump(dst+r-16,16);}
    /* printable prefix */
    printf("out_ascii_first%zu=",lim);
    for(size_t i=0;i<lim;i++){uint8_t c=dst[i]; putchar((c>=32&&c<127)?c:'.');}
    printf("\n");
  } else if(r>cap){
    printf("OVERFLOW ret>cap\n");
  } else {
    printf("REJECT ret=0\n");
  }
  free(src); free(dst);
  dlclose(h);
  return 0;
}
