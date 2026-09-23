/* lldb_multi.c — multi-block input for HC C1 (block-end flush). */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(void){
    static uint8_t in[600000], enc[700000], dec[600000];
    srand(1234);
    for(size_t i=0;i<500000;i++) in[i]=rand()%16;
    size_t e=compression_encode_buffer(enc,sizeof enc,in,500000,NULL,COMPRESSION_LZMESH);
    size_t d=compression_decode_buffer(dec,sizeof dec,enc,e,NULL,COMPRESSION_LZMESH);
    printf("multi500K e=%zu d=%zu ok=%d\n",e,d,d==500000&&memcmp(in,dec,500000)==0);
    /* count blocks via tags */
    size_t pos=0,nb=0;
    while(pos<e){ uint8_t t=enc[pos]; if(t==0xFF)break;
        if(t==0x00){ uint32_t ds=enc[pos+1]|(enc[pos+2]<<8)|(enc[pos+3]<<16)|(enc[pos+4]<<24); pos+=5+ds; nb++; }
        else if(t==0x01){ uint16_t fto=enc[pos+7]|(enc[pos+8]<<8); pos+=fto+10; nb++; }
        else break; }
    printf("blocks=%zu\n",nb);
    return 0;
}
