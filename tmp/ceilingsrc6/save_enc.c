#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>
typedef size_t (*enc_fn_t)(uint8_t*,size_t,const uint8_t*,size_t,void*,int);
int main(int argc,char**argv){
 if(argc<4){fprintf(stderr,"usage: save_enc <in> <alghex> <out>\n");return 2;}
 FILE*f=fopen(argv[1],"rb"); fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
 uint8_t*in=malloc(n?n:1); if(n>0)fread(in,1,n,f); fclose(f);
 void*h=dlopen("/usr/lib/libcompression.dylib",RTLD_NOW);
 enc_fn_t enc=(enc_fn_t)dlsym(h,"compression_encode_buffer");
 int alg=(int)strtol(argv[2],0,16);
 size_t cap=(size_t)n+70000; uint8_t*e=malloc(cap);
 size_t el=enc(e,cap,in,n,NULL,alg);
 FILE*o=fopen(argv[3],"wb"); fwrite(e,1,el,o); fclose(o);
 printf("n=%ld enc=%zu saved=%s\n",n,el,argv[3]);
 return 0;
}
