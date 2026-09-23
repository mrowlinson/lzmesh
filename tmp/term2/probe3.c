#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint64_t xs=0;
static uint64_t nextr(void){ xs^=xs<<13; xs^=xs>>7; xs^=xs<<17; return xs; }
static size_t prefix_match(uint8_t *a, uint8_t *b, size_t n){ size_t i=0; while(i<n && a[i]==b[i]) i++; return i; }
static void trial(const char *id, uint8_t *in, size_t inlen, uint8_t *enc, size_t cut,
                  const char *cutname, const char *capname, size_t cap){
  uint8_t *dst=malloc(cap?cap:1);
  memset(dst,0xAA,cap?cap:1);
  size_t ret=compression_decode_buffer(dst,cap,enc,cut,NULL,COMPRESSION_LZMESH);
  int pok=-1; size_t mlen=0;
  if(cap>0){
    if(ret<=cap && ret<=inlen) pok=(ret==0)?-1:(memcmp(dst,in,ret)==0);
    else if(ret<=cap && ret>inlen) pok=(memcmp(dst,in,inlen)==0)?2:0;
    else pok=-2;
    size_t lim=cap<inlen?cap:inlen;
    mlen=prefix_match(dst,in,lim);
  }
  const char *ps=pok==-1?"n/a":pok==1?"Y":pok==2?"Y+extra":pok==-2?"RET>CP!":"N";
  printf("R %s cut=%s(%zu) cap=%s(%zu) ret=%zu mlen=%zu pok=%s\n",id,cutname,cut,capname,cap,ret,mlen,ps);
  free(dst);
}
int main(void){
  // B1K block
  static uint8_t inB[1000]; memset(inB,'A',sizeof inB);
  uint8_t eB[4096]; size_t eBl=compression_encode_buffer(eB,sizeof eB,inB,sizeof inB,NULL,COMPRESSION_LZMESH);
  printf("B1K enclen=%zu\n",eBl); // expect 27, block=26
  // 1. B1K block + 1 trailing 0x00
  { uint8_t s[27]; memcpy(s,eB,26); s[26]=0x00;
    trial("B+1B",inB,1000,s,27,"trail1","exact",1000);
    trial("B+1B",inB,1000,s,27,"trail1","plus1",1001);
    trial("B+1B",inB,1000,s,27,"trail1","half",500);
    trial("B+1B",inB,1000,s,27,"trail1","huge",5024); }
  // 2. B1K block + 8 zero bytes
  { uint8_t s[34]; memcpy(s,eB,26); memset(s+26,0,8);
    trial("B+8B",inB,1000,s,34,"trail8","exact",1000);
    trial("B+8B",inB,1000,s,34,"trail8","plus1",1001);
    trial("B+8B",inB,1000,s,34,"trail8","half",500);
    trial("B+8B",inB,1000,s,34,"trail8","huge",5024); }
  // M1 block0 slice
  size_t n=500000; uint8_t *inM=malloc(n); xs=11; for(size_t i=0;i<n;i++) inM[i]='A'+(nextr()%4);
  size_t ec=n+65536; uint8_t *enc=malloc(ec); size_t e=compression_encode_buffer(enc,ec,inM,n,NULL,COMPRESSION_LZMESH);
  // find block0 end: tag 01, fo at 7
  uint16_t fo=(uint16_t)enc[7]|((uint16_t)enc[8]<<8); size_t b0e=fo+10;
  uint32_t d0=(uint32_t)enc[1]|((uint32_t)enc[2]<<8)|((uint32_t)enc[3]<<16)|((uint32_t)enc[4]<<24);
  printf("M1 enclen=%zu b0end=%zu d0=%u\n",e,b0e,d0);
  // 3. blk0 + 1B
  { uint8_t *s=malloc(b0e+1); memcpy(s,enc,b0e); s[b0e]=0x00;
    trial("M1b0+1B",inM,n,s,b0e+1,"trail1","dec0",d0);
    trial("M1b0+1B",inM,n,s,b0e+1,"trail1","dec0+1",d0+1);
    trial("M1b0+1B",inM,n,s,b0e+1,"trail1","half0",d0/2);
    trial("M1b0+1B",inM,n,s,b0e+1,"trail1","huge",n*4+1024);
    free(s); }
  // 4. blk0 + 8B
  { uint8_t *s=malloc(b0e+8); memcpy(s,enc,b0e); memset(s+b0e,0,8);
    trial("M1b0+8B",inM,n,s,b0e+8,"trail8","dec0",d0);
    trial("M1b0+8B",inM,n,s,b0e+8,"trail8","dec0+1",d0+1);
    trial("M1b0+8B",inM,n,s,b0e+8,"trail8","half0",d0/2);
    trial("M1b0+8B",inM,n,s,b0e+8,"trail8","huge",n*4+1024);
    free(s); }
  // 5. mid-raw cap==available: R100K slice
  { size_t nr=100000; uint8_t *inR=malloc(nr); xs=33; for(size_t i=0;i<nr;i++) inR[i]=(uint8_t)nextr();
    size_t ecr=nr+65536; uint8_t *encR=malloc(ecr); size_t er=compression_encode_buffer(encR,ecr,inR,nr,NULL,COMPRESSION_LZMESH);
    printf("R100K enclen=%zu\n",er);
    trial("Rmid",inR,nr,encR,50002,"midB0","avail",49997);
    trial("Rmid",inR,nr,encR,50002,"midB0","avail-1",49996);
    free(encR);free(inR); }
  // 6. M1 blk3end + decodable-prefix cap: need ends; recompute walk quickly
  { size_t pos=0; size_t ends[16]; int nb=0;
    while(pos<e && nb<16){ uint8_t t=enc[pos]; if(t==0xFF) break;
      if(t==0x00){ uint32_t d=(uint32_t)enc[pos+1]|((uint32_t)enc[pos+2]<<8)|((uint32_t)enc[pos+3]<<16)|((uint32_t)enc[pos+4]<<24); ends[nb++]=pos+5+d; pos+=5+d; }
      else { uint16_t f=(uint16_t)enc[pos+7]|((uint16_t)enc[pos+8]<<8); ends[nb++]=pos+f+10; pos+=f+10; } }
    printf("M1 nblocks=%d ends3=%zu\n",nb,ends[3]);
    trial("M1b3e",inM,n,enc,ends[3],"blk3end","decpre",134226);
    free(enc);free(inM); }
  // 7. splice C+R: B1K block + raw(Z*10) + FF; expect 1000A+10Z
  { static uint8_t inS[1010]; memset(inS,'A',1000); memset(inS+1000,'Z',10);
    uint8_t s[26+15+1]; memcpy(s,eB,26);
    s[26]=0x00; s[27]=10; s[28]=0; s[29]=0; s[30]=0; memset(s+31,'Z',10); s[41]=0xFF;
    trial("CR-splice",inS,1010,s,42,"full","exact",1010);
    trial("CR-splice",inS,1010,s,42,"full","half",505);
    trial("CR-splice",inS,1010,s,41,"missFF","exact",1010);
    trial("CR-splice",inS,1010,s,41,"missFF","huge",5064);
    trial("CR-splice",inS,1010,s,26,"blk0end","exact",1010);
    trial("CR-splice",inS,1010,s,26,"blk0end","prefix",1000);
    trial("CR-splice",inS,1010,s,26,"blk0end","half",505); }
  // 8. splice R+C single: raw(H*100)+B1K block+FF; expect 100H+1000A if accepted
  { static uint8_t inS2[1100]; memset(inS2,'H',100); memset(inS2+100,'A',1000);
    uint8_t s[105+26+1]; s[0]=0x00; s[1]=100; s[2]=0; s[3]=0; s[4]=0; memset(s+5,'H',100);
    memcpy(s+105,eB,26); s[131]=0xFF;
    trial("RC-splice",inS2,1100,s,132,"full","exact",1100);
    trial("RC-splice",inS2,1100,s,132,"full","huge",5424); }
  return 0;
}
