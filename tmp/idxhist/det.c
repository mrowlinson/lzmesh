#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
int main(void){size_t n=65536;uint8_t*b=malloc(n),*e=malloc(n+1024);for(size_t j=0;j<n;j++)b[j]=(uint8_t)(' '+(j*7919%64));size_t s=compression_encode_buffer(e,n+1024,b,n,NULL,(compression_algorithm)0xE05);uint64_t h=146959;for(size_t j=0;j<s;j++){h^=e[j];h*=1099511628211ULL;}printf("enc=%zu hash=%llx\n",s,(unsigned long long)h);return 0;}
