#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dlfcn.h>

/* compraw10_enc — own build. dlopen TARGET_DYLIB, dlsym encode only. No compression.h. */
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);

static int hexval(char c){
  if(c>='0'&&c<='9')return c-'0';
  if(c>='a'&&c<='f')return c-'a'+10;
  if(c>='A'&&c<='F')return c-'A'+10;
  return -1;
}
static int parse_alg(const char*s){
  /* accept 0xE05 / E05 / 3589 */
  if(s[0]=='0'&&(s[1]=='x'||s[1]=='X'))s+=2;
  int hex=0;
  for(const char*p=s;*p;p++){ if((*p>='A'&&*p<='F')||(*p>='a'&&*p<='f')||*p=='x'||*p=='X'){hex=1;break;} }
  if(s[0]=='E'||s[0]=='e'||hex){
    int v=0;
    for(;*s;s++){ int h=hexval(*s); if(h<0)continue; v=(v<<4)|h; }
    return v;
  }
  return atoi(s);
}

int main(int argc,char**argv){
  if(argc!=4){ fprintf(stderr,"usage: %s in.bin out.lz ALG(0xE05)\n",argv[0]); return 2; }
  const char*in_p=argv[1]; const char*out_p=argv[2]; int alg=parse_alg(argv[3]);
  FILE*f=fopen(in_p,"rb"); if(!f){perror("fopen in");return 3;}
  fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
  if(n<0){perror("ftell");return 3;}
  uint8_t*src=(uint8_t*)malloc((size_t)n? (size_t)n:1);
  if(n>0 && fread(src,1,(size_t)n,f)!=(size_t)n){perror("fread");return 3;}
  fclose(f);
  size_t dst_cap=(size_t)n+65536+16;
  uint8_t*dst=(uint8_t*)malloc(dst_cap);
  if(!dst){perror("malloc");return 3;}
  void*h=dlopen("/usr/lib/libcompression.dylib",RTLD_NOW);
  if(!h){fprintf(stderr,"dlopen fail %s\n",dlerror());return 4;}
  enc_fn enc=(enc_fn)dlsym(h,"compression_encode_buffer");
  if(!enc){fprintf(stderr,"dlsym fail %s\n",dlerror());return 4;}
  size_t e=enc(dst,dst_cap,src,(size_t)n,NULL,alg);
  /* e==0 means failure/truncation per API; still report */
  FILE*o=fopen(out_p,"wb"); if(!o){perror("fopen out");return 3;}
  if(e>0 && fwrite(dst,1,e,o)!=e){perror("fwrite");return 3;}
  fclose(o);
  printf("%zu\n",e);
  return 0;
}
