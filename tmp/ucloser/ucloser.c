#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint32_t u32le(uint8_t *p){return ((uint32_t)p[0])|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);}
static uint16_t u16le(uint8_t *p){return (uint16_t)p[0]|((uint16_t)p[1]<<8);}

static uint8_t *readfile(const char *path,size_t *outlen){
  FILE *f=fopen(path,"rb"); if(!f){perror(path);exit(1);}
  fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
  uint8_t *b=malloc(n?n:1); if(n&&fread(b,1,n,f)!=(size_t)n){perror("read");exit(1);}
  fclose(f); *outlen=n; return b;
}
static void writefile(const char *path,uint8_t *b,size_t n){
  FILE *f=fopen(path,"wb"); if(!f){perror(path);exit(1);}
  if(n&&fwrite(b,1,n,f)!=n){perror("write");exit(1);}
  fclose(f);
}

// walk: returns 0 MATCH, 1 mismatch/invalid. prints blocks.
static int dowalk(uint8_t *enc,size_t enclen,size_t inlen){
  size_t pos=0; long long sum=0; int nb=0;
  while(1){
    if(pos>=enclen){printf("WALK TRUNC pos=%zu enclen=%zu sum=%lld\n",pos,enclen,sum);return 1;}
    uint8_t tag=enc[pos];
    if(tag==0xFF){
      size_t trail=enclen-(pos+1);
      printf("WALK blocks=%d sum=%lld inlen=%zu ENDpos=%zu trail=%zu %s\n",nb,sum,inlen,pos,trail,
        (sum==(long long)inlen&&trail==0)?"MATCH":"MISMATCH");
      return (sum==(long long)inlen&&trail==0)?0:1;
    } else if(tag==0x00){
      if(pos+5>enclen){printf("WALK raw-hdr-trunc pos=%zu\n",pos);return 1;}
      uint32_t ds=u32le(enc+pos+1);
      printf("WALK b%d raw pos=%zu ds=%u tot=%u\n",nb,pos,ds,5+ds);
      sum+=ds; pos+=5+(size_t)ds; nb++;
      if(pos>enclen){printf("WALK raw-overrun\n");return 1;}
    } else if(tag==0x01){
      if(pos+9>enclen){printf("WALK cmp-hdr-trunc pos=%zu\n",pos);return 1;}
      uint32_t ds=u32le(enc+pos+1);
      uint16_t bo=u16le(enc+pos+5), fo=u16le(enc+pos+7);
      printf("WALK b%d cmp pos=%zu ds=%u bo=%u fo=%u tot=%u\n",nb,pos,ds,bo,fo,fo+10);
      sum+=ds; pos+=(size_t)fo+10; nb++;
      if(pos>enclen){printf("WALK cmp-overrun\n");return 1;}
    } else {
      printf("WALK BADTAG 0x%02x pos=%zu sum=%lld\n",tag,pos,sum);
      return 1;
    }
    if(nb>100000){printf("WALK too-many\n");return 1;}
  }
}

static void dodec(uint8_t *enc,size_t enclen,uint8_t *in,size_t inlen,size_t cap){
  uint8_t *dst=malloc(cap?cap:1);
  memset(dst,0xAA,cap?cap:1);
  size_t ret=compression_decode_buffer(dst,cap,enc,enclen,NULL,COMPRESSION_LZMESH);
  int pok=1;
  if(ret>cap) pok=-1;
  else if(ret>inlen) pok=-2;
  else if(ret>0&&memcmp(dst,in,ret)!=0) pok=0;
  // mlen: longest leading match vs input within cap (silent writes when ret==0)
  size_t mlen=0;
  size_t lim=cap<inlen?cap:inlen;
  while(mlen<lim&&dst[mlen]==in[mlen]) mlen++;
  // also if cap>inlen, mlen capped at inlen
  printf("DEC enclen=%zu cap=%zu ret=%zu pok=%d mlen=%zu\n",enclen,cap,ret,pok,mlen);
  free(dst);
}

int main(int argc,char **argv){
  if(argc<2){fprintf(stderr,"usage: enc|walk|dec|deccut\n");return 2;}
  if(!strcmp(argv[1],"enc")){
    if(argc!=5){fprintf(stderr,"enc <in> <out> <selhex>\n");return 2;}
    size_t inlen; uint8_t *in=readfile(argv[2],&inlen);
    unsigned sel=0; sscanf(argv[4],"%x",&sel);
    size_t outcap=inlen+1024*1024+16; if(outcap<1024)outcap=1024;
    uint8_t *out=malloc(outcap);
    size_t e=compression_encode_buffer(out,outcap,in,inlen,NULL,(compression_algorithm)sel);
    size_t ds=compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
    size_t es=compression_encode_scratch_buffer_size(COMPRESSION_LZMESH);
    printf("ENC inlen=%zu enclen=%zu sel=0x%x dec_scratch=%zu enc_scratch=%zu\n",inlen,e,sel,ds,es);
    if(e) writefile(argv[3],out,e);
    else { // write empty to mark failure
      writefile(argv[3],out,0);
    }
    free(in);free(out);return 0;
  } else if(!strcmp(argv[1],"walk")){
    if(argc!=4){fprintf(stderr,"walk <enc> <inlen>\n");return 2;}
    size_t enclen; uint8_t *enc=readfile(argv[2],&enclen);
    size_t inlen=strtoull(argv[3],0,10);
    int r=dowalk(enc,enclen,inlen); free(enc); return r;
  } else if(!strcmp(argv[1],"dec")){
    if(argc!=5){fprintf(stderr,"dec <enc> <in> <cap>\n");return 2;}
    size_t enclen,inlen; uint8_t *enc=readfile(argv[2],&enclen);
    uint8_t *in=readfile(argv[3],&inlen);
    size_t cap=strtoull(argv[4],0,10);
    dodec(enc,enclen,in,inlen,cap);
    free(enc);free(in);return 0;
  } else if(!strcmp(argv[1],"deccut")){
    if(argc!=6){fprintf(stderr,"deccut <enc> <in> <cutlen> <cap>\n");return 2;}
    size_t enclen,inlen; uint8_t *enc=readfile(argv[2],&enclen);
    uint8_t *in=readfile(argv[3],&inlen);
    size_t cut=strtoull(argv[4],0,10), cap=strtoull(argv[5],0,10);
    if(cut>enclen)cut=enclen;
    dodec(enc,cut,in,inlen,cap);
    free(enc);free(in);return 0;
  } else {fprintf(stderr,"unknown cmd\n");return 2;}
}
