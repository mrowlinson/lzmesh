/* lldb_huff.c — Huffman-triggering mini for H-D1 logging. */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(void) {
    static uint8_t in[300000], enc[400000], dec[300000];
    const char *t="The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs. ";
    size_t tl=strlen(t);
    for (size_t i=0;i<1000;i++) in[i]=t[i%tl];
    size_t e1=compression_encode_buffer(enc,sizeof enc,in,1000,NULL,COMPRESSION_LZMESH);
    size_t d1=compression_decode_buffer(dec,sizeof dec,enc,e1,NULL,COMPRESSION_LZMESH);
    printf("text1K e=%zu d=%zu ok=%d\n",e1,d1,d1==1000&&memcmp(in,dec,1000)==0);
    srand(1234);
    /* advance rand to match hunthuff state? hunthuff text loop consumed 0 rands (text only), then rnd a=16 n=5000 first. So fresh srand(1234) + 5000 rands %16. */
    for (size_t i=0;i<5000;i++) in[i]=rand()%16;
    size_t e2=compression_encode_buffer(enc,sizeof enc,in,5000,NULL,COMPRESSION_LZMESH);
    size_t d2=compression_decode_buffer(dec,sizeof dec,enc,e2,NULL,COMPRESSION_LZMESH);
    printf("rnd16-5K e=%zu d=%zu ok=%d\n",e2,d2,d2==5000&&memcmp(in,dec,5000)==0);
    return 0;
}
