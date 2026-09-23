#include <compression.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
typedef size_t (*enc_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,compression_algorithm);
typedef size_t (*scr_fn)(compression_algorithm);
static void usage(void){fprintf(stderr,"usage: sw_enc <dylib|system> u1 <L> <d> <enc_out>\n   or: sw_enc <dylib|system> file <in> <enc_out>\n");exit(2);}
int main(int argc,char**argv){
if(argc<2)usage();
const char* dyp=argv[1];
void* h=NULL; enc_fn E=NULL; dec_fn D=NULL; scr_fn SE=NULL,SD=NULL;
if(!strcmp(dyp,"system")){h=dlopen("/usr/lib/libcompression.dylib",RTLD_NOW);if(!h)h=dlopen(NULL,RTLD_NOW);}
else{h=dlopen(dyp,RTLD_NOW);}
if(!h){fprintf(stderr,"DLOPEN-FAIL %s %s\n",dyp,dlerror());return 3;}
E=(enc_fn)dlsym(h,"compression_encode_buffer");D=(dec_fn)dlsym(h,"compression_decode_buffer");
SE=(scr_fn)dlsym(h,"compression_encode_scratch_buffer_size");SD=(scr_fn)dlsym(h,"compression_decode_scratch_buffer_size");
if(!E||!D){fprintf(stderr,"DLSYM-FAIL E=%p D=%p\n",(void*)E,(void*)D);return 3;}
size_t se=SE?SE(COMPRESSION_LZMESH):0, sd=SD?SD(COMPRESSION_LZMESH):0;
if(argc>=3&&!strcmp(argv[2],"u1")){
if(argc!=6)usage();
long L=atol(argv[3]); long long dd=atoll(argv[4]); const char* out=argv[5];
if(L<2||L>64||dd<L){fprintf(stderr,"BAD-ARGS L=%ld d=%lld\n",L,dd);return 2;}
size_t d=(size_t)dd;
size_t in_n=d+(size_t)L+200;
uint8_t* in=(uint8_t*)malloc(in_n);
if(!in){printf("HOST-LIMIT malloc-in %zu FAIL\n",in_n);return 10;}
for(long i=0;i<L;i++)in[i]=(uint8_t)(0xA0+i);
memset(in+L,0xCC,d-(size_t)L);
for(long i=0;i<L;i++)in[d+i]=(uint8_t)(0xA0+i);
memset(in+d+L,0xDD,200);
size_t enc_cap=4<<20;
uint8_t* enc=(uint8_t*)malloc(enc_cap);
if(!enc){printf("HOST-LIMIT malloc-enc %zu FAIL\n",enc_cap);free(in);return 10;}
size_t e=E(enc,enc_cap,in,in_n,NULL,COMPRESSION_LZMESH);
if(e==0){printf("ENC-FAIL L=%ld d=%zu in=%zu enc_cap=%zu se=%zu sd=%zu\n",L,d,in_n,enc_cap,se,sd);free(in);free(enc);return 4;}
FILE* f=fopen(out,"wb");
if(!f){perror("fopen-enc");free(in);free(enc);return 2;}
if(fwrite(enc,1,e,f)!=e){perror("fwrite");fclose(f);free(in);free(enc);return 2;}
fclose(f);
uint8_t* dec=(uint8_t*)malloc(in_n);
if(!dec){printf("HOST-LIMIT malloc-dec %zu FAIL L=%ld d=%zu in=%zu enc=%zu\n",in_n,L,d,in_n,e);free(in);free(enc);return 10;}
size_t r=D(dec,in_n,enc,e,NULL,COMPRESSION_LZMESH);
int ok=(r==in_n&&!memcmp(in,dec,in_n));
printf("U1 L=%ld d=%zu in=%zu enc=%zu dec=%zu rt=%s se=%zu sd=%zu out=%s\n",L,d,in_n,e,r,ok?"OK":"FAIL",se,sd,out);
free(in);free(enc);free(dec);
return ok?0:5;
}else if(argc>=3&&!strcmp(argv[2],"file")){
if(argc!=5)usage();
const char* inp=argv[3]; const char* out=argv[4];
FILE* f=fopen(inp,"rb");
if(!f){perror("fopen-in");return 2;}
fseek(f,0,SEEK_END);long sz=ftell(f);fseek(f,0,SEEK_SET);
if(sz<0){perror("ftell");fclose(f);return 2;}
size_t in_n=(size_t)sz;
uint8_t* in=(uint8_t*)malloc(in_n?in_n:1);
if(!in){printf("HOST-LIMIT malloc-in %zu FAIL\n",in_n);fclose(f);return 10;}
if(in_n&&fread(in,1,in_n,f)!=in_n){perror("fread");fclose(f);free(in);return 2;}
fclose(f);
size_t enc_cap=4<<20;
if(in_n+6<enc_cap&&in_n< (1<<30))enc_cap=in_n+6;
if(enc_cap<1024)enc_cap=1024;
uint8_t* enc=(uint8_t*)malloc(enc_cap);
if(!enc){printf("HOST-LIMIT malloc-enc %zu FAIL\n",enc_cap);free(in);return 10;}
size_t e=E(enc,enc_cap,in,in_n,NULL,COMPRESSION_LZMESH);
if(e==0){
size_t e2cap=64<<20; uint8_t* e2=(uint8_t*)malloc(e2cap);
if(e2){size_t e2r=E(e2,e2cap,in,in_n,NULL,COMPRESSION_LZMESH);
if(e2r){free(enc);enc=e2;enc_cap=e2cap;e=e2r;}else free(e2);}
if(e==0){printf("ENC-FAIL in=%zu enc_cap=%zu se=%zu sd=%zu\n",in_n,enc_cap,se,sd);free(in);free(enc);return 4;}
}
FILE* g=fopen(out,"wb");
if(!g){perror("fopen-enc");free(in);free(enc);return 2;}
if(fwrite(enc,1,e,g)!=e){perror("fwrite");fclose(g);free(in);free(enc);return 2;}
fclose(g);
uint8_t* dec=(uint8_t*)malloc(in_n?in_n:1);
if(!dec){printf("HOST-LIMIT malloc-dec %zu FAIL in=%zu enc=%zu\n",in_n,in_n,e);free(in);free(enc);return 10;}
size_t r=D(dec,in_n,enc,e,NULL,COMPRESSION_LZMESH);
int ok=(r==in_n&&!memcmp(in,dec,in_n));
printf("FILE in=%s in_n=%zu enc=%zu dec=%zu rt=%s se=%zu sd=%zu out=%s\n",inp,in_n,e,r,ok?"OK":"FAIL",se,sd,out);
free(in);free(enc);free(dec);
return ok?0:5;
}else usage();
return 2;
}
