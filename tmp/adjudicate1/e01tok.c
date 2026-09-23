#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint32_t u32le(uint8_t*p){return p[0]|p[1]<<8|p[2]<<16|p[3]<<24;}
static uint16_t u16le(uint8_t*p){return p[0]|p[1]<<8;}
int main(int argc,char**argv){
    int level=atoi(argv[1]); size_t L=(size_t)atoll(argv[2]); int variant=atoi(argv[3]); /*0 match,1 nomatch*/
    size_t pre=102, n=pre+L;
    uint8_t *in=malloc(n),*enc=malloc(n+1000);
    for(int i=0;i<100;i++) in[i]=(i%2)?'B':'A';
    in[100]='C'; in[101]='D';
    for(size_t i=0;i<L;i++) in[pre+i]= variant? ((i%2)?'Y':'X') : ((i%2)?'B':'A');
    size_t e=compression_encode_buffer(enc,n+1000,in,n,NULL,(compression_algorithm)(0xE00|level));
    printf("L=%zu var=%d e=%zu tag=%02x ",L,variant,e,enc[0]);
    if(enc[0]==0x01){uint32_t ds=u32le(enc+1);uint16_t bo=u16le(enc+5),fo=u16le(enc+7);
        uint16_t fl=u16le(enc+fo),tc=u16le(enc+fo+2),lc=u16le(enc+fo+4),lic=u16le(enc+fo+6),dc=u16le(enc+fo+8);
        printf("ds=%u bo=%u fo=%u flags=%04x tok=%u len=%u lit=%u dis=%u\n",ds,bo,fo,fl,tc,lc,lic,dc);}
    else printf("ds=%u\n",u32le(enc+1));
    return 0;
}
