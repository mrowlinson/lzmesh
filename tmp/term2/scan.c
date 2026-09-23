#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint64_t xs=0x123456789ABCDEFULL;
static uint64_t nextr(void){ xs^=xs<<13; xs^=xs>>7; xs^=xs<<17; return xs; }
static uint32_t rd32le(uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint16_t rd16le(uint8_t *p){ return (uint16_t)p[0]|((uint16_t)p[1]<<8); }
static void report(const char *id, uint8_t *in, size_t inlen){
  size_t ecap=inlen+65536; if(ecap<65536) ecap=65536;
  uint8_t *enc=malloc(ecap);
  size_t e=compression_encode_buffer(enc,ecap,in,inlen,NULL,COMPRESSION_LZMESH);
  if(e==0){ printf("%s inlen=%zu ENCFAIL\n",id,inlen); free(enc); return; }
  // walk
  size_t pos=0; int nb=0; size_t ds=0;
  char blk[1024]; size_t bl=0;
  while(pos<e){
    uint8_t t=enc[pos];
    if(t==0xFF){ break; }
    else if(t==0x00){ uint32_t d=rd32le(enc+pos+1); ds+=d; bl+=snprintf(blk+bl,sizeof(blk)-bl," [raw dec=%u enc=%u]",d,5+d); nb++; pos+=5+d; }
    else if(t==0x01){ uint32_t d=rd32le(enc+pos+1); uint16_t fo=rd16le(enc+pos+7); uint16_t bo=rd16le(enc+pos+5); ds+=d; bl+=snprintf(blk+bl,sizeof(blk)-bl," [cmp dec=%u enc=%u bo=%u]",d,fo+10,bo); nb++; pos+=fo+10; }
    else { bl+=snprintf(blk+bl,sizeof(blk)-bl," [BADTAG %02x @%zu]",t,pos); break; }
    if(nb>40){ bl+=snprintf(blk+bl,sizeof(blk)-bl," ..."); break; }
  }
  printf("%s inlen=%zu enclen=%zu nblocks=%d decsum=%zu endpos=%zu %s%s\n",id,inlen,e,nb,ds,pos,(pos==e-1&&ds==inlen)?"WALKOK":"WALKODD",blk);
  free(enc);
}
int main(void){
  // 1. rand alpha 4, 500K
  { size_t n=500000; uint8_t *b=malloc(n); xs=11; for(size_t i=0;i<n;i++) b[i]='A'+(nextr()%4); report("rand4-500K",b,n); free(b); }
  // 2. rand alpha 16, 500K
  { size_t n=500000; uint8_t *b=malloc(n); xs=22; for(size_t i=0;i<n;i++) b[i]=(uint8_t)(nextr()%16); report("rand16-500K",b,n); free(b); }
  // 3. rand 256, 100K
  { size_t n=100000; uint8_t *b=malloc(n); xs=33; for(size_t i=0;i<n;i++) b[i]=(uint8_t)nextr(); report("rand256-100K",b,n); free(b); }
  // 4. pseudo-english words, 500K
  { const char *w[]={"the","quick","brown","fox","jumps","over","lazy","dog","apple","mesh","codec","block","stream","token","match","length","distance","window","scratch","buffer","encode","decode","huffman","lorem","ipsum","dolor","sit","amet"}; int nw=28;
    size_t n=500000; uint8_t *b=malloc(n+64); xs=44; size_t p=0; while(p<n){ const char *s=w[nextr()%nw]; size_t l=strlen(s); if(p+l+1>n) break; memcpy(b+p,s,l); p+=l; b[p++]=' '; } report("words-500K",b,p); free(b); }
  // 5. mixed runs+random 200K
  { size_t n=200000; uint8_t *b=malloc(n); xs=55; size_t p=0; int seg=0; while(p<n){ size_t L=20000; if(L>n-p)L=n-p; if(seg%2==0) memset(b+p,'Q'+seg%5,L); else for(size_t i=0;i<L;i++) b[p+i]=(uint8_t)nextr(); p+=L; seg++; } report("mixed-200K",b,n); free(b); }
  // 6. period64 300K
  { size_t n=300000; uint8_t *b=malloc(n); xs=66; uint8_t per[64]; for(int i=0;i<64;i++) per[i]=(uint8_t)nextr(); for(size_t i=0;i<n;i++) b[i]=per[i%64]; report("per64-300K",b,n); free(b); }
  // 7. counters 500K: u32le counter + 12B padding pattern
  { size_t n=500000; uint8_t *b=malloc(n); for(size_t i=0;i<n;i+=16){ uint32_t c=(uint32_t)(i/16); b[i]=c;b[i+1]=c>>8;b[i+2]=c>>16;b[i+3]=c>>24; for(int k=4;k<16;k++) b[i+k]=(uint8_t)(0xF0+k);} report("counter-500K",b,n); free(b); }
  // 8. rand4 2M
  { size_t n=2000000; uint8_t *b=malloc(n); xs=88; for(size_t i=0;i<n;i++) b[i]='A'+(nextr()%4); report("rand4-2M",b,n); free(b); }
  // 9. words 2M
  { const char *w[]={"the","quick","brown","fox","jumps","over","lazy","dog","apple","mesh","codec","block","stream","token","match","length","distance","window","scratch","buffer","encode","decode","huffman"}; int nw=23;
    size_t n=2000000; uint8_t *b=malloc(n+64); xs=99; size_t p=0; while(p<n){ const char *s=w[nextr()%nw]; size_t l=strlen(s); if(p+l+1>n) break; memcpy(b+p,s,l); p+=l; b[p++]=' '; } report("words-2M",b,p); free(b); }
  return 0;
}
