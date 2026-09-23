/* l1single.c — single-cell encode for lldb take tracing. Args: P L d earlyLen(0/20/21) */
#include <compression.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define L1ALG ((compression_algorithm)0xE01)
static size_t (*p_enc)(uint8_t*,size_t,const uint8_t*,size_t,void*,compression_algorithm);
static uint32_t rng;
static uint32_t xs(void){ rng^=rng<<13; rng^=rng>>17; rng^=rng<<5; return rng; }
int main(int argc,char**argv){
  if(argc<5) return 2;
  int P=atoi(argv[1]),L=atoi(argv[2]),d=atoi(argv[3]),elen=atoi(argv[4]);
  int n=1600,S=P-d;
  void*h=dlopen("/usr/lib/libcompression.dylib",RTLD_NOW);
  p_enc=dlsym(h,"compression_encode_buffer");
  uint8_t*T=malloc(n);
  rng=0xC0FFEEu;
  for(int i=0;i<n;i++) T[i]=(uint8_t)(xs()>>9);
  for(int i=2;i<n;i++) if(T[i]==T[i-1]&&T[i]==T[i-2]) T[i]^=0xFFu;
  for(int i=0;i<L;i++){ T[S+i]=(uint8_t)(0x41+i); T[P+i]=(uint8_t)(0x41+i); }
  T[S-1]=0x00; T[P-1]=0xFF; T[S+L]=0x00; T[P+L]=0xFF;
  if(elen){ for(int i=0;i<elen;i++){ uint8_t w=(uint8_t)(0x61+(i%26)); T[72+i]=w; T[100+i]=w; } T[71]=0x00; T[99]=0xFF; T[72+elen]=0x00; T[100+elen]=0xFF; }
  for(int i=600;i<n;i++) T[i]=0x58;
  uint8_t*enc=malloc(n+2048);
  size_t e=p_enc(enc,n+2048,T,n,NULL,L1ALG);
  fprintf(stderr,"single P%d L%d d%d e%d enc%zu %02x%02x%02x%02x\n",P,L,d,elen,e,enc[0],enc[1],enc[2],enc[3]);
  return 0;
}
