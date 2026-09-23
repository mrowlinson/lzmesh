/* minmatch — isolated match gain vs length in compressible base. Own code.
 * Base = text_16k (compressible, blocks already compressed). Plant copy of base[0..L) at off 8192.
 * Measure enc size vs L per level. Gain step reveals min-match per level.
 * Also same with binary base.
 * Build: xcrun clang -O2 -o minmatch minmatch.c -lcompression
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
static void sweep(const char *basepath){
    size_t n=0; uint8_t *base=read_file(basepath,&n); if(!base)exit(1);
    int sels[]={0xE00,0xE01,0xE05,0xE09};
    size_t base_es[4]; for(int i=0;i<4;i++)base_es[i]=enc_size(base,n,sels[i]);
    printf("===base %s n=%zu baseline e00=%zu e01=%zu e05=%zu e09=%zu===\n",basepath,n,base_es[0],base_es[1],base_es[2],base_es[3]);
    printf("L,e00,d00,e01,d01,e05,d05,e09,d09\n");
    int lens[]={1,2,3,4,5,6,7,8,9,10,12,16,24,32,48,64,96,128,256,512};
    for(unsigned li=0;li<sizeof(lens)/sizeof(lens[0]);li++){
        int L=lens[li];
        uint8_t *buf=malloc(n); memcpy(buf,base,n);
        if(8192+L<=(int)n) memcpy(buf+8192,buf,L);
        size_t es[4]; for(int i=0;i<4;i++)es[i]=enc_size(buf,n,sels[i]);
        long d[4]; for(int i=0;i<4;i++)d[i]=(long)es[i]-(long)base_es[i];
        printf("%d,%zu,%ld,%zu,%ld,%zu,%ld,%zu,%ld\n",L,es[0],d[0],es[1],d[1],es[2],d[2],es[3],d[3]);
        free(buf);
    }
    free(base);
}
int main(void){
    sweep("corpora/text_16k.bin");
    sweep("corpora/binary_16k.bin");
    return 0;
}
