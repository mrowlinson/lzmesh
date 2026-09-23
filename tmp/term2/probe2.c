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
static uint32_t rd32le(uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint16_t rd16le(uint8_t *p){ return (uint16_t)p[0]|((uint16_t)p[1]<<8); }
static void wr32le(uint8_t *p,uint32_t v){ p[0]=v;p[1]=v>>8;p[2]=v>>16;p[3]=v>>24; }
static int walk(uint8_t *s, size_t n, size_t *ends, int maxends, size_t *endpos, size_t *dec_sum){
  size_t pos=0; int nb=0; size_t ds=0;
  while(pos<n){
    uint8_t tag=s[pos];
    if(tag==0xFF){ *endpos=pos; *dec_sum=ds; return nb; }
    else if(tag==0x00){ if(pos+5>n) return -1; uint32_t d=rd32le(s+pos+1); ds+=d; if(nb<maxends) ends[nb]=pos+5+d; nb++; pos+=5+d; }
    else if(tag==0x01){ if(pos+9>n) return -1; uint32_t d=rd32le(s+pos+1); uint16_t fo=rd16le(s+pos+7); ds+=d; if(nb<maxends) ends[nb]=pos+fo+10; nb++; pos+=fo+10; }
    else return -2;
    if(pos>n) return -3;
  }
  return -4;
}
static size_t prefix_match(uint8_t *a, uint8_t *b, size_t n){ size_t i=0; while(i<n && a[i]==b[i]) i++; return i; }

static void trial(const char *id, uint8_t *in, size_t inlen, uint8_t *enc, size_t enclen,
                  const char *cutname, size_t cut, const char *capname, size_t cap, size_t prefsum){
  if(cap>8*1024*1024) cap=8*1024*1024;
  uint8_t *dst=malloc(cap?cap:1);
  memset(dst,0xAA,cap?cap:1);
  size_t ret=compression_decode_buffer(dst,cap,enc,cut,NULL,COMPRESSION_LZMESH);
  int pok=-1; size_t mlen=0;
  if(cap>0){
    if(ret<=cap && ret<=inlen) pok=(ret==0)?-1:(memcmp(dst,in,ret)==0);
    else if(ret<=cap && ret>inlen) pok=(memcmp(dst,in,inlen)==0)?2:0;
    else pok=-2; // ret>cap: impossible-ish, flag
    size_t lim=cap<inlen?cap:inlen;
    mlen=prefix_match(dst,in,lim);
  }
  const char *ps=pok==-1?"n/a":pok==1?"Y":pok==2?"Y+extra":pok==-2?"RET>CP!":"N";
  printf("R %s cut=%s(%zu) cap=%s(%zu) pre=%zu ret=%zu mlen=%zu pok=%s\n",id,cutname,cut,capname,cap,prefsum,ret,mlen,ps);
  free(dst);
}

static void matrix(const char *id, uint8_t *in, size_t inlen, uint8_t *enc, size_t enclen,
                   char **cutnames, size_t *cutvals, int ncuts){
  size_t ends[64]; size_t endpos=0,decsum=0;
  int nb=walk(enc,enclen,ends,64,&endpos,&decsum);
  printf("## %s inlen=%zu enclen=%zu nblocks=%d endpos=%zu decsum=%zu %s\n",id,inlen,enclen,nb,endpos,decsum,
    (nb>=0&&endpos==enclen-1&&decsum==inlen)?"WALKOK":"WALKODD");
  for(int ci=0;ci<ncuts;ci++){
    size_t cut=cutvals[ci]; if(cut>enclen) continue;
    size_t pre=0;
    for(int i=0;i<nb;i++) if(ends[i]<=cut){ size_t bs=(i==0?0:ends[i-1]); pre+=rd32le(enc+bs+1); }
    size_t exact=inlen;
    trial(id,in,inlen,enc,enclen,cutnames[ci],cut,"exact",exact,pre);
    trial(id,in,inlen,enc,enclen,cutnames[ci],cut,"plus1",exact+1,pre);
    if(exact>=1) trial(id,in,inlen,enc,enclen,cutnames[ci],cut,"minus1",exact-1,pre);
    trial(id,in,inlen,enc,enclen,cutnames[ci],cut,"half",exact/2,pre);
    trial(id,in,inlen,enc,enclen,cutnames[ci],cut,"double",exact*2,pre);
    trial(id,in,inlen,enc,enclen,cutnames[ci],cut,"huge",exact*4+1024,pre);
    trial(id,in,inlen,enc,enclen,cutnames[ci],cut,"prefix",pre,pre);
  }
}

int main(void){
  printf("dec_scratch=%zu enc_scratch=%zu\n",
    compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
    compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
  // M1: rand4 500K (8 cmp blocks)
  { size_t n=500000; uint8_t *in=malloc(n); xs=11; for(size_t i=0;i<n;i++) in[i]='A'+(nextr()%4);
    size_t ec=n+65536; uint8_t *enc=malloc(ec); size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
    uint8_t *es=malloc(e); memcpy(es,enc,e);
    size_t ends[64],ep,ds; int nb=walk(es,e,ends,64,&ep,&ds);
    // cuts: full missFF blk0 blk3 midB0 midB3 midF0 midF3 midH2 cut0 fullExtra
    uint8_t *ex=malloc(e+1); memcpy(ex,es,e); ex[e]=0x00; // trailing garbage variant handled separately
    char *cn[16]; size_t cv[16]; int k=0;
    cn[k]="full";cv[k]=e;k++;
    cn[k]="missFF";cv[k]=e-1;k++;
    if(nb>0){cn[k]="blk0end";cv[k]=ends[0];k++;}
    if(nb>3){cn[k]="blk3end";cv[k]=ends[3];k++;}
    if(nb>0){cn[k]="midB0";cv[k]=ends[0]/2;k++;}
    if(nb>3){cn[k]="midB3";cv[k]=ends[2]+(ends[3]-ends[2])/2;k++;}
    if(es[0]==0x01){uint16_t fo=rd16le(es+7);cn[k]="midF0";cv[k]=(size_t)fo+5;k++;}
    if(nb>3){size_t bs=ends[2]; if(es[bs]==0x01){uint16_t fo=rd16le(es+bs+7);cn[k]="midF3";cv[k]=bs+fo+5;k++;}}
    cn[k]="midH2";cv[k]=2;k++;
    cn[k]="cut0";cv[k]=0;k++;
    matrix("M1-rand4",in,n,es,e,cn,cv,k);
    // trailing-byte probes (small): full+0x00 and full+FF with exact/huge caps
    { uint8_t *e2=malloc(e+1); memcpy(e2,es,e); e2[e]=0x00;
      trial("M1-rand4",in,n,e2,e+1,"fullPlus00",e+1,"exact",n,ds);
      trial("M1-rand4",in,n,e2,e+1,"fullPlus00",e+1,"huge",n*4+1024,ds);
      e2[e]=0xFF;
      trial("M1-rand4",in,n,e2,e+1,"fullPlusFF",e+1,"exact",n,ds);
      trial("M1-rand4",in,n,e2,e+1,"fullPlusFF",e+1,"huge",n*4+1024,ds);
      free(e2); }
    free(ex);free(es);free(enc);free(in); }
  // M2: words 500K (6 blocks), fewer cuts
  { const char *w[]={"the","quick","brown","fox","jumps","over","lazy","dog","apple","mesh","codec","block","stream","token","match","length","distance","window","scratch","buffer","encode","decode","huffman","lorem","ipsum","dolor","sit","amet"}; int nw=28;
    size_t n=500000; uint8_t *in=malloc(n+64); xs=44; size_t p=0; while(p<n){ const char *s=w[nextr()%nw]; size_t l=strlen(s); if(p+l+1>n) break; memcpy(in+p,s,l); p+=l; in[p++]=' '; }
    size_t ec=p+65536; uint8_t *enc=malloc(ec); size_t e=compression_encode_buffer(enc,ec,in,p,NULL,COMPRESSION_LZMESH);
    uint8_t *es=malloc(e); memcpy(es,enc,e);
    size_t ends[64],ep,ds; int nb=walk(es,e,ends,64,&ep,&ds);
    char *cn[10]; size_t cv[10]; int k=0;
    cn[k]="full";cv[k]=e;k++; cn[k]="missFF";cv[k]=e-1;k++;
    if(nb>0){cn[k]="blk0end";cv[k]=ends[0];k++;}
    if(nb>2){cn[k]="blk2end";cv[k]=ends[2];k++;}
    if(nb>2){cn[k]="midB2";cv[k]=ends[1]+(ends[2]-ends[1])/2;k++;}
    if(es[0]==0x01){uint16_t fo=rd16le(es+7);cn[k]="midF0";cv[k]=(size_t)fo+5;k++;}
    matrix("M2-words",in,p,es,e,cn,cv,k);
    free(es);free(enc);free(in); }
  // R-big: rand256 100K single raw
  { size_t n=100000; uint8_t *in=malloc(n); xs=33; for(size_t i=0;i<n;i++) in[i]=(uint8_t)nextr();
    size_t ec=n+65536; uint8_t *enc=malloc(ec); size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
    uint8_t *es=malloc(e); memcpy(es,enc,e);
    size_t ends[64],ep,ds; int nb=walk(es,e,ends,64,&ep,&ds);
    char *cn[8]; size_t cv[8]; int k=0;
    cn[k]="full";cv[k]=e;k++; cn[k]="missFF";cv[k]=e-1;k++;
    if(nb>0){cn[k]="blk0end";cv[k]=ends[0];k++;}
    if(nb>0){cn[k]="midB0";cv[k]=ends[0]/2;k++;}
    cn[k]="midH2";cv[k]=2;k++; cn[k]="cut0";cv[k]=0;k++;
    matrix("R100K-raw",in,n,es,e,cn,cv,k);
    free(es);free(enc);free(in); }
  // CRAFT: 3 raw blocks + FF: 1000 x'H', 2000 x'W', 500 mixed
  { size_t n1=1000,n2=2000,n3=500; size_t n=n1+n2+n3;
    uint8_t *in=malloc(n); memset(in,'H',n1); memset(in+n1,'W',n2); xs=77; for(size_t i=0;i<n3;i++) in[n1+n2+i]=(uint8_t)nextr();
    size_t e=(5+n1)+(5+n2)+(5+n3)+1; uint8_t *es=malloc(e); size_t p=0;
    es[p++]=0x00; wr32le(es+p,(uint32_t)n1); p+=4; memcpy(es+p,in,n1); p+=n1;
    es[p++]=0x00; wr32le(es+p,(uint32_t)n2); p+=4; memcpy(es+p,in+n1,n2); p+=n2;
    es[p++]=0x00; wr32le(es+p,(uint32_t)n3); p+=4; memcpy(es+p,in+n1+n2,n3); p+=n3;
    es[p++]=0xFF;
    size_t ends[64],ep,ds; int nb=walk(es,e,ends,64,&ep,&ds);
    char *cn[12]; size_t cv[12]; int k=0;
    cn[k]="full";cv[k]=e;k++; cn[k]="missFF";cv[k]=e-1;k++;
    if(nb>0){cn[k]="blk0end";cv[k]=ends[0];k++;}
    if(nb>1){cn[k]="blk1end";cv[k]=ends[1];k++;}
    if(nb>2){cn[k]="blk2end";cv[k]=ends[2];k++;}
    if(nb>1){cn[k]="midB1";cv[k]=ends[0]+(ends[1]-ends[0])/2;k++;}
    cn[k]="midH2";cv[k]=2;k++; cn[k]="cut0";cv[k]=0;k++;
    matrix("CRAFT-3raw",in,n,es,e,cn,cv,k);
    { uint8_t *e2=malloc(e+1); memcpy(e2,es,e); e2[e]=0x00;
      trial("CRAFT-3raw",in,n,e2,e+1,"fullPlus00",e+1,"exact",n,ds);
      trial("CRAFT-3raw",in,n,e2,e+1,"fullPlus00",e+1,"huge",n*4+1024,ds);
      free(e2); }
    free(es);free(in); }
  return 0;
}
