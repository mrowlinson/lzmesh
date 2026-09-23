#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc, char **argv){
    if(argc<4){ fprintf(stderr,"usage: %s <sel-hex> <in> <out>\n",argv[0]); return 2; }
    unsigned sel=(unsigned)strtoul(argv[1],NULL,0);
    FILE *f=fopen(argv[2],"rb"); if(!f){perror("in");return 2;}
    fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *in=malloc(n>0?n:1);
    if(n>0 && fread(in,1,n,f)!=(size_t)n){perror("fread");return 2;}
    fclose(f);
    size_t cap=(size_t)(n>0?n:1)+1048576+1024;
    uint8_t *enc=malloc(cap);
    size_t e=compression_encode_buffer(enc,cap,in,n,NULL,(compression_algorithm)sel);
    if(e==0){ printf("ENCODE0\n"); return 0; }
    FILE *o=fopen(argv[3],"wb"); fwrite(enc,1,e,o); fclose(o);
    printf("%zu\n",e);
    return 0;
}
