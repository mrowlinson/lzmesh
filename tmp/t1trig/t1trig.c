/* t1trig harness — dlopen /usr/lib/libcompression.dylib, block walk S2.8
 * build: xcrun clang -O2 -o t1trig t1trig.c -ldl
 * usage: ./t1trig CELL N GEN LVL [POS]
 *   GEN: R64 A2 A4 A16 A64 A128 A200 U256 S256 RUN PER8 POS
 *   LVL: 0..9 -> selector 0xE00+LVL
 *   POS: for POS gen only (insert 64B copy from off1000 at POS)
 * out: one CELL line stdout; walk detail stderr
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);

static uint32_t xs = 0x12345678u;
static uint32_t xnext(void){ xs^=xs<<13; xs^=xs>>17; xs^=xs<<5; return xs; }

static void gen_fill(uint8_t *b, size_t n, const char *g, long pos){
  size_t i;
  xs = 0x12345678u; /* reset per cell for determinism */
  if(!strcmp(g,"RUN")){ memset(b,'A',n); return; }
  if(!strcmp(g,"PER8")){ const char *p="ABCDEFGH"; for(i=0;i<n;i++) b[i]=(uint8_t)p[i%8]; return; }
  int alpha=64;
  int skew=0;
  if(!strcmp(g,"R64")||!strcmp(g,"A64")||!strcmp(g,"POS")) alpha=64;
  else if(!strcmp(g,"A2")) alpha=2;
  else if(!strcmp(g,"A4")) alpha=4;
  else if(!strcmp(g,"A16")) alpha=16;
  else if(!strcmp(g,"A128")) alpha=128;
  else if(!strcmp(g,"A200")) alpha=200;
  else if(!strcmp(g,"U256")) alpha=256;
  else if(!strcmp(g,"S256")){ alpha=256; skew=1; }
  else { fprintf(stderr,"unknown gen %s\n",g); exit(2); }
  for(i=0;i<n;i++){
    uint32_t r=xnext();
    if(alpha==256 && !skew) b[i]=(uint8_t)(r>>8);
    else if(alpha==256 && skew){ uint32_t v=(r>>8)%257; b[i]=(uint8_t)(v==256?0:v); }
    else b[i]=(uint8_t)('A'+((r>>8)%(uint32_t)alpha));
  }
  if(!strcmp(g,"POS")){
    size_t p=(size_t)pos, srco=1000, len=64;
    if(p<n){
      if(p+len>n) len=n-p;
      if(srco+len>n) len=(n>srco)?n-srco:0;
      if(len>0) memcpy(b+p,b+srco,len);
    }
  }
}

static uint64_t fnv(const uint8_t *b,size_t n){
  uint64_t h=1469598103934665603ULL;
  for(size_t i=0;i<n;i++){ h^=b[i]; h*=1099511628211ULL; }
  return h;
}

int main(int argc,char**argv){
  if(argc<5){ fprintf(stderr,"usage: %s CELL N GEN LVL [POS]\n",argv[0]); return 2; }
  const char *cell=argv[1];
  size_t n=(size_t)strtoul(argv[2],0,10);
  const char *gen=argv[3];
  int lvl=atoi(argv[4]);
  long pos=argc>5?atol(argv[5]):-1;
  int selector=0xE00+lvl;

  void *h=dlopen("/usr/lib/libcompression.dylib",RTLD_NOW);
  if(!h){ printf("CELL %s n=%zu gen=%s lvl=%d sel=0x%x ERROR dlopen=%s\n",cell,n,gen,lvl,selector,dlerror()); return 1; }
  enc_fn f_enc=(enc_fn)dlsym(h,"compression_encode_buffer");
  dec_fn f_dec=(dec_fn)dlsym(h,"compression_decode_buffer");
  if(!f_enc||!f_dec){ printf("CELL %s ERROR dlsym\n",cell); return 1; }

  uint8_t *in=malloc(n?n:1), *enc=malloc(n+4096), *dec=malloc(n?n:1);
  if(!in||!enc||!dec){ printf("CELL %s ERROR malloc\n",cell); return 1; }
  gen_fill(in,n,gen,pos);

  size_t e=f_enc(enc,n+4096,in,n,NULL,(compression_algorithm)selector);
  /* block walk on enc */
  int nblocks=0, wok=1, term=0;
  char tags[256]=""; char raws[512]="";
  size_t sum=0; size_t p=0;
  if(e>0){
    while(p<e){
      uint8_t t=enc[p];
      if(t==0xFF){ term=1; p+=1; break; }
      else if(t==0x00){
        if(p+5>e){ wok=0; break; }
        uint32_t rs=(uint32_t)enc[p+1]|((uint32_t)enc[p+2]<<8)|((uint32_t)enc[p+3]<<16)|((uint32_t)enc[p+4]<<24);
        char tb[16]; snprintf(tb,sizeof tb,"%s0x00",(nblocks?",":"")); strncat(tags,tb,sizeof(tags)-strlen(tags)-1);
        char rb[32]; snprintf(rb,sizeof rb,"%s%u",(nblocks?",":""),rs); strncat(raws,rb,sizeof(raws)-strlen(raws)-1);
        sum+=rs; nblocks++; p+=5+(size_t)rs;
        if(p>e){ wok=0; break; }
      } else if(t==0x01){
        if(p+9>e){ wok=0; break; }
        uint32_t ds=(uint32_t)enc[p+1]|((uint32_t)enc[p+2]<<8)|((uint32_t)enc[p+3]<<16)|((uint32_t)enc[p+4]<<24);
        uint16_t bo=(uint16_t)enc[p+5]|((uint16_t)enc[p+6]<<8);
        uint16_t fo=(uint16_t)enc[p+7]|((uint16_t)enc[p+8]<<8);
        (void)bo;
        char tb[16]; snprintf(tb,sizeof tb,"%s0x01",(nblocks?",":"")); strncat(tags,tb,sizeof(tags)-strlen(tags)-1);
        char rb[32]; snprintf(rb,sizeof rb,"%s%u",(nblocks?",":""),ds); strncat(raws,rb,sizeof(raws)-strlen(raws)-1);
        sum+=ds; nblocks++; p+=(size_t)fo+10;
        if(p>e){ wok=0; break; }
      } else { wok=0; break; }
      if(nblocks>64){ wok=0; break; }
    }
    if(sum!=n) wok=0;
    if(!term) wok=0;
    if(p!=e) wok=0;
  }
  size_t d=0; int mok=-1;
  if(e>0){
    memset(dec,0xAA,n?n:1);
    d=f_dec(dec,n,enc,e,NULL,(compression_algorithm)selector);
    if(d==n && (n==0 || memcmp(in,dec,n)==0)) mok=1; else mok=0;
  }
  uint64_t fh=e>0?fnv(enc,e):0;
  char first[64]=""; 
  if(e>0){ char *q=first; for(size_t i=0;i<e&&i<8;i++){ sprintf(q,"%02x",enc[i]); q+=2; } }
  printf("CELL %s n=%zu gen=%s lvl=%d sel=0x%x enc=%zu dec=%zu mok=%d nblocks=%d tags=[%s] raws=[%s] sum=%zu walk=%d term=%d fnv=%016llx first8=%s pos=%ld\n",
    cell,n,gen,lvl,selector,e,d,mok,nblocks,tags,raws,sum,(e>0?wok:-1),term,(unsigned long long)fh,first,pos);
  /* walk detail to stderr for log */
  if(e>0){
    fprintf(stderr,"WALK %s e=%zu p_end=%zu sum=%zu term=%d wok=%d\n",cell,e,p,sum,term,wok);
  }
  free(in); free(enc); free(dec);
  dlclose(h);
  return 0;
}
