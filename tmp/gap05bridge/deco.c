// deco.c — overlap probe. dst = src+K. usage: deco stream.bin expected.bin K
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(int a,char**v){
 FILE*f=fopen(v[1],"rb");fseek(f,0,SEEK_END);long sn=ftell(f);fseek(f,0,SEEK_SET);
 FILE*g=fopen(v[2],"rb");fseek(g,0,SEEK_END);long en=ftell(g);fseek(g,0,SEEK_SET);
 long K=atol(v[3]);
 uint8_t*buf=malloc(sn+en+64); fread(buf,1,sn,f); fclose(f);
 uint8_t*exp=malloc(en); fread(exp,1,en,g); fclose(g);
 uint8_t*dst=buf+K;
 size_t ds=compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
 uint8_t*scr=calloc(1,ds);
 size_t r=compression_decode_buffer(dst,en,buf,sn,scr,COMPRESSION_LZMESH);
 int mok=(r==(size_t)en&&memcmp(dst,exp,en)==0);
 printf("overlap K=%ld ret=%zu exp=%ld mok=%s\n",K,r,en,mok?"PASS":"FAIL");
 return 0;
}
