/* l1parity.c — own dlopen harness, /usr/lib/libcompression.dylib only. No other inputs. */
#include <compression.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define L0ALG ((compression_algorithm)0xE00)
#define L1ALG ((compression_algorithm)0xE01)
static size_t (*p_enc)(uint8_t*,size_t,const uint8_t*,size_t,void*,compression_algorithm);
static size_t (*p_dec)(uint8_t*,size_t,const uint8_t*,size_t,void*,compression_algorithm);
static uint32_t rng;
static uint32_t xs(void){ rng^=rng<<13; rng^=rng>>17; rng^=rng<<5; return rng; }
static void gen_bg(uint8_t *b,int n){
  rng=0xC0FFEEu;
  for(int i=0;i<n;i++) b[i]=(uint8_t)(xs()>>9);
  for(int i=2;i<n;i++) if(b[i]==b[i-1]&&b[i]==b[i-2]) b[i]^=0xFFu;
}
static void hex8(const uint8_t *b,size_t n,char *o){
  size_t m=n<8?n:8;
  for(size_t i=0;i<m;i++) sprintf(o+i*2,"%02x",b[i]);
  o[m*2]=0;
}
int main(void){
  void *h=dlopen("/usr/lib/libcompression.dylib",RTLD_NOW);
  if(!h){ fprintf(stderr,"dlopen fail %s\n",dlerror()); return 2; }
  p_enc=dlsym(h,"compression_encode_buffer");
  p_dec=dlsym(h,"compression_decode_buffer");
  if(!p_enc||!p_dec){ fprintf(stderr,"dlsym fail\n"); return 2; }
  FILE *pf=fopen("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/l1parity/PREDICTIONS.csv","r");
  if(!pf){ perror("pred"); return 2; }
  FILE *of=fopen("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/l1parity/results.csv","w");
  if(!of){ perror("res"); return 2; }
  fprintf(of,"id,P,L,d,n,anchor,pred,L1T,L0T,L1C,L1T_hex,L0T_hex,L1C_hex,decL1T,decL0T,decL1C,mokL1T,mokL0T,mokL1C\n");
  char line[512];
  fgets(line,sizeof line,pf); // header
  int nc=0;
  while(fgets(line,sizeof line,pf)){
    char id[16],anchor[16],visit[8],pred[8],rat[64];
    int P,L,d,n;
    if(sscanf(line,"%15[^,],%d,%d,%d,%d,%15[^,],%7[^,],%7[^,],%63s",id,&P,&L,&d,&n,anchor,visit,pred,rat)<9) continue;
    int S=P-d;
    uint8_t *T=malloc(n),*C=malloc(n);
    uint8_t *encT=malloc(n+2048),*enc0=malloc(n+2048),*encC=malloc(n+2048);
    uint8_t *dec=malloc(n);
    gen_bg(T,n);
    // pattern V
    for(int i=0;i<L;i++){ T[S+i]=(uint8_t)(0x41+i); T[P+i]=(uint8_t)(0x41+i); }
    T[S-1]=0x00; T[P-1]=0xFF; T[S+L]=0x00; T[P+L]=0xFF;
    // early match if anchor starts with E
    if(anchor[0]=='E'){
      int elen=20; if(strstr(anchor,"21")) elen=21;
      for(int i=0;i<elen;i++){ uint8_t w=(uint8_t)(0x61+(i%26)); T[72+i]=w; T[100+i]=w; }
      T[71]=0x00; T[99]=0xFF; T[72+elen]=0x00; T[100+elen]=0xFF;
    }
    // tail run 600..n-1 forces compressed blocks (else raw fallback hides match)
    for(int i=600;i<n;i++) T[i]=0x58;
    memcpy(C,T,n);
    // CTRL: single-byte flip at P+3 breaks all 6B windows, preserves distribution
    C[P+3]^=0xFFu;
    // guards in CTRL same as TEST (already copied)
    size_t e1=p_enc(encT,n+2048,T,n,NULL,L1ALG);
    size_t e0=p_enc(enc0,n+2048,T,n,NULL,L0ALG);
    size_t ec=p_enc(encC,n+2048,C,n,NULL,L1ALG);
    size_t d1=p_dec(dec,n,encT,e1,NULL,L1ALG);
    int m1=(d1==(size_t)n&&memcmp(dec,T,n)==0);
    size_t d0=p_dec(dec,n,enc0,e0,NULL,L0ALG);
    int m0=(d0==(size_t)n&&memcmp(dec,T,n)==0);
    size_t dc=p_dec(dec,n,encC,ec,NULL,L1ALG);
    int mc=(dc==(size_t)n&&memcmp(dec,C,n)==0);
    char h1[32],h0[32],hc[32]; hex8(encT,e1,h1); hex8(enc0,e0,h0); hex8(encC,ec,hc);
    fprintf(of,"%s,%d,%d,%d,%d,%s,%s,%zu,%zu,%zu,%s,%s,%s,%zu,%zu,%zu,%d,%d,%d\n",
      id,P,L,d,n,anchor,pred,e1,e0,ec,h1,h0,hc,d1,d0,dc,m1,m0,mc);
    fflush(of);
    free(T); free(C); free(encT); free(enc0); free(encC); free(dec);
    nc++;
  }
  fclose(pf); fclose(of);
  fprintf(stderr,"cells %d done\n",nc);
  return 0;
}
