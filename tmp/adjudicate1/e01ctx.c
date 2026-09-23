#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){
    int level=atoi(argv[1]); size_t L=(size_t)atoll(argv[2]);
    /* GRAMMAR-style: AB*50 + CD + AB*L vs AB*50 + CD + XY*L(random-ish distinct) */
    size_t pre=100+2;
    size_t n=pre+L;
    uint8_t *in=malloc(n),*in2=malloc(n),*enc=malloc(n+1000);
    for(int i=0;i<100;i++) in[i]=(i%2)?'B':'A';
    in[100]='C'; in[101]='D';
    for(size_t i=0;i<L;i++) in[pre+i]=(i%2)?'B':'A';
    memcpy(in2,in,n);
    for(size_t i=0;i<L;i++) in2[pre+i]=(i%2)?'Y':'X';
    size_t e=compression_encode_buffer(enc,n+1000,in,n,NULL,(compression_algorithm)(0xE00|level));
    size_t e2=compression_encode_buffer(enc,n+1000,in2,n,NULL,(compression_algorithm)(0xE00|level));
    printf("e01ctx L=%zu level=%d e_match=%zu e_nomatch=%zu gain=%zd\n",L,level,e,e2,(ssize_t)e2-(ssize_t)e);
    return 0;
}
