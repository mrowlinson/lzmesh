#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/time.h>
#include "lzmesh.h"
unsigned lzmesh_u19_runs(const unsigned char *s, size_t n, unsigned *m);
static double now(void){struct timeval tv;gettimeofday(&tv,0);return tv.tv_sec+tv.tv_usec*1e-6;}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb");fseek(f,0,SEEK_END);long n=ftell(f);fseek(f,0,SEEK_SET);
  unsigned char*b=malloc(n);if(fread(b,1,n,f)!=(size_t)n)return 1;fclose(f);
  unsigned k=0; double t0=now(); int it=atoi(argv[2]);
  for(int i=0;i<it;i++){k+=lzmesh_u19_runs(b,n,NULL);}
  double t1=now(); printf("k=%u it=%d secs=%.3f us_per_call=%.2f\n",k,it,t1-t0,(t1-t0)/it*1e6);
  return 0;
}
