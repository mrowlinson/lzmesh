/* forge_decode.c - feed hand-built streams to Apple decoder */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(int argc,char**argv){
    if(argc<3){fprintf(stderr,"usage: %s <encfile> <dec_capacity>\n",argv[0]);return 2;}
    FILE*f=fopen(argv[1],"rb"); if(!f){perror("fopen");return 1;}
    fseek(f,0,SEEK_END); long elen=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t*enc=malloc(elen>0?elen:1);
    if(elen>0)fread(enc,1,elen,f); fclose(f);
    size_t cap=(size_t)strtoul(argv[2],NULL,0);
    uint8_t*dec=malloc(cap>0?cap:1);
    memset(dec,0xCC,cap);
    size_t d=compression_decode_buffer(dec,cap,enc,elen,NULL,COMPRESSION_LZMESH);
    printf("elen=%ld cap=%zu ret=%zu\n",elen,cap,d);
    if(d>0){
        printf("out hex (%zu): ",d);
        for(size_t i=0;i<d&&i<128;i++)printf("%02x ",dec[i]);
        if(d>128)printf("...");
        printf("\n");
        printf("out ascii: ");
        for(size_t i=0;i<d&&i<128;i++){int c=dec[i]; putchar((c>=32&&c<127)?c:'.');}
        printf("\n");
    }
    free(enc);free(dec);
    return 0;
}
