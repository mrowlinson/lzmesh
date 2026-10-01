// ABBA-interleaved A/B: cancels order bias; reports pair-ratio median + quartiles.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <dlfcn.h>
typedef size_t (*encfn)(unsigned char*,size_t,const unsigned char*,size_t,void*,int);
static double now_ns(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return (double)t.tv_sec*1e9+(double)t.tv_nsec; }
int cmpd(const void*a,const void*b){ double x=*(double*)a,y=*(double*)b; return x<y?-1:x>y; }
static double run(encfn E, unsigned char *d, size_t cap, unsigned char *s, size_t n, int lv){
    double t0=now_ns(); E(d,cap,s,n,NULL,lv); return now_ns()-t0;
}
int main(int argc, char **argv){
    const char *path=argv[1]; int level=(int)strtol(argv[2],0,16);
    int reps = argc>3? atoi(argv[3]) : 61;
    void *hA=dlopen("/tmp/r2store/base/libbase.dylib",RTLD_NOW|RTLD_LOCAL);
    void *hB=dlopen(argv[4],RTLD_NOW|RTLD_LOCAL);
    if(!hA||!hB){ printf("dlopen fail\n"); return 1; }
    encfn A=(encfn)dlsym(hA,"lzmesh_encode"), B=(encfn)dlsym(hB,"lzmesh_encode");
    FILE *f=fopen(path,"rb"); fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
    unsigned char *src=malloc(n), *dA=malloc(n+4096), *dB=malloc(n+4096);
    size_t ss=fread(src,1,n,f); fclose(f);
    size_t wA=A(dA,n+4096,src,ss,NULL,level), wB=B(dB,n+4096,src,ss,NULL,level);
    printf("bytes: base=%zu new=%zu %s\n", wA, wB, (wA==wB && memcmp(dA,dB,wA)==0)?"IDENT":"DIFF!!");
    for(int i=0;i<8;i++){ A(dA,n+4096,src,ss,NULL,level); B(dB,n+4096,src,ss,NULL,level); }
    double *r=malloc(sizeof(double)*reps*2);
    int m=0;
    for(int i=0;i<reps;i++){
        // ABBA: two pairs with opposite order
        double a1=run(A,dA,n+4096,src,ss,level), b1=run(B,dB,n+4096,src,ss,level);
        double b2=run(B,dB,n+4096,src,ss,level), a2=run(A,dA,n+4096,src,ss,level);
        r[m++]=a1/b1; r[m++]=a2/b2;
    }
    qsort(r,m,sizeof(double),cmpd);
    printf("%s speedup(A/B): p25=%.3f med=%.3f p75=%.3f n=%d\n", path, r[m/4], r[m/2], r[3*m/4], m);
    return 0;
}
