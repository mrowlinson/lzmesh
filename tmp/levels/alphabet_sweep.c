/* alphabet_sweep — entropy vs matches per level. Own code.
 * Random data over alphabet size A (2,4,8,16,32,64,128,256), 64k each, encode at 4 sels.
 * Also text-like with alphabet constraint.
 * Build: xcrun clang -O2 -o alphabet_sweep alphabet_sweep.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint64_t xs;
static void seed(uint64_t s){xs=s;for(int i=0;i<10;i++){xs^=xs>>12;xs^=xs<<25;xs^=xs>>27;xs*=0x2545F4914F6CDD1DULL;}}
static size_t enc_size(uint8_t *in,size_t n,int sel){
    size_t cap=n+65536+1024; if(cap<131072)cap=131072;
    uint8_t *enc=malloc(cap);
    size_t e=compression_encode_buffer(enc,cap,in,n,NULL,(compression_algorithm)sel);
    free(enc); return e;
}
int main(void){
    int sels[]={0xE00,0xE01,0xE05,0xE09};
    int alphas[]={2,4,8,16,32,64,128,256};
    size_t n=65536;
    uint8_t *b=malloc(n);
    printf("alpha,e00,e01,e05,e09,r00,r05\n");
    for(unsigned ai=0;ai<sizeof(alphas)/sizeof(alphas[0]);ai++){
        int A=alphas[ai];
        seed(0xA1BE7000+A);
        for(size_t i=0;i<n;i++){ xs^=xs>>12; xs^=xs<<25; xs^=xs>>27; xs*=0x2545F4914F6CDD1DULL; b[i]=(uint8_t)((xs>>33)%A); }
        size_t es[4]; for(int si=0;si<4;si++)es[si]=enc_size(b,n,sels[si]);
        printf("%d,%zu,%zu,%zu,%zu,%.4f,%.4f\n",A,es[0],es[1],es[2],es[3],(double)es[0]/n,(double)es[2]/n);
    }
    /* same but with byte values 0..A mapped to 'A'+val (printable) — controls for value range */
    printf("===printable-alphabet===\n");
    printf("alpha,e00,e01,e05,e09\n");
    for(unsigned ai=0;ai<sizeof(alphas)/sizeof(alphas[0]);ai++){
        int A=alphas[ai]; if(A>26) continue;
        seed(0xBEEF1000+A);
        for(size_t i=0;i<n;i++){ xs^=xs>>12; xs^=xs<<25; xs^=xs>>27; xs*=0x2545F4914F6CDD1DULL; b[i]=(uint8_t)('A'+((xs>>33)%A)); }
        size_t es[4]; for(int si=0;si<4;si++)es[si]=enc_size(b,n,sels[si]);
        printf("%d,%zu,%zu,%zu,%zu\n",A,es[0],es[1],es[2],es[3]);
    }
    free(b);
    return 0;
}
