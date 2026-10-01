// cap sweep: base-vs-new return values + bytes across capacities.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dlfcn.h>
typedef size_t (*encfn)(unsigned char*,size_t,const unsigned char*,size_t,void*,int);
int main(int argc, char **argv){
    const char *path=argv[1]; int level=(int)strtol(argv[2],0,16);
    void *hA=dlopen("/tmp/r2store/base/libbase.dylib",RTLD_NOW|RTLD_LOCAL);
    void *hB=dlopen(argv[3],RTLD_NOW|RTLD_LOCAL);
    encfn A=(encfn)dlsym(hA,"lzmesh_encode"), B=(encfn)dlsym(hB,"lzmesh_encode");
    FILE *f=fopen(path,"rb"); fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
    unsigned char *src=malloc(n), *dA=malloc(n+4096), *dB=malloc(n+4096);
    size_t ss=fread(src,1,n,f); fclose(f);
    size_t full=A(dA,n+4096,src,ss,NULL,level);
    printf("full=%zu\n", full);
    // sweep caps: 0..40 around interesting points + full-1,full,full+1 + n+10k boundary
    size_t points[64]; int np=0;
    size_t cand[]={0,1,5,6,9,10,11,43,44,100,1000,16384,16385, full>2?full-2:0, full>1?full-1:0, full, full+1, n+6, n+10*2, n+10*6, n+10*6-1, n+10*6+1, n+60, n+61, n+100, n+1000, n+4095, n+4096};
    for(size_t i=0;i<sizeof(cand)/sizeof(cand[0]);i++){ points[np++]=cand[i]; }
    // dense around full
    for(long d=-12; d<=12; d++){ long c=(long)full+d; if(c>=0) points[np++]=(size_t)c; }
    int diffs=0, tested=0;
    for(int i=0;i<np;i++){
        size_t cap=points[i];
        if(cap > n+4096) continue;
        memset(dA,0xA5,n+4096); memset(dB,0xA5,n+4096);
        size_t wA=A(dA,cap,src,ss,NULL,level), wB=B(dB,cap,src,ss,NULL,level);
        tested++;
        if(wA!=wB){ printf("RET-DIFF cap=%zu base=%zu new=%zu\n",cap,wA,wB); diffs++; continue; }
        if(wA>0 && memcmp(dA,dB,wA)!=0){ printf("BYTE-DIFF cap=%zu w=%zu\n",cap,wA); diffs++; }
    }
    printf("caps tested=%d diffs=%d %s\n", tested, diffs, diffs?"FAIL":"OK");
    return diffs!=0;
}
