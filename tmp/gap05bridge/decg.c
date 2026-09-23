// decg.c — guard-page probe. mmap src+guard, scratch+guard. prints ret or CRASHES.
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(int a,char**v){
 if(a<3){fprintf(stderr,"usage: decg stream.bin cap\n");return 2;}
 FILE*f=fopen(v[1],"rb");fseek(f,0,SEEK_END);long n=ftell(f);fseek(f,0,SEEK_SET);
 long P=sysconf(_SC_PAGESIZE);
 long spages=(n+P-1)/P;
 uint8_t*src=mmap(NULL,(spages+1)*P,PROT_READ|PROT_WRITE,MAP_ANON|MAP_PRIVATE,-1,0);
 fread(src,1,n,f);fclose(f);
 mprotect(src+spages*P,P,PROT_NONE);
 size_t ds=compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
 long gpages=(ds+P-1)/P;
 uint8_t*scr=mmap(NULL,(gpages+1)*P,PROT_READ|PROT_WRITE,MAP_ANON|MAP_PRIVATE,-1,0);
 memset(scr,0,ds);
 mprotect(scr+gpages*P,P,PROT_NONE);
 size_t cap=atol(v[2]); uint8_t*dst=calloc(1,cap+64);
 size_t r=compression_decode_buffer(dst,cap,src,n,scr,COMPRESSION_LZMESH);
 printf("ret=%zu cap=%zu srcpages=%ld\n",r,cap,spages);
 return 0;
}
