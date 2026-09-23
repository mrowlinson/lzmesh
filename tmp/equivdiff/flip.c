/* flip.c — footer-flip negatives: Huffman+empty-bitstream, reserved mode 3.
 * From 02 S2.5/S3.2 prose (allowed): HUFFMAN requires non-empty bitstream (S3.2.c);
 * reserved modes 3-7 must reject (S2.5.b); Fetch else->-1 (SEMANTICS H-F).
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint16_t rd16(const uint8_t *p){return p[0]|(p[1]<<8);}
static void wr16(uint8_t *p,uint16_t v){p[0]=v&0xFF;p[1]=v>>8;}
int main(void){
    uint8_t *in=malloc(1<<20),*enc=malloc((1<<20)+65536),*dec=malloc(1<<20);
    int pass=0,fail=0;
#define CK(c,l) do{if(c){pass++;}else{fail++;printf("FLIP-FAIL %s\n",l);}}while(0)
    /* base: 10K run -> single comp block, empty bitstream (bso==fto), flags 0x0009 */
    memset(in,'A',10000);
    size_t e=compression_encode_buffer(enc,(1<<20)+65536,in,10000,NULL,COMPRESSION_LZMESH);
    printf("run10K e=%zu tag=%02x\n",e,enc[0]);
    if(enc[0]==0x01){
        uint16_t bso=rd16(enc+5),fto=rd16(enc+7);
        uint16_t fl=rd16(enc+fto);
        printf("bso=%u fto=%u flags=0x%04x empty_bs=%d\n",bso,fto,fl,bso==fto);
        /* T1: flip lit mode to HUFFMAN(2) with empty bitstream -> expect decode 0 */
        { uint8_t *m=malloc(e); memcpy(m,enc,e);
          wr16(m+fto,(fl&~0x7)|0x2);
          size_t d=compression_decode_buffer(dec,10000,m,e,NULL,COMPRESSION_LZMESH);
          CK(d==0,"huff+empty-bs should reject"); printf("T1 huff+empty d=%zu (want 0)\n",d);
          free(m); }
        /* T2: reserved mode 3 in lit -> expect 0 */
        { uint8_t *m=malloc(e); memcpy(m,enc,e);
          wr16(m+fto,(fl&~0x7)|0x3);
          size_t d=compression_decode_buffer(dec,10000,m,e,NULL,COMPRESSION_LZMESH);
          CK(d==0,"mode3 should reject"); printf("T2 mode3 d=%zu (want 0)\n",d);
          free(m); }
        /* T3: reserved mode 7 in dist + nonzero high flags bit12 -> expect 0 (mode) */
        { uint8_t *m=malloc(e); memcpy(m,enc,e);
          wr16(m+fto,(fl&~(0x7<<9))|(0x7<<9));
          size_t d=compression_decode_buffer(dec,10000,m,e,NULL,COMPRESSION_LZMESH);
          CK(d==0,"mode7-dist should reject"); printf("T3 mode7-dist d=%zu (want 0)\n",d);
          free(m); }
        /* T4: high reserved bits 15:12 set (modes kept legal) -> ? (OF-03, TBC: ignore vs reject) */
        { uint8_t *m=malloc(e); memcpy(m,enc,e);
          wr16(m+fto,fl|0xF000);
          size_t d=compression_decode_buffer(dec,10000,m,e,NULL,COMPRESSION_LZMESH);
          printf("T4 highbits d=%zu match=%d (OF-03: 0=reject,10000=ignore)\n",d,
              d==10000?memcmp(dec,in,10000)==0:-1);
          /* no CK: TBC, record only */ }
        /* T5: HUFFMAN+count0? flip dist (count0) to HUFFMAN -> expect 0 (S3.2.c / guard) */
        { uint8_t *m=malloc(e); memcpy(m,enc,e);
          wr16(m+fto,(fl&~(0x7<<9))|(0x2<<9));
          size_t d=compression_decode_buffer(dec,10000,m,e,NULL,COMPRESSION_LZMESH);
          CK(d==0,"huff-count0 should reject"); printf("T5 huff-dist-count0 d=%zu (want 0)\n",d);
          free(m); }
    }
    /* base2: text1K modes 2000 (non-empty bitstream) -> flip lit to mode 3 -> 0 */
    { const char *t="The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs. ";
      size_t tl=strlen(t); for(size_t i=0;i<1000;i++)in[i]=t[i%tl];
      e=compression_encode_buffer(enc,(1<<20)+65536,in,1000,NULL,COMPRESSION_LZMESH);
      if(enc[0]==0x01){
        uint16_t fto=rd16(enc+7); uint16_t fl=rd16(enc+fto);
        uint8_t *m=malloc(e); memcpy(m,enc,e); wr16(m+fto,(fl&~0x7)|0x3);
        size_t d=compression_decode_buffer(dec,1000,m,e,NULL,COMPRESSION_LZMESH);
        CK(d==0,"text lit mode3 reject"); printf("T6 text-mode3 d=%zu (want 0)\n",d);
        free(m);
      }
    }
    printf("FLIP pass=%d fail=%d\n",pass,fail);
    free(in);free(enc);free(dec);
    return fail?1:0;
}
