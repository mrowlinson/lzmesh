#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){
    int level=atoi(argv[1]); size_t L=(size_t)atoll(argv[2]); int variant=atoi(argv[3]);
    size_t pre=102, n=pre+L;
    uint8_t *in=malloc(n),*enc=malloc(n+1000);
    for(int i=0;i<100;i++) in[i]=(i%2)?'B':'A';
    in[100]='C'; in[101]='D';
    for(size_t i=0;i<L;i++) in[pre+i]= variant? ((i%2)?'Y':'X') : ((i%2)?'B':'A');
    size_t e=compression_encode_buffer(enc,n+1000,in,n,NULL,(compression_algorithm)(0xE00|level));
    for(size_t i=0;i<e;i++) printf("%02x%s",enc[i],i+1<e?" ":"\n");
    return 0;
}
