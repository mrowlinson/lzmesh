/* t2trig probe harness — own dlopen, no compression.h
 * build: xcrun clang -g -O0 -o t2probe t2probe.c -ldl
 * usage: ./t2probe <cell_id> <n> <pattern> <level>
 * pattern: base8|alph2|alph4|alph16|alph64|alph256|runA|perAB|per64|flip0|flipmid|fliplast|ovr0|ovrmid|ovrend
 * level: 0..9 (selector 0xE00+level)
 * output: multi-line cell record to stdout. shell saves per-cell.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*sz_fn)(int);

static uint32_t xs = 0x12345678u;
static uint32_t xnext(void){ xs^=xs<<13; xs^=xs>>17; xs^=xs<<5; return xs; }

static void gen_base(uint8_t *b, size_t n, int alph){
  xs = 0x12345678u;
  for(size_t i=0;i<n;i++){
    uint32_t r = xnext();
    if(alph<=64) b[i]=(uint8_t)('A'+(r%(uint32_t)alph));
    else b[i]=(uint8_t)(r&0xFF);
  }
}
static void gen_run(uint8_t *b,size_t n){ memset(b,'A',n); }
static void gen_perAB(uint8_t *b,size_t n){ for(size_t i=0;i<n;i++) b[i]=(i&1)?'B':'A'; }
static void gen_per64(uint8_t *b,size_t n){ for(size_t i=0;i<n;i++) b[i]=(uint8_t)(i%64); }

static uint32_t u32le(const uint8_t*p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint32_t u16le(const uint8_t*p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8); }

int main(int argc,char**argv){
  if(argc<5){ fprintf(stderr,"usage: %s <cell> <n> <pat> <lvl> [dumppath]\n",argv[0]); return 2; }
  const char *cell=argv[1];
  size_t n=(size_t)strtoull(argv[2],0,10);
  const char *pat=argv[3];
  int lvl=atoi(argv[4]);
  int sel=0xE00+lvl;
  const char *dumppath = argc>=6?argv[5]:0;
  /* input gen */
  uint8_t *in=(uint8_t*)malloc(n?n:1);
  if(!in){ printf("CELL %s N %zu PAT %s LVL %d SEL 0x%x FATAL malloc-in\n",cell,n,pat,lvl,sel); return 1; }
  if(!strcmp(pat,"base8")) gen_base(in,n,8);
  else if(!strcmp(pat,"alph2")) gen_base(in,n,2);
  else if(!strcmp(pat,"alph4")) gen_base(in,n,4);
  else if(!strcmp(pat,"alph16")) gen_base(in,n,16);
  else if(!strcmp(pat,"alph64")) gen_base(in,n,64);
  else if(!strcmp(pat,"alph256")) gen_base(in,n,256);
  else if(!strcmp(pat,"runA")) gen_run(in,n);
  else if(!strcmp(pat,"perAB")) gen_perAB(in,n);
  else if(!strcmp(pat,"per64")) gen_per64(in,n);
  else if(!strcmp(pat,"flip0")||!strcmp(pat,"flipmid")||!strcmp(pat,"fliplast")){
    gen_base(in,n,8);
    size_t p=0;
    if(!strcmp(pat,"flipmid")) p=n/2;
    else if(!strcmp(pat,"fliplast")) p=n?n-1:0;
    if(n>0) in[p]^=0xFF;
  } else if(!strcmp(pat,"ovr0")||!strcmp(pat,"ovrmid")||!strcmp(pat,"ovrend")){
    gen_base(in,n,8);
    size_t p=0;
    if(!strcmp(pat,"ovrmid")) p=n/2>50?n/2-50:0;
    else if(!strcmp(pat,"ovrend")) p=n>100?n-100:0;
    xs=0xDEADBEEFu;
    for(size_t i=0;i<100&&p+i<n;i++) in[p+i]=(uint8_t)(xnext()&0xFF);
  } else { printf("CELL %s BADPAT %s\n",cell,pat); free(in); return 2; }

  /* dlopen */
  const char *cands[]={"/usr/lib/libcompression.dylib","libcompression.dylib",0};
  void *h=0; const char *used="NONE";
  for(int i=0;cands[i];i++){ h=dlopen(cands[i],RTLD_NOW); if(h){used=cands[i];break;} }
  if(!h){ printf("CELL %s N %zu PAT %s LVL %d SEL 0x%x DLOPEN_FAIL %s\n",cell,n,pat,lvl,sel,dlerror()); free(in); return 1; }
  enc_fn E=(enc_fn)dlsym(h,"compression_encode_buffer");
  dec_fn D=(dec_fn)dlsym(h,"compression_decode_buffer");
  sz_fn DS=(sz_fn)dlsym(h,"compression_decode_scratch_buffer_size");
  sz_fn ES=(sz_fn)dlsym(h,"compression_encode_scratch_buffer_size");
  if(!E||!D){ printf("CELL %s DLSYM_FAIL E=%p D=%p\n",cell,(void*)E,(void*)D); free(in); return 1; }
  size_t decsz = DS?DS(0xE05):0, encsz = ES?ES(0xE05):0;

  /* encode */
  size_t dstcap = n*2+4096;
  if(dstcap<4096) dstcap=4096;
  uint8_t *enc=(uint8_t*)malloc(dstcap);
  uint8_t *dec=(uint8_t*)malloc(n?n:1);
  if(!enc||!dec){ printf("CELL %s FATAL malloc-encdec\n",cell); free(in); return 1; }
  size_t elen = E(enc,dstcap,in,n,NULL,sel);
  size_t dlen=0, dlen5=0; int mok=-1, xmok=-1; /* -1 skip */
  if(elen>0 && n>0){
    dlen = D(dec,n,enc,elen,NULL,sel);
    if(dlen==n && !memcmp(in,dec,n)) mok=1; else mok=0;
    if(sel!=0xE05){
      uint8_t *dec2=(uint8_t*)malloc(n);
      if(dec2){ dlen5=D(dec2,n,enc,elen,NULL,0xE05); xmok=(dlen5==n && !memcmp(in,dec2,n))?1:0; free(dec2); }
    } else { dlen5=dlen; xmok=mok; }
  } else if(elen>0 && n==0){
    dlen=0; mok=1;
  } else {
    dlen=0; mok=-1;
  }
  if(dumppath && elen>0){
    FILE *f=fopen(dumppath,"wb");
    if(f){ fwrite(enc,1,elen,f); fclose(f); }
  }

  /* block walk per S2.8 */
  char walk[32]="OK"; int nb=0;
  static char binf[16][256]; int nbinf=0;
  size_t pos=0;
  if(elen>0){
    while(1){
      if(pos>=elen){ snprintf(walk,sizeof walk,"OVERUN"); break; }
      uint8_t tag=enc[pos];
      if(tag==0xFF){
        if(pos!=elen-1) snprintf(walk,sizeof walk,"TRAIL_%zu",(elen-1-pos));
        break;
      } else if(tag==0x00){
        if(pos+5>elen){ snprintf(walk,sizeof walk,"TRUNC_RAW"); break; }
        uint32_t raw=u32le(enc+pos+1);
        if(raw==0){ snprintf(walk,sizeof walk,"RAW0"); break; }
        if(nbinf<16) snprintf(binf[nbinf++],256,"B%d tag=00 raw=%u",nb,raw);
        nb++;
        pos+=5+(size_t)raw;
        if(pos>elen){ snprintf(walk,sizeof walk,"RAW_OVR"); break; }
      } else if(tag==0x01){
        if(pos+9>elen){ snprintf(walk,sizeof walk,"TRUNC_CMP"); break; }
        uint32_t raw=u32le(enc+pos+1);
        uint32_t bo=u16le(enc+pos+5), fo=u16le(enc+pos+7);
        size_t blen=(size_t)fo+10;
        char fbuf[128]="nofoot";
        if(pos+fo+10<=elen && fo>=9 && bo<=fo){
          const uint8_t *f=enc+pos+fo;
          uint32_t fl=u16le(f),tc=u16le(f+2),lc=u16le(f+4),lic=u16le(f+6),dc=u16le(f+8);
          int m0=fl&7,m1=(fl>>3)&7,m2=(fl>>6)&7,m3=(fl>>9)&7;
          snprintf(fbuf,sizeof fbuf,"flags=0x%04x modes=%d%d%d%d tok=%u len=%u lit=%u dist=%u",fl,m0,m1,m2,m3,tc,lc,lic,dc);
        } else snprintf(fbuf,sizeof fbuf,"FOOT_BAD bo=%u fo=%u",bo,fo);
        if(nbinf<16) snprintf(binf[nbinf++],256,"B%d tag=01 raw=%u bo=%u fo=%u %s",nb,raw,bo,fo,fbuf);
        nb++;
        if(blen<10){ snprintf(walk,sizeof walk,"BLEN0"); break; }
        pos+=blen;
        if(pos>elen){ snprintf(walk,sizeof walk,"CMP_OVR"); break; }
      } else { snprintf(walk,sizeof walk,"BADTAG_%02x",tag); break; }
      if(nb>200){ snprintf(walk,sizeof walk,"TOOMANY"); break; }
    }
  } else snprintf(walk,sizeof walk,"NOENC");

  /* head hex 32B */
  char head[97]=""; size_t hn=elen<32?elen:32;
  for(size_t i=0;i<hn;i++) sprintf(head+2*i,"%02x",enc[i]);

  printf("CELL %s N %zu PAT %s LVL %d SEL 0x%x DLOPEN %s\n",cell,n,pat,lvl,sel,used);
  printf("SCRATCH dec=%zu enc=%zu\n",decsz,encsz);
  printf("ENC %zu DEC %zu MOK %d NB %d WALK %s\n",elen,dlen,mok,nb,walk);
  for(int i=0;i<nbinf;i++) printf("%s\n",binf[i]);
  printf("HEAD %s\n",head);
  if(sel!=0xE05) printf("XDEC viaE05 %zu XMOK %d\n",dlen5,xmok);
  free(in); free(enc); free(dec);
  return 0;
}
