/* append_gain — clean min-match via append, no overwrite confound. Own code.
 * Prefix = 8k text (or 8k random for control). Suffix L = random vs copy-of-prefix[0..L).
 * Gain = size(random-suffix) - size(match-suffix). Positive = match exploited.
 * Build: xcrun clang -O2 -o append_gain append_gain.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint8_t *read_file(const char *p,size_t *n){
    FILE *f=fopen(p,"rb"); if(!f){perror(p);return NULL;}
    fseek(f,0,SEEK_END); long sz=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *b=malloc(sz); if(fread(b,1,sz,f)!=(size_t)sz){perror("fread");fclose(f);free(b);return NULL;}
    fclose(f); *n=sz; return b;
}
static size_t enc_size(uint8_t *in,size_t n,int sel){
    size_t cap=n+65536+1024; if(cap<131072)cap=131072;
    uint8_t *enc=malloc(cap);
    size_t e=compression_encode_buffer(enc,cap,in,n,NULL,(compression_algorithm)sel);
    free(enc); return e;
}
static uint64_t xs;
static void seed(uint64_t s){xs=s;for(int i=0;i<10;i++){xs^=xs>>12;xs^=xs<<25;xs^=xs>>27;xs*=0x2545F4914F6CDD1DULL;}}
int main(void){
    /* prefix 8k text */
    size_t pn=0; uint8_t *pfull=read_file("corpora/text_16k.bin",&pn);
    size_t pre=8192;
    uint8_t *prefix=malloc(pre); memcpy(prefix,pfull,pre); free(pfull);
    int sels[]={0xE00,0xE01,0xE05,0xE09};
    printf("L,total,e00_rand,e00_match,g00,e01_rand,e01_match,g01,e05_rand,e05_match,g05,e09_rand,e09_match,g09\n");
    int lens[]={1,2,4,8,9,10,16,32,64,128,256,512,1024,2048};
    for(unsigned li=0;li<sizeof(lens)/sizeof(lens[0]);li++){
        int L=lens[li];
        size_t total=pre+L;
        uint8_t *bufR=malloc(total), *bufM=malloc(total);
        memcpy(bufR,prefix,pre); memcpy(bufM,prefix,pre);
        /* random suffix */
        seed(0x5EED0000+L);
        for(int i=0;i<L;i++){xs^=xs>>12;xs^=xs<<25;xs^=xs>>27;xs*=0x2545F4914F6CDD1DULL; bufR[pre+i]=(uint8_t)(xs>>33);}
        /* match suffix: copy prefix[0..L) */
        memcpy(bufM+pre,prefix,L);
        size_t r[4],m[4]; long g[4];
        for(int i=0;i<4;i++){r[i]=enc_size(bufR,total,sels[i]); m[i]=enc_size(bufM,total,sels[i]); g[i]=(long)r[i]-(long)m[i];}
        printf("%d,%zu,%zu,%zu,%ld,%zu,%zu,%ld,%zu,%zu,%ld,%zu,%zu,%ld\n",L,total,r[0],m[0],g[0],r[1],m[1],g[1],r[2],m[2],g[2],r[3],m[3],g[3]);
        free(bufR); free(bufM);
    }
    free(prefix);
    return 0;
}
