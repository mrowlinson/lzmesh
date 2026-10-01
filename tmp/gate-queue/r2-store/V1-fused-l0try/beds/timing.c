#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "lzmesh.h"
static double now_ns(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return (double)t.tv_sec*1e9+(double)t.tv_nsec; }
int main(int argc, char **argv){
    const char *path=argv[1]; int level=(int)strtol(argv[2],0,16);
    int reps = argc>3? atoi(argv[3]) : 31;
    FILE *f=fopen(path,"rb"); fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
    unsigned char *src=malloc(n), *dst=malloc(n+1024);
    size_t ss = fread(src,1,n,f); fclose(f);
    double *ts=malloc(sizeof(double)*reps);
    size_t w0=0;
    // warmup
    for(int i=0;i<5;i++) w0=lzmesh_encode(dst,n+1024,src,ss,NULL,level);
    for(int r=0;r<reps;r++){ double t0=now_ns(); size_t w=lzmesh_encode(dst,n+1024,src,ss,NULL,level); double t1=now_ns(); ts[r]=t1-t0; if(r==0) w0=w; }
    // median
    for(int i=0;i<reps;i++) for(int j=i+1;j<reps;j++) if(ts[j]<ts[i]){double t=ts[i];ts[i]=ts[j];ts[j]=t;}
    double med=ts[reps/2];
    printf("%s level=%x n=%ld out=%zu med_us=%.1f MiBps=%.1f\n", path, level, n, w0, med/1000.0, (double)n/med*1000.0);
    return 0;
}
