#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint32_t u32le(uint8_t*p){return p[0]|p[1]<<8|p[2]<<16|p[3]<<24;}
static uint16_t u16le(uint8_t*p){return p[0]|p[1]<<8;}
int main(void){
    size_t n=1000;
    uint8_t *in=malloc(n),*enc=malloc(n+1000);
    for(size_t i=0;i<n;i++) in[i]='A'+(i%16); /* period16 → single distance d16 sb1 */
    size_t e=compression_encode_buffer(enc,n+1000,in,n,NULL,(compression_algorithm)0xE05);
    printf("e=%zu tag=%02x\n",e,enc[0]);
    uint16_t bo=u16le(enc+5),fo=u16le(enc+7);
    printf("bo=%u fo=%u flags=%04x tok=%u len=%u lit=%u dis=%u\n",bo,fo,u16le(enc+fo),u16le(enc+fo+2),u16le(enc+fo+4),u16le(enc+fo+6),u16le(enc+fo+8));
    printf("bitstream region [%u,%u):",bo,fo);
    for(unsigned i=bo;i<fo;i++) printf(" %02x",enc[i]);
    printf("\n");
    return 0;
}
