#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){
  FILE*f=fopen(argv[2],"rb"); fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
  uint8_t *in=malloc(n>0?n:1); if(n>0) fread(in,1,n,f); fclose(f);
  unsigned sel; sscanf(argv[1],"%x",&sel);
  size_t cap=n+70000; uint8_t *enc=malloc(cap);
  size_t e=compression_encode_buffer(enc,cap,in,n,NULL,(compression_algorithm)sel);
  printf("enc=%zu\n",e);
  for(size_t i=0;i<e;i++){printf("%02x",enc[i]); if((i+1)%32==0) printf("\n"); else if((i+1)%4==0) printf(" ");}
  printf("\n");
  return 0;
}
