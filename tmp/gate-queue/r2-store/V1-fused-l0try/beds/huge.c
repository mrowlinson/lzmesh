#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dlfcn.h>
typedef size_t (*encfn)(unsigned char*,size_t,const unsigned char*,size_t,void*,int);
int main(int argc, char **argv){
    void *hA=dlopen("/tmp/r2store/base/libbase.dylib",RTLD_NOW|RTLD_LOCAL);
    void *hB=dlopen("/tmp/r2store/libv2d.dylib",RTLD_NOW|RTLD_LOCAL);
    encfn A=(encfn)dlsym(hA,"lzmesh_encode"), B=(encfn)dlsym(hB,"lzmesh_encode");
    FILE *f=fopen(argv[1],"rb"); fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
    unsigned char *src=malloc(n), *dA=malloc(n+1024*1024), *dB=malloc(n+1024*1024);
    size_t ss=fread(src,1,n,f); fclose(f);
    size_t caps[4]; caps[0]=ss+1024*1024; caps[1]=ss+100; caps[2]=ss/2; caps[3]=ss+10*400;
    for(int i=0;i<4;i++){
        size_t wA=A(dA,caps[i],src,ss,NULL,0xe00), wB=B(dB,caps[i],src,ss,NULL,0xe00);
        int ok = (wA==wB) && (wA==0 || memcmp(dA,dB,wA)==0);
        printf("n=%ld cap=%zu base=%zu new=%zu %s\n", n, caps[i], wA, wB, ok?"IDENT":"DIFF!!");
        if(!ok) return 1;
    }
    return 0;
}
