#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static size_t pm(uint8_t *a, uint8_t *b, size_t n){ size_t i=0; while(i<n && a[i]==b[i]) i++; return i; }
static void t(uint8_t *in, size_t inl, uint8_t *s, size_t cut, const char *cn, size_t cap, const char *kn){
  uint8_t *d=malloc(cap); memset(d,0xAA,cap);
  size_t r=compression_decode_buffer(d,cap,s,cut,NULL,COMPRESSION_LZMESH);
  int pok=(r<=cap&&r<=inl)?(r==0?-1:(memcmp(d,in,r)==0)):-2;
  size_t lim=cap<inl?cap:inl;
  printf("R CR2 cut=%s(%zu) cap=%s(%zu) ret=%zu mlen=%zu pok=%s\n",cn,cut,kn,cap,r,pm(d,in,lim),
    pok==-1?"n/a":pok==1?"Y":pok==-2?"RET>CP!":"N");
  free(d);
}
int main(void){
  static uint8_t inB[1000]; memset(inB,'A',1000);
  uint8_t eB[64]; size_t el=compression_encode_buffer(eB,sizeof eB,inB,1000,NULL,COMPRESSION_LZMESH);
  static uint8_t inS[1010]; memset(inS,'A',1000); memset(inS+1000,'Z',10);
  uint8_t s[42]; memcpy(s,eB,26);
  s[26]=0x00; s[27]=10; s[28]=0; s[29]=0; s[30]=0; memset(s+31,'Z',10); s[41]=0xFF;
  printf("eB=%zu\n",el);
  // cut27: raw tag only. cut30: partial raw header. cut31: full raw header, 0 payload. cut36: 5 payload.
  t(inS,1010,s,27,"rawTag",1000,"w1000"); t(inS,1010,s,27,"rawTag",1010,"exact"); t(inS,1010,s,27,"rawTag",5064,"huge");
  t(inS,1010,s,30,"rawHpart",1000,"w1000"); t(inS,1010,s,30,"rawHpart",1010,"exact"); t(inS,1010,s,30,"rawHpart",5064,"huge");
  t(inS,1010,s,31,"rawHfull",1000,"w1000"); t(inS,1010,s,31,"rawHfull",1010,"exact"); t(inS,1010,s,31,"rawHfull",5064,"huge");
  t(inS,1010,s,36,"rawPpart",1000,"w1000"); t(inS,1010,s,36,"rawPpart",1005,"w1005"); t(inS,1010,s,36,"rawPpart",1010,"exact"); t(inS,1010,s,36,"rawPpart",5064,"huge");
  return 0;
}
