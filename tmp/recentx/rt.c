
#include <compression.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int a,char**v){
 FILE*f=fopen(v[1],"rb"); fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
 unsigned char*in=malloc(n>0?n:1); if(n>0)fread(in,1,n,f); fclose(f);
 size_t cap=n+1024*1024; unsigned char*enc=malloc(cap);
 size_t e=compression_encode_buffer(enc,cap,in,n,NULL,0xE05);
 FILE*g=fopen(v[2],"wb"); fwrite(enc,1,e,g); fclose(g);
 printf("enc=%zu\n",e);
 // roundtrip
 unsigned char*dec=malloc(n>0?n:1);
 size_t d=compression_decode_buffer(dec,n,enc,e,NULL,0xE05);
 printf("dec=%zu match=%d\n",d,d==(size_t)n && memcmp(in,dec,n)==0);
 return 0;
}