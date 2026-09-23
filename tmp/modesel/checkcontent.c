/* checkcontent — decode forged, compare to original input file. */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){
  // usage: ./checkcontent <forged> <orig_input> (cap = orig len)
  FILE*f=fopen(argv[1],"rb"); fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
  uint8_t *b=malloc(n); fread(b,1,n,f); fclose(f);
  FILE*g=fopen(argv[2],"rb"); fseek(g,0,SEEK_END); long m=ftell(g); fseek(g,0,SEEK_SET);
  uint8_t *orig=malloc(m>0?m:1); if(m>0) fread(orig,1,m,g); fclose(g);
  uint8_t *d=malloc(m>0?m:1);
  size_t r=compression_decode_buffer(d,m,b,n,NULL,(compression_algorithm)0xE05);
  int match=(r==(size_t)m)&&(m==0||memcmp(d,orig,m)==0);
  printf("forged=%s orig=%s cap=%ld ret=%zu match=%d\n",argv[1],argv[2],m,r,match);
  return 0;
}
