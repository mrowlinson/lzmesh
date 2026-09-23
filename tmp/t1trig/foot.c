/* foot — footer/header dump per block. same gens as t1trig.
 * build: xcrun clang -O2 -o foot foot.c -ldl
 * usage: ./foot CELL N GEN LVL [POS]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>
typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,compression_algorithm);
static uint32_t xs = 0x12345678u;
static uint32_t xnext(void){ xs^=xs<<13; xs^=xs>>17; xs^=xs<<5; return xs; }
static void gen_fill(uint8_t *b, size_t n, const char *g, long pos){
  size_t i; xs = 0x12345678u;
  if(!strcmp(g,"RUN")){ memset(b,'A',n); return; }
  if(!strcmp(g,"PER8")){ const char *p="ABCDEFGH"; for(i=0;i<n;i++) b[i]=(uint8_t)p[i%8]; return; }
  int alpha=64, skew=0;
  if(!strcmp(g,"R64")||!strcmp(g,"A64")||!strcmp(g,"POS")) alpha=64;
  else if(!strcmp(g,"A2")) alpha=2; else if(!strcmp(g,"A4")) alpha=4;
  else if(!strcmp(g,"A16")) alpha=16; else if(!strcmp(g,"A128")) alpha=128;
  else if(!strcmp(g,"A200")) alpha=200; else if(!strcmp(g,"U256")) alpha=256;
  else if(!strcmp(g,"S256")){ alpha=256; skew=1; }
  else { fprintf(stderr,"unknown gen\n"); exit(2); }
  for(i=0;i<n;i++){ uint32_t r=xnext();
    if(alpha==256&&!skew) b[i]=(uint8_t)(r>>8);
    else if(alpha==256&&skew){ uint32_t v=(r>>8)%257; b[i]=(uint8_t)(v==256?0:v); }
    else b[i]=(uint8_t)('A'+((r>>8)%(uint32_t)alpha)); }
  if(!strcmp(g,"POS")){ size_t p=(size_t)pos,srco=1000,len=64;
    if((long)p>=0&&(size_t)p<n){ if(p+len>n)len=n-p; if(srco+len>n)len=(n>srco)?n-srco:0; if(len)memcpy(b+p,b+srco,len); } }
}
int main(int argc,char**argv){
  if(argc<5) return 2;
  const char *cell=argv[1]; size_t n=strtoul(argv[2],0,10);
  const char *gen=argv[3]; int lvl=atoi(argv[4]); long pos=argc>5?atol(argv[5]):-1;
  int sel=0xE00+lvl;
  void *h=dlopen("/usr/lib/libcompression.dylib",RTLD_NOW);
  if(!h) return 1;
  enc_fn f=(enc_fn)dlsym(h,"compression_encode_buffer");
  uint8_t *in=malloc(n?n:1), *enc=malloc(n+4096);
  gen_fill(in,n,gen,pos);
  size_t e=f(enc,n+4096,in,n,NULL,(compression_algorithm)sel);
  printf("FOOT %s n=%zu gen=%s lvl=%d enc=%zu\n",cell,n,gen,lvl,e);
  size_t p=0; int bi=0;
  while(p<e){
    uint8_t t=enc[p];
    if(t==0xFF){ printf("  END at %zu\n",p); break; }
    if(t==0x00){ uint32_t rs=enc[p+1]|(enc[p+2]<<8)|(enc[p+3]<<16)|(enc[p+4]<<24);
      printf("  BLK%d tag=00 raw=%u blklen=%zu\n",bi,rs,5+(size_t)rs); p+=5+rs; }
    else if(t==0x01){ uint32_t ds=enc[p+1]|(enc[p+2]<<8)|(enc[p+3]<<16)|(enc[p+4]<<24);
      uint16_t bo=enc[p+5]|(enc[p+6]<<8), fo=enc[p+7]|(enc[p+8]<<8);
      size_t fp=p+fo;
      uint16_t fl=0,tk=0,lc=0,lic=0,dc=0;
      if(fp+10<=e){ fl=enc[fp]|(enc[fp+1]<<8); tk=enc[fp+2]|(enc[fp+3]<<8); lc=enc[fp+4]|(enc[fp+5]<<8); lic=enc[fp+6]|(enc[fp+7]<<8); dc=enc[fp+8]|(enc[fp+9]<<8); }
      printf("  BLK%d tag=01 raw=%u blklen=%u bo=%u fo=%u flags=0x%04x modes=%u/%u/%u/%u tok=%u len=%u lit=%u dist=%u\n",
        bi,ds,fo+10,bo,fo,fl,fl&7,(fl>>3)&7,(fl>>6)&7,(fl>>9)&7,tk,lc,lic,dc);
      p+=fo+10; }
    else { printf("  BADTAG 0x%02x at %zu\n",t,p); break; }
    bi++;
    if(bi>8) break;
  }
  free(in); free(enc); dlclose(h);
  return 0;
}
