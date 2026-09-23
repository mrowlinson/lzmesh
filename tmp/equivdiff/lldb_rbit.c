/* lldb_rbit.c — match-heavy inputs to fire 8B extender + rbit. */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(void) {
    static uint8_t in[200000], enc[300000], dec[200000];
    /* overlap dist 100 len 20000 */
    for (size_t i=0;i<100;i++) in[i]=0xC0+(i&0x3F);
    for (size_t i=0;i<20000;i++) in[100+i]=in[i];
    size_t e1=compression_encode_buffer(enc,sizeof enc,in,20100,NULL,COMPRESSION_LZMESH);
    size_t d1=compression_decode_buffer(dec,sizeof dec,enc,e1,NULL,COMPRESSION_LZMESH);
    printf("ovlp100 e=%zu d=%zu ok=%d\n",e1,d1,d1==20100&&memcmp(in,dec,20100)==0);
    /* period 45 text-like 100K (many matches) */
    const char *t="The quick brown fox jumps over the lazy dog. 0123456789!@#";
    size_t tl=strlen(t);
    for (size_t i=0;i<100000;i++) in[i]=t[i%tl];
    size_t e2=compression_encode_buffer(enc,sizeof enc,in,100000,NULL,COMPRESSION_LZMESH);
    size_t d2=compression_decode_buffer(dec,sizeof dec,enc,e2,NULL,COMPRESSION_LZMESH);
    printf("per45 e=%zu d=%zu ok=%d\n",e2,d2,d2==100000&&memcmp(in,dec,100000)==0);
    /* rbit-k style: 8B words differing at each bit, repeated to force extension */
    for (int k=0;k<64;k++) {
        uint64_t base=0x0123456789ABCDEFULL, mod=base^(1ULL<<k);
        size_t off=k*256;
        memcpy(in+off,&base,8);
        for(int r=1;r<30;r++) memcpy(in+off+r*8,&base,8);
        memcpy(in+off+240,&mod,8);
    }
    size_t e3=compression_encode_buffer(enc,sizeof enc,in,64*256,NULL,COMPRESSION_LZMESH);
    size_t d3=compression_decode_buffer(dec,sizeof dec,enc,e3,NULL,COMPRESSION_LZMESH);
    printf("rbitk e=%zu d=%zu ok=%d\n",e3,d3,d3==64*256&&memcmp(in,dec,64*256)==0);
    return 0;
}
