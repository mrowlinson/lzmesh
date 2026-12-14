/* SPDX-License-Identifier: 0BSD */
/*
 * lzmesh_dec_replay.c — decoder coverage replay driver (archcov lane).
 *
 * Replays each input file through the fuzzdec harness sequence
 * (decoded_size; decode NULL/caller scratch/strict at full, oversize,
 * half, 1-byte and 0 caps; NULL-dst edges; derived truncations) plus
 * every-prefix decoded_size for small inputs and the archcov API-edge
 * calls (oversize entry gates, NULL/range-wrap scratch overlap).
 * Built with -fprofile-instr-generate -fcoverage-mapping it produces
 * the llvm-cov profile for lzmesh_dec.c (encfuzz2 method); corpus in
 * fuzz/corpus/. Build (outputs in scratch, never in-tree):
 *   clang -O1 -g -std=c11 -fprofile-instr-generate -fcoverage-mapping \
 *     -Iport/include -o dec_replay port/fuzz/lzmesh_dec_replay.c \
 *     port/src/lzmesh_dec.c port/src/lzmesh_enc.c -lpthread
 */
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#include "lzmesh.h"
#define DST_CAP_MAX ((size_t)16u << 20)
static uint8_t *g_dst; static size_t g_dst_cap; static uint8_t *g_scratch;
static int ensure_dst(size_t need){
 if(need<=g_dst_cap) return 1;
 size_t nc=g_dst_cap?g_dst_cap:65536;
 while(nc<need){ if(nc>DST_CAP_MAX){nc=DST_CAP_MAX;break;} nc*=2; }
 if(nc<need) nc=need;
 uint8_t *np=realloc(g_dst,nc); if(!np) return 0; g_dst=np; g_dst_cap=nc; return 1;
}
static void call_all(const uint8_t *src,size_t n,size_t cap){
 if(cap>DST_CAP_MAX) cap=DST_CAP_MAX;
 if(!ensure_dst(cap?cap:1)) return;
 (void)lzmesh_decode(g_dst,cap,src,n,NULL);
 (void)lzmesh_decode(g_dst,cap,src,n,g_scratch);
 (void)lzmesh_decode_strict(g_dst,cap,src,n,g_scratch,65536);
}
static void replay_one(const uint8_t *data,size_t size){
 size_t ds,cap;
 if(size==0){ (void)lzmesh_decoded_size(data,0); return; }
 ds=lzmesh_decoded_size(data,size);
 cap=ds?ds:(size*8+4096); if(!cap) cap=1;
 call_all(data,size,cap);
 call_all(data,size,cap+65536); /* room>ds fast path */
 call_all(data,size,cap/2);
 call_all(data,size,1);
 call_all(data,size,0);
 (void)lzmesh_decode(NULL,0,data,size,NULL);
 (void)lzmesh_decode(NULL,0,data,size,g_scratch);
 (void)lzmesh_decode_strict(NULL,0,data,size,g_scratch,65536);
 (void)lzmesh_decode_strict(g_dst,0,data,size,NULL,0);
 size_t p1=size/3, p2=size>=2?size-1:size, p3=size>=2?(data[size-1]%size):size;
 call_all(data,p1,cap); call_all(data,p2,cap); call_all(data,p3,cap);
 /* every-prefix decoded_size + short decode for small inputs: hits
    framing-walk truncation branches at each boundary (class B/C). */
 if(size<=8192){
   size_t p; for(p=0;p<=size;p++){ (void)lzmesh_decoded_size(data,p); }
 }
 if(size<=1024){
   size_t p; for(p=0;p<=size;p+=7){ call_all(data,p,cap); }
 }
}
static uint8_t *readf(const char *path,size_t *out){
 FILE *f=fopen(path,"rb"); if(!f) return NULL;
 fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
 uint8_t *b=malloc(n?n:1); if(!b){fclose(f);return NULL;}
 size_t got=n?fread(b,1,n,f):0; fclose(f); *out=got; return b;
}
int main(int argc,char **argv){
 g_scratch=malloc(65536);
 (void)lzmesh_decode_scratch_size();
 /* API edge calls (encfuzz2 stage: entry guards) */
 uint8_t buf[64]={0}; uint8_t dst[64]={0};
 (void)lzmesh_decode(NULL,10,buf,10,NULL);
 (void)lzmesh_decode(dst,10,NULL,10,NULL);
 (void)lzmesh_decode(dst,10,buf,0,NULL);
 (void)lzmesh_decode_strict(dst,10,buf,10,NULL,0);
 (void)lzmesh_decode_strict(dst,10,buf,10,g_scratch,10);
 (void)lzmesh_decode_strict(dst,10,buf,10,g_scratch,65536);
 (void)lzmesh_decoded_size(NULL,0);
 (void)lzmesh_decoded_size(NULL,10);
 (void)lzmesh_decode(dst,sizeof dst,buf,sizeof buf,buf); /* overlap dst==src */
 (void)lzmesh_decode_strict(dst,sizeof dst,buf,sizeof buf,buf,65536);
 /* overlap dst inside src */
 (void)lzmesh_decode(buf+8,sizeof buf-8,buf,sizeof buf,g_scratch);
 /* archcov API-edge crops: entry gates BEFORE any deref (safe lists) */
 (void)lzmesh_decode(dst,10,buf,10,(void*)(uintptr_t)(size_t)-4096); /* scratch range wraps */
 (void)lzmesh_decode((uint8_t*)(uintptr_t)(size_t)-4096,8192,buf,10,g_scratch); /* dst range wraps (be<bs) */
 (void)lzmesh_decode(NULL,10,buf,10,g_scratch); /* overlap b==NULL */
 (void)lzmesh_decode(dst,10,buf,0,g_scratch); /* overlap bn==0 (src side) */
 (void)lzmesh_decode(dst,10,NULL,10,g_scratch); /* src NULL */
 (void)lzmesh_decode(dst,(size_t)0x80000000u,buf,10,NULL); /* cap>DS_MAX gate */
 (void)lzmesh_decode(dst,10,buf,(size_t)0x80000000u,NULL); /* size>DS_MAX gate */
 (void)lzmesh_decode_strict(dst,10,buf,10,buf,65536); /* strict overlap (scap-sized buf? buf is 64B: use scratch) */
 (void)lzmesh_decode_strict(g_scratch,65536,buf,10,g_scratch,65536); /* strict dst==scratch overlap true */
 (void)lzmesh_decoded_size(buf,(size_t)0x80000000u); /* walker size gate */
 (void)lzmesh_decode(dst,10,(const uint8_t*)(uintptr_t)(size_t)-4096,8192,g_scratch); /* src range wraps (be<bs) */
 int rc=0;
 for(int i=1;i<argc;i++){
   size_t n=0; uint8_t *b=readf(argv[i],&n);
   if(!b){ fprintf(stderr,"cannot read %s\n",argv[i]); rc=1; continue; }
   replay_one(b,n); free(b);
 }
 return rc;
}
