/* hyst: encode N inputs sequentially in ONE process (same dlopen), report each.
 * usage: ./hyst <algo_hex> <in1> <in2> ... ; enc sizes + sha8 each.
 * tests in-process state carryover (hash table reuse? scratch reuse?).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>
typedef size_t (*enc_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,int);
static unsigned h8(uint8_t*p,size_t n){unsigned h=5381;for(size_t i=0;i<n;i++)h=h*33+p[i];return h;}
int main(int argc,char**argv){
    if(argc<3){fprintf(stderr,"usage: %s <algo> <in..>\n",argv[0]);return 2;}
    int algo=(int)strtol(argv[1],NULL,0);
    void*h=dlopen("/usr/lib/libcompression.dylib",RTLD_NOW);
    if(!h)h=dlopen("libcompression.dylib",RTLD_NOW);
    if(!h){fprintf(stderr,"dlopen fail\n");return 3;}
    enc_fn f=(enc_fn)dlsym(h,"compression_encode_buffer");
    if(!f)return 4;
    for(int a=2;a<argc;a++){
        FILE*fh=fopen(argv[a],"rb");fseek(fh,0,SEEK_END);long n=ftell(fh);fseek(fh,0,SEEK_SET);
        uint8_t*in=malloc(n>0?n:1);fread(in,1,n,fh);fclose(fh);
        size_t cap=n+4096;uint8_t*enc=malloc(cap);
        size_t e=f(enc,cap,in,n,NULL,algo);
        printf("%s enc=%zu tag=%02x h8=%08x\n",argv[a],e,e>0?enc[0]:0,e>0?h8(enc,e):0);
        free(in);free(enc);
    }
    return 0;
}
