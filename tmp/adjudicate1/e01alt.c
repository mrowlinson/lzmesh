#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint32_t u32le(uint8_t*p){return p[0]|p[1]<<8|p[2]<<16|p[3]<<24;}
static uint16_t u16le(uint8_t*p){return p[0]|p[1]<<8;}
static void trial(int level,size_t pre_AB,size_t L,int variant){
    size_t pre=pre_AB+2, n=pre+L;
    uint8_t *in=malloc(n),*enc=malloc(n+1000);
    for(size_t i=0;i<pre_AB;i++) in[i]=(i%2)?'B':'A';
    in[pre_AB]='C'; in[pre_AB+1]='D';
    for(size_t i=0;i<L;i++) in[pre+i]= variant? ((i%2)?'Y':'X') : ((i%2)?'B':'A');
    size_t e=compression_encode_buffer(enc,n+1000,in,n,NULL,(compression_algorithm)(0xE00|level));
    printf("preAB=%zu L=%zu var=%d e=%zu tag=%02x ",pre_AB,L,variant,e,enc[0]);
    if(enc[0]==0x01){uint16_t fo=u16le(enc+7);
        printf("tok=%u len=%u lit=%u dis=%u flags=%04x\n",u16le(enc+fo+2),u16le(enc+fo+4),u16le(enc+fo+6),u16le(enc+fo+8),u16le(enc+fo));}
    else printf("\n");
    free(in);free(enc);
}
int main(void){
    for(size_t pre=50;pre<=100;pre+=50) for(size_t L=6;L<=9;L+=3){trial(1,pre,L,0);trial(1,pre,L,1);}
    return 0;
}
