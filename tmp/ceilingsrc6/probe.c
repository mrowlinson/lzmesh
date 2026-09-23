#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>
typedef size_t (*enc_fn_t)(uint8_t*,size_t,const uint8_t*,size_t,void*,int);
typedef size_t (*dec_fn_t)(uint8_t*,size_t,const uint8_t*,size_t,void*,int);
typedef size_t (*sz_fn_t)(int);
static uint32_t u32le(uint8_t*p){return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);}
static uint16_t u16le(uint8_t*p){return (uint16_t)p[0]|((uint16_t)p[1]<<8);}
static size_t r32(size_t x){return x==0?0:(x+31)&~(size_t)31;}
int main(int argc,char**argv){
 if(argc<2){fprintf(stderr,"usage: probe <infile> [alghex] [--dump]\n");return 2;}
 const char*path=argv[0+1];
 int alg=0xE05; int dump=0;
 for(int i=2;i<argc;i++){if(!strcmp(argv[i],"--dump"))dump=1;else alg=(int)strtol(argv[i],0,16);}
 FILE*f=fopen(path,"rb"); if(!f){perror("fopen");return 1;}
 fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
 uint8_t*in=malloc(n? (size_t)n:1); if(n>0&&fread(in,1,(size_t)n,f)!=(size_t)n){perror("fread");return 1;} fclose(f);
 void*h=dlopen("/usr/lib/libcompression.dylib",RTLD_NOW);
 if(!h){fprintf(stderr,"dlopen fail %s\n",dlerror());return 1;}
 enc_fn_t enc=(enc_fn_t)dlsym(h,"compression_encode_buffer");
 dec_fn_t dec=(dec_fn_t)dlsym(h,"compression_decode_buffer");
 sz_fn_t encsz=(sz_fn_t)dlsym(h,"compression_encode_scratch_buffer_size");
 sz_fn_t decsz=(sz_fn_t)dlsym(h,"compression_decode_scratch_buffer_size");
 if(!enc||!dec){fprintf(stderr,"dlsym fail\n");return 1;}
 size_t esz=encsz?encsz(alg):0, dsz=decsz?decsz(alg):0;
 fprintf(stderr,"dlopen OK enc=%p dec=%p enc_scratch=%zu dec_scratch=%zu alg=0x%x n=%ld\n",(void*)enc,(void*)dec,esz,dsz,alg,n);
 size_t enc_cap=(size_t)n+70000; uint8_t*encb=malloc(enc_cap);
 size_t elen=enc(encb,enc_cap,in,(size_t)n,NULL,alg);
 uint8_t*decb=malloc(n? (size_t)n:1);
 size_t dlen=dec(decb,(size_t)n,encb,elen,NULL,alg);
 int match=(dlen==(size_t)n&&(n==0||!memcmp(in,decb,(size_t)n)));
 printf("n=%ld enc=%zu dec=%zu match=%d\n",n,elen,dlen,match);
 size_t pos=0; int bi=0; size_t dssum=0;
 while(pos<elen){
  uint8_t tag=encb[pos];
  if(tag==0xFF){printf("END pos=%zu %s\n",pos,(pos+1==elen?"OK":"TRAILING"));break;}
  else if(tag==0x00){
   if(pos+5>elen){printf("TRUNC raw hdr\n");break;}
   uint32_t ds=u32le(encb+pos+1);
   printf("b%d RAW pos=%zu ds=%u len=%u\n",bi,pos,ds,5+ds);
   dssum+=ds; pos+=5+(size_t)ds; bi++;
  } else if(tag==0x01){
   if(pos+9>elen){printf("TRUNC comp hdr\n");break;}
   uint32_t ds=u32le(encb+pos+1); uint16_t bo=u16le(encb+pos+5), fo=u16le(encb+pos+7);
   size_t fpos=pos+(size_t)fo;
   if(fpos+10>elen){printf("TRUNC footer\n");break;}
   uint16_t fl=u16le(encb+fpos), tc=u16le(encb+fpos+2), lc=u16le(encb+fpos+4), litc=u16le(encb+fpos+6), dc=u16le(encb+fpos+8);
   size_t sum=(size_t)tc+(size_t)lc+(size_t)litc+(size_t)5*(size_t)dc;
   size_t tot=r32((size_t)4*(size_t)dc)+r32((size_t)dc)+r32((size_t)lc)+r32((size_t)litc)+r32((size_t)tc)+2576;
   int m0=fl&7,m1=(fl>>3)&7,m2=(fl>>6)&7,m3=(fl>>9)&7;
   printf("b%d COMP pos=%zu ds=%u bo=%u fo=%u blen=%u flags=0x%04x tc=%u lc=%u litc=%u dc=%u sum=%zu tot=%zu modes=%d/%d/%d/%d\n",
    bi,pos,ds,bo,fo,fo+10,fl,tc,lc,litc,dc,sum,tot,m0,m1,m2,m3);
   dssum+=ds;
   if(dump){
    size_t cur=pos+9; size_t bend=pos+(size_t)bo;
    // literals
    size_t lit_start=cur;
    if(m0==0){cur+=litc;} else if(m0==1){if(litc>0)cur+=1;}
    size_t tok_start=cur;
    if(m1==0){cur+=tc;} else if(m1==1){if(tc>0)cur+=1;}
    size_t len_start=cur;
    if(m2==0){cur+=lc;} else if(m2==1){if(lc>0)cur+=1;}
    size_t dist_start=cur;
    if(m3==0){cur+=dc;} else if(m3==1){if(dc>0)cur+=1;}
    printf("  byte_region [%zu..%zu) cur_end=%zu %s\n",pos+9,bend,cur,cur<=bend?"OK":"OVER");
    if(m1==0||m1==1){
     printf("  toks mode=%d count=%u bytes:",m1,tc);
     if(m1==0){for(int i=0;i<tc&&i<16;i++)printf(" %02x",encb[tok_start+i]); if(tc>16)printf(" ...");}
     else{printf(" REPEAT %02x x%u",encb[tok_start],tc);}
     printf("\n");
    } else printf("  toks HUFFMAN count=%u (no dump)\n",tc);
    if(m2==0){
     printf("  lens mode=RAW count=%u bytes:",lc);
     for(int i=0;i<lc&&i<32;i++)printf(" %02x",encb[len_start+i]); if(lc>32)printf(" ...");
     printf("\n");
     // try decode u32 escapes
     printf("  lens_raw:");
     for(int i=0;i<lc;){unsigned v=encb[len_start+i]; if(v==255&&i+5<=lc){uint32_t w=u32le(encb+len_start+i+1); printf(" [ff+%u]",w); i+=5;} else {printf(" [%u]",v); i+=1;}}
     printf("\n");
    } else if(m2==1){printf("  lens REPEAT %02x x%u\n",encb[len_start],lc);}
    else printf("  lens HUFFMAN count=%u\n",lc);
    if(m0==1&&litc>0)printf("  lit REPEAT %02x x%u\n",encb[lit_start],litc);
    if(m3==0&&dc>0&&dc<=16){printf("  dist RAW:"); for(int i=0;i<dc;i++)printf(" %02x",encb[dist_start+i]); printf("\n");}
    else if(m3==1&&dc>0)printf("  dist REPEAT %02x x%u\n",encb[dist_start],dc);
   }
   pos+=(size_t)fo+10; bi++;
  } else {printf("BADTAG 0x%02x at %zu\n",tag,pos);break;}
 }
 printf("dssum=%zu %s nblocks=%d\n",dssum,dssum==(size_t)n?"OK":"MISMATCH",bi);
 free(in); free(encb); free(decb); return 0;
}
