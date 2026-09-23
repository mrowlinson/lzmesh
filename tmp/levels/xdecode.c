/* xdecode — cross-decode matrix. Own code, live host codec.
 * For each corpus, encode at each accepted sel, decode at each accepted sel + rejected sels.
 * Reports roundtrip success + byte equality.
 * Build: xcrun clang -O2 -o xdecode xdecode.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint8_t *read_file(const char *p,size_t *n){
    FILE *f=fopen(p,"rb"); if(!f){perror(p);return NULL;}
    fseek(f,0,SEEK_END); long sz=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *b=malloc(sz?sz:1);
    if(sz&&fread(b,1,sz,f)!=(size_t)sz){perror("fread");fclose(f);free(b);return NULL;}
    fclose(f); *n=sz; return b;
}
int main(void){
    const char *files[]={
        "corpora/text_4k.bin","corpora/text_64k.bin","corpora/text_1m.bin",
        "corpora/binary_64k.bin","corpora/random_64k.bin",
        "corpora/period1_64k.bin","corpora/period64_64k.bin","corpora/period256_64k.bin",
        "corpora/repblk1k_64k.bin","corpora/zeros_4k.bin",
    };
    int acc[]={0xE00,0xE01,0xE05,0xE09};
    const char *an[]={"E00","E01","E05","E09"};
    int rej[]={0xE02,0xE03,0xE04,0xE06,0xE0A,0xE0F};
    printf("===4x4 cross-decode (encode_row x decode_col), 1=byte-identical roundtrip===\n");
    for(unsigned fi=0;fi<sizeof(files)/sizeof(files[0]);fi++){
        size_t n=0; uint8_t *in=read_file(files[fi],&n); if(!in)return 1;
        size_t cap=n+65536+1024; if(cap<131072)cap=131072;
        uint8_t *enc=malloc(cap); uint8_t *dec=malloc(n?n:1);
        printf("--- %s n=%zu ---\n",files[fi],n);
        printf("enc\\dec,E00,E01,E05,E09\n");
        for(int ei=0;ei<4;ei++){
            memset(enc,0xAA,cap);
            size_t e=compression_encode_buffer(enc,cap,in,n,NULL,(compression_algorithm)acc[ei]);
            printf("%s(%zu),",an[ei],e);
            for(int di=0;di<4;di++){
                int ok=0; size_t d=0;
                if(e>0){
                    memset(dec,0,n?n:1);
                    d=compression_decode_buffer(dec,n,enc,e,NULL,(compression_algorithm)acc[di]);
                    ok=(d==n&&memcmp(dec,in,n)==0);
                }
                printf("%d",ok);
                if(di<3)printf(",");
            }
            printf("\n");
        }
        /* rejected decode selectors on E05 stream */
        {
            memset(enc,0xAA,cap);
            size_t e=compression_encode_buffer(enc,cap,in,n,NULL,(compression_algorithm)0xE05);
            printf("E05-stream-decoded-with-rejected:");
            for(unsigned ri=0;ri<sizeof(rej)/sizeof(rej[0]);ri++){
                memset(dec,0,n?n:1);
                size_t d=compression_decode_buffer(dec,n,enc,e,NULL,(compression_algorithm)rej[ri]);
                int ok=(d==n&&memcmp(dec,in,n)==0);
                printf(" 0x%03X:%d(d=%zu)",rej[ri],ok,d);
            }
            printf("\n");
        }
        /* foreign decode: try LZ4/ZLIB/LZFSE on E05 stream (expect 0) */
        {
            memset(enc,0xAA,cap);
            size_t e=compression_encode_buffer(enc,cap,in,n,NULL,(compression_algorithm)0xE05);
            int foreign[]={0x100,0x205,0x801,0x702,0xD05};
            const char *fn[]={"LZ4","ZLIB","LZFSE","LZBITMAP","LZRAVEN"};
            printf("E05-stream-decoded-with-foreign:");
            for(int k=0;k<5;k++){
                memset(dec,0,n?n:1);
                size_t d=compression_decode_buffer(dec,n,enc,e,NULL,(compression_algorithm)foreign[k]);
                printf(" %s:%zu",fn[k],d);
            }
            printf("\n");
        }
        free(in); free(enc); free(dec);
    }
    return 0;
}
