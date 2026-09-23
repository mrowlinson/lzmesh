/* litrun4 harness — black-box Apple decoder only.
 * dlopen TARGET_DYLIB (unset -> /usr/lib/libcompression.dylib).
 * dlsym compression_decode_buffer. selector 0xE05. scratch NULL.
 * usage: ./harness <in.bin> <out.bin>
 * walks container, dstcap=walk ds exact, decodes, full-memcmp all41 + fnv.
 * prints key=value lines. exit 0 always (verdict in output).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <dlfcn.h>

static uint32_t rd32le(const uint8_t *p){return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);}
static uint16_t rd16le(const uint8_t *p){return (uint16_t)p[0]|((uint16_t)p[1]<<8);}

static uint64_t fnv1a64(const uint8_t *b,size_t n){
  uint64_t h=14695981039346656037ULL;
  for(size_t i=0;i<n;i++){h^=b[i];h*=1099511628211ULL;}
  return h;
}

int main(int argc,char**argv){
  if(argc!=3){fprintf(stderr,"usage: %s <in.bin> <out.bin>\n",argv[0]);return 2;}
  const char *inpath=argv[0+1], *outpath=argv[0+2];
  FILE *f=fopen(inpath,"rb");
  if(!f){printf("harness_error=open_in\n");return 0;}
  fseek(f,0,SEEK_END);long sz=ftell(f);fseek(f,0,SEEK_SET);
  if(sz<0){fclose(f);printf("harness_error=ftell\n");return 0;}
  uint8_t *src=(uint8_t*)malloc((size_t)sz);
  if(!src){fclose(f);printf("harness_error=oom_src\n");return 0;}
  size_t got=fread(src,1,(size_t)sz,f);fclose(f);
  if(got!=(size_t)sz){free(src);printf("harness_error=short_read\n");return 0;}

  /* walk */
  size_t pos=0; uint64_t sumds=0; int nblocks=0;
  int walk_ok=0; const char *walk_fail="none";
  uint32_t w_ds=0; uint16_t w_bo=0,w_fo=0; int w_tag=-1;
  size_t w_blen=0;
  while(1){
    if(pos>=(size_t)sz){walk_fail="pos_oob";break;}
    uint8_t tag=src[pos];
    if(tag==0xFF){
      if(pos==(size_t)sz-1){walk_ok=1;}else{walk_fail="end_not_final";}
      break;
    }else if(tag==0x00){
      if(pos+5>(size_t)sz){walk_fail="raw_trunc_hdr";break;}
      uint32_t ds=rd32le(src+pos+1);
      if(ds==0){walk_fail="raw_ds0";break;}
      w_tag=tag;w_ds=ds;
      sumds+=ds;nblocks++;
      pos+=5+(size_t)ds;
    }else if(tag==0x01){
      if(pos+9>(size_t)sz){walk_fail="comp_trunc_hdr";break;}
      uint32_t ds=rd32le(src+pos+1);
      uint16_t bo=rd16le(src+pos+5), fo=rd16le(src+pos+7);
      if(nblocks==0){w_tag=tag;w_ds=ds;w_bo=bo;w_fo=fo;w_blen=(size_t)fo+10;}
      if(ds==0){walk_fail="comp_ds0";break;}
      sumds+=ds;nblocks++;
      pos+=(size_t)fo+10;
    }else{walk_fail="bad_tag";break;}
    if(nblocks>64){walk_fail="too_many_blocks";break;}
  }
  printf("walk_ok=%d walk_fail=%s nblocks=%d sumds=%llu w_tag=%d w_ds=%u w_bo=%u w_fo=%u w_blen=%zu slen=%ld\n",
    walk_ok,walk_fail,nblocks,(unsigned long long)sumds,w_tag,w_ds,w_bo,w_fo,w_blen,(long)sz);
  if(sz>=9){
    printf("walk_hdr0=%02x%02x%02x%02x%02x%02x%02x%02x%02x\n",
      src[0],src[1],src[2],src[3],src[4],src[5],src[6],src[7],src[8]);
  }
  if(walk_ok && w_tag==0x01){
    size_t fo_off=(size_t)w_fo;
    if(fo_off+10<=(size_t)sz){
      printf("walk_footer=");
      for(int i=0;i<10;i++)printf("%02x",src[fo_off+i]);
      printf("\n");
    }
    printf("walk_endbyte=%02x endpos=%zu\n",src[sz-1],(size_t)sz-1);
  }

  if(!walk_ok || sumds==0 || sumds>0x7fffffffULL){
    printf("ret=0 ds=%llu decode=SKIP_WALK verdict=REJECT_WALK\n",(unsigned long long)sumds);
    free(src);return 0;
  }
  size_t ds=(size_t)sumds;

  const char *dylib=getenv("TARGET_DYLIB");
  if(!dylib||!*dylib)dylib="/usr/lib/libcompression.dylib";
  void *h=dlopen(dylib,RTLD_NOW);
  if(!h){printf("dylib=%s dlopen_fail=%s ret=0 ds=%zu verdict=HARNESS_FAIL\n",dylib,dlerror(),ds);free(src);return 0;}
  typedef size_t (*dec_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,int);
  dec_fn dec=(dec_fn)dlsym(h,"compression_decode_buffer");
  if(!dec){printf("dylib=%s dlsym_fail ret=0 ds=%zu verdict=HARNESS_FAIL\n",dylib,ds);free(src);return 0;}
  printf("dylib=%s\n",dylib);

  uint8_t *dst=(uint8_t*)malloc(ds?ds:1);
  if(!dst){printf("harness_error=oom_dst\n");free(src);return 0;}
  memset(dst,0xCC,ds);
  size_t ret=dec(dst,ds,src,(size_t)sz,NULL,0xE05);
  printf("ret=%zu ds=%zu\n",ret,ds);

  uint64_t fnv=0; int all41=-1; int prefix16=-1;
  if(ret>0 && ret<=ds){
    fnv=fnv1a64(dst,ret);
    all41=1;
    for(size_t i=0;i<ret;i++){if(dst[i]!=0x41){all41=0;break;}}
    prefix16=1;
    for(size_t i=0;i<ret && i<16;i++){if(dst[i]!=0x41){prefix16=0;break;}}
    FILE *o=fopen(outpath,"wb");
    if(o){fwrite(dst,1,ret,o);fclose(o);}
  }else if(ret==0){
    fnv=14695981039346656037ULL;
  }
  printf("fnv=%016llx all41=%d prefix16=%d\n",(unsigned long long)fnv,all41,prefix16);
  const char *verdict="UNKNOWN";
  if(ret==0)verdict="REJECT";
  else if(ret==ds && all41==1)verdict="ACCEPT-EXACT";
  else if(ret==ds && all41==0)verdict="MISMATCH";
  else if(ret!=ds && ret>0)verdict="PARTIAL";
  printf("verdict=%s\n",verdict);
  free(dst);free(src);
  return 0;
}
