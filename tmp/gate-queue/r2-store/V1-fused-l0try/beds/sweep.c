// sweep: in-process FULL-corpus encode differ. args: <corpusdir> <list> <outfile>
// For each input x selector{e00,e01,e05,e09}: encode, FNV-1a hash + size of output.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "lzmesh.h"
static unsigned long long fnv(const unsigned char *d, size_t n){
    unsigned long long h=1469598103934665603ULL;
    for(size_t i=0;i<n;i++){ h^=d[i]; h*=1099511628211ULL; }
    return h;
}
int main(int argc, char **argv){
    const char *dir=argv[1], *list=argv[2], *out=argv[3];
    int sels[4]={0xe00,0xe01,0xe05,0xe09};
    const char *sn[4]={"e00","e01","e05","e09"};
    FILE *lf=fopen(list,"r"), *of=fopen(out,"w");
    char id[256];
    // max input 262145; out cap n+1024
    unsigned char *src=malloc(300000), *dst=malloc(300000+4096);
    long cells=0;
    while(fgets(id,sizeof id,lf)){
        id[strcspn(id,"\r\n")]=0;
        char p[512]; snprintf(p,sizeof p,"%s/%s.bin",dir,id);
        FILE *f=fopen(p,"rb"); if(!f){printf("MISSING %s\n",id); return 1;}
        fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
        size_t ss=fread(src,1,n,f); fclose(f);
        for(int k=0;k<4;k++){
            size_t w=lzmesh_encode(dst,(size_t)n+4096,src,ss,NULL,sels[k]);
            unsigned long long h=fnv(dst,w);
            fprintf(of,"%s %s %zu %016llx\n",id,sn[k],w,h);
            cells++;
        }
    }
    fclose(lf); fclose(of);
    printf("cells=%ld\n",cells);
    return 0;
}
