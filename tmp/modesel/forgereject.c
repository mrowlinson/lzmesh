/* modesel forgereject — decode forged buffers, report return.
 * Usage: ./forgereject <forged_file> <dst_capacity>
 * Tries decode with 0xE05, reports bytes returned.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(int argc,char**argv){
  if(argc<3){fprintf(stderr,"usage: %s forged cap\n",argv[0]);return 2;}
  FILE*f=fopen(argv[1],"rb"); if(!f){perror("fopen");return 2;}
  fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
  uint8_t *b=malloc(n>0?n:1); if(n>0) fread(b,1,n,f); fclose(f);
  size_t cap=(size_t)atol(argv[2]);
  uint8_t *d=malloc(cap>0?cap:1);
  size_t r=compression_decode_buffer(d,cap>0?cap:1,b,n,NULL,COMPRESSION_LZMESH);
  printf("FORGED src=%ld cap=%zu ret=%zu\n",n,cap,r);
  return 0;
}
