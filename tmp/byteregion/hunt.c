#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint16_t rd16le(uint8_t *p){ return (uint16_t)(p[0]|(p[1]<<8)); }
int main(void){
    // hunt: lit RAW/REPEAT + tok HUFFMAN (middle skip)
    for(int seed=1;seed<500;seed++){
        for(int alpha=4;alpha<=16;alpha*=4){
            size_t n=800; uint8_t *in=malloc(n); srand(seed*100+alpha);
            for(size_t i=0;i<n;i++) in[i]=rand()%alpha;
            size_t ec=n+4096; uint8_t *enc=malloc(ec);
            size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
            if(e>0 && enc[0]==0x01){
                uint16_t bo=rd16le(enc+5),fo=rd16le(enc+7);
                uint8_t *ftr=enc+fo; uint16_t fl=rd16le(ftr);
                int m0=fl&7,m1=(fl>>3)&7,m2=(fl>>6)&7,m3=(fl>>9)&7;
                uint16_t tc=rd16le(ftr+2),lc=rd16le(ftr+4),litc=rd16le(ftr+6),dc=rd16le(ftr+8);
                if(m0!=2 && m1==2){
                    printf("seed %d a%d n=%zu e=%zu br=%d bit=%d m=[%d,%d,%d,%d] c t%u l%u lit%u d%u\n",
                        seed,alpha,n,e,bo-9,fo-bo,m0,m1,m2,m3,tc,lc,litc,dc);
                    free(in);free(enc); goto done1;
                }
            }
            free(in);free(enc);
        }
    }
done1:
    // hunt: REPEAT count large (>=5)
    for(int seed=1;seed<500;seed++){
        size_t n=1500; uint8_t *in=malloc(n); srand(seed);
        for(size_t i=0;i<n;i++) in[i]=rand()%2;
        size_t ec=n+4096; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        if(e>0 && enc[0]==0x01){
            uint16_t bo=rd16le(enc+5),fo=rd16le(enc+7);
            uint8_t *ftr=enc+fo; uint16_t fl=rd16le(ftr);
            int m0=fl&7,m1=(fl>>3)&7,m2=(fl>>6)&7,m3=(fl>>9)&7;
            uint16_t tc=rd16le(ftr+2),lc=rd16le(ftr+4),litc=rd16le(ftr+6),dc=rd16le(ftr+8);
            if((m0==1&&litc>=5)||(m1==1&&tc>=5)||(m2==1&&lc>=5)||(m3==1&&dc>=5)){
                printf("REPEAT-big seed %d br=%d m=[%d,%d,%d,%d] c t%u l%u lit%u d%u\n",
                    seed,bo-9,m0,m1,m2,m3,tc,lc,litc,dc);
                free(in);free(enc); goto done2;
            }
        }
        free(in);free(enc);
    }
done2:
    // hunt: empty substream (count 0) with non-empty bitstream, to test HUFF0
    for(int seed=1;seed<300;seed++){
        size_t n=600; uint8_t *in=malloc(n); srand(seed+9000);
        for(size_t i=0;i<n;i++) in[i]='A'+(rand()%3);
        size_t ec=n+4096; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        if(e>0 && enc[0]==0x01){
            uint16_t bo=rd16le(enc+5),fo=rd16le(enc+7);
            if(fo-bo==0) { free(in);free(enc); continue; }
            uint8_t *ftr=enc+fo; uint16_t tc=rd16le(ftr+2),lc=rd16le(ftr+4),litc=rd16le(ftr+6),dc=rd16le(ftr+8);
            if(tc==0||lc==0||litc==0||dc==0){
                uint16_t fl=rd16le(ftr);
                printf("empty+bit seed %d br=%d bit=%d m=[%d,%d,%d,%d] c t%u l%u lit%u d%u\n",
                    seed,bo-9,fo-bo,fl&7,(fl>>3)&7,(fl>>6)&7,(fl>>9)&7,tc,lc,litc,dc);
                free(in);free(enc); goto done3;
            }
        }
        free(in);free(enc);
    }
done3:
    return 0;
}
