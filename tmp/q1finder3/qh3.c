/* qh3.c — clean-room black-box harness, own reimpl, no Apple headers.
 * dlopen /usr/lib/libcompression.dylib, manual dlsym.
 * cmds:
 *   qh3 scratch <alg_hex>
 *   qh3 enc <in> <out> <alg_hex> <trials>
 *   qh3 dec <in_enc> <out_dec> <alg_hex> <dst_cap>
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <dlfcn.h>
#include <time.h>
#include <sys/stat.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*scr_fn)(int);

static uint64_t now_ns(void){
  struct timespec ts;
  clock_gettime(CLOCK_MONOTONIC,&ts);
  return (uint64_t)ts.tv_sec*1000000000ull+(uint64_t)ts.tv_nsec;
}
static int cmp_u64(const void*a,const void*b){
  uint64_t x=*(uint64_t*)a,y=*(uint64_t*)b;
  return (x>y)-(x<y);
}
static uint8_t* read_file(const char*p,size_t*n){
  FILE*f=fopen(p,"rb");
  if(!f){perror("fopen in");return 0;}
  fseek(f,0,SEEK_END); long sz=ftell(f); fseek(f,0,SEEK_SET);
  if(sz<0)sz=0;
  uint8_t*b=malloc(sz?sz:1);
  if(sz&&fread(b,1,sz,f)!=(size_t)sz){perror("fread");fclose(f);free(b);return 0;}
  fclose(f); *n=(size_t)sz; return b;
}
static int write_file(const char*p,uint8_t*b,size_t n){
  FILE*f=fopen(p,"wb");
  if(!f){perror("fopen out");return 1;}
  if(n&&fwrite(b,1,n,f)!=n){perror("fwrite");fclose(f);return 1;}
  fclose(f); return 0;
}

int main(int argc,char**argv){
  if(argc<2){fprintf(stderr,"usage: qh3 scratch|enc|dec ...\n");return 2;}
  const char*dylib="/usr/lib/libcompression.dylib";
  void*h=dlopen(dylib,RTLD_NOW);
  if(!h){fprintf(stderr,"dlopen fail %s: %s\n",dylib,dlerror());return 3;}
  enc_fn cenc=(enc_fn)dlsym(h,"compression_encode_buffer");
  dec_fn cdec=(dec_fn)dlsym(h,"compression_decode_buffer");
  scr_fn decscr=(scr_fn)dlsym(h,"compression_decode_scratch_buffer_size");
  scr_fn encscr=(scr_fn)dlsym(h,"compression_encode_scratch_buffer_size");
  if(!cenc||!cdec||!decscr||!encscr){fprintf(stderr,"dlsym fail\n");return 4;}

  if(!strcmp(argv[1],"scratch")){
    if(argc<3){fprintf(stderr,"scratch <alg_hex>\n");return 2;}
    int alg=(int)strtol(argv[2],0,0);
    printf("loaded_via=%s dec_scratch=%zu enc_scratch=%zu\n",dylib,decscr(alg),encscr(alg));
    return 0;
  } else if(!strcmp(argv[1],"enc")){
    if(argc<6){fprintf(stderr,"enc <in> <out> <alg_hex> <trials>\n");return 2;}
    int alg=(int)strtol(argv[4],0,0);
    int trials=atoi(argv[5]); if(trials<1)trials=1; if(trials>200)trials=200;
    size_t slen=0; uint8_t*src=read_file(argv[2],&slen);
    if(!src&&slen!=0)return 5;
    if(!src){src=malloc(1);slen=0;}
    size_t dcap=slen+65536; if(dcap<65536)dcap=65536;
    uint8_t*dst=malloc(dcap);
    /* warmup */
    size_t e0=cenc(dst,dcap,src,slen,NULL,alg);
    uint64_t*t=malloc(sizeof(uint64_t)*trials);
    size_t e=e0;
    for(int i=0;i<trials;i++){
      uint64_t t0=now_ns();
      e=cenc(dst,dcap,src,slen,NULL,alg);
      uint64_t t1=now_ns();
      t[i]=t1-t0;
    }
    qsort(t,trials,sizeof(uint64_t),cmp_u64);
    uint64_t mn=t[0],md=t[trials/2];
    /* write last encode output */
    if(write_file(argv[3],dst,e))return 6;
    printf("enc=%zu min_ns=%llu med_ns=%llu trials=%d loaded_via=%s\n",
      e,(unsigned long long)mn,(unsigned long long)md,trials,dylib);
    free(t);free(src);free(dst);
    return 0;
  } else if(!strcmp(argv[1],"dec")){
    if(argc<6){fprintf(stderr,"dec <in_enc> <out_dec> <alg_hex> <dst_cap>\n");return 2;}
    int alg=(int)strtol(argv[4],0,0);
    size_t cap=(size_t)strtoull(argv[5],0,0);
    if(cap==0)cap=1;
    size_t elen=0; uint8_t*enc=read_file(argv[2],&elen);
    if(!enc)return 5;
    uint8_t*dst=malloc(cap?cap:1);
    size_t d=cdec(dst,cap,enc,elen,NULL,alg);
    size_t w=d; if(w>cap)w=cap;
    if(write_file(argv[3],dst,w))return 6;
    printf("dec=%zu\n",d);
    free(enc);free(dst);
    return 0;
  } else {fprintf(stderr,"unknown cmd %s\n",argv[1]);return 2;}
}
