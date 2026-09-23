/* qh2.c — cleanroom black-box harness, own impl (no Apple headers) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <dlfcn.h>
typedef int comp_alg;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, comp_alg);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, comp_alg);
typedef size_t (*sz_fn)(comp_alg);
static uint64_t now_ns(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return (uint64_t)t.tv_sec*1000000000ull+(uint64_t)t.tv_nsec;}
static int cmp_u64(const void*a,const void*b){uint64_t x=*(uint64_t*)a,y=*(uint64_t*)b;return (x>y)-(x<y);}
int main(int argc,char**argv){
  const char* dylib="/usr/lib/libcompression.dylib";
  if(argc<2){fprintf(stderr,"usage: qh2 scratch <alghex> | enc <in> <out> <alghex> <trials> | encdec <in> <encout> <alghex> <trials>\n");return 2;}
  void*h=dlopen(dylib,RTLD_NOW);
  if(!h){fprintf(stderr,"dlopen fail %s\n",dlerror());return 3;}
  enc_fn f_enc=(enc_fn)dlsym(h,"compression_encode_buffer");
  dec_fn f_dec=(dec_fn)dlsym(h,"compression_decode_buffer");
  sz_fn f_esz=(sz_fn)dlsym(h,"compression_encode_scratch_buffer_size");
  sz_fn f_dsz=(sz_fn)dlsym(h,"compression_decode_scratch_buffer_size");
  if(!f_enc||!f_dec||!f_esz||!f_dsz){fprintf(stderr,"dlsym fail\n");return 4;}
  if(!strcmp(argv[1],"scratch")&&argc==3){
    comp_alg a=(comp_alg)strtol(argv[2],0,0);
    printf("dec_scratch=%zu enc_scratch=%zu loaded_via=%s\n",f_dsz(a),f_esz(a),dylib);
    return 0;
  }
  int do_dec=!strcmp(argv[1],"encdec");
  if((!strcmp(argv[1],"enc")||do_dec)&&argc==6){
    const char* fin=argv[2];const char* fout=argv[3];
    comp_alg alg=(comp_alg)strtol(argv[4],0,0);
    int trials=atoi(argv[5]);if(trials<1)trials=1;if(trials>200)trials=200;
    FILE*f=fopen(fin,"rb");if(!f){perror("open in");return 5;}
    fseek(f,0,SEEK_END);long n=ftell(f);fseek(f,0,SEEK_SET);
    if(n<0)n=0;
    uint8_t*inb=malloc(n?n:1);if(n&&fread(inb,1,n,f)!=(size_t)n){perror("read");return 6;}
    fclose(f);
    size_t enc_sz=f_esz(alg),dec_sz=f_dsz(alg);
    void*escr=enc_sz?malloc(enc_sz):NULL;
    size_t dstcap=(size_t)n+70000;if(dstcap<70000)dstcap=70000;
    uint8_t*enc=malloc(dstcap?dstcap:1);
    /* warmup */
    size_t e0=f_enc(enc,dstcap,inb,(size_t)n,escr,alg);
    uint64_t*ts=malloc(sizeof(uint64_t)*trials);
    size_t elast=e0;
    for(int i=0;i<trials;i++){uint64_t t0=now_ns();elast=f_enc(enc,dstcap,inb,(size_t)n,escr,alg);uint64_t t1=now_ns();ts[i]=t1-t0;}
    qsort(ts,trials,sizeof(uint64_t),cmp_u64);
    uint64_t sum=0,mx=0;for(int i=0;i<trials;i++){sum+=ts[i];if(ts[i]>mx)mx=ts[i];}
    uint64_t med=ts[trials/2],mn=ts[0],mean=sum/trials;
    FILE*o=fopen(fout,"wb");if(!o){perror("open out");return 7;}
    if(elast&&fwrite(enc,1,elast,o)!=elast){perror("write");return 8;}
    fclose(o);
    int match=-1;size_t dlen=0;
    if(do_dec){
      uint8_t*decb=malloc(n?n:1);
      void*dscr=dec_sz?malloc(dec_sz):NULL;
      dlen=f_dec(decb,(size_t)n,enc,elast,dscr,alg);
      match=(dlen==(size_t)n&& (n==0||!memcmp(decb,inb,n)))?1:0;
      free(decb);free(dscr);
    }
    printf("enc=%zu dec_len=%zu match=%d dec_scratch=%zu enc_scratch=%zu ns_min=%llu ns_med=%llu ns_mean=%llu ns_max=%llu trials=%d loaded_via=%s\n",
      elast,dlen,match,dec_sz,enc_sz,(unsigned long long)mn,(unsigned long long)med,(unsigned long long)mean,(unsigned long long)mx,trials,dylib);
    return 0;
  }
  fprintf(stderr,"bad args\n");return 2;
}
