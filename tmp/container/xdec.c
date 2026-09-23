/* xdec.c — decode with any algo (own code) */
#include <compression.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc, char **argv) {
    if (argc != 5) { fprintf(stderr,"usage: %s <algo> <in> <out> <cap>\n",argv[0]); return 1; }
    compression_algorithm a=0; const char *n=argv[1];
    if(!strcmp(n,"lzfse")) a=COMPRESSION_LZFSE;
    else if(!strcmp(n,"zlib")) a=COMPRESSION_ZLIB;
    else if(!strcmp(n,"lz4")) a=COMPRESSION_LZ4;
    else if(!strcmp(n,"lzma")) a=COMPRESSION_LZMA;
    else if(!strcmp(n,"lzmesh")) {
#ifdef COMPRESSION_LZMESH
        a=COMPRESSION_LZMESH;
#else
        a=(compression_algorithm)0xE05;
#endif
    }
    else { fprintf(stderr,"unknown %s\n",n); return 1; }
    FILE *f=fopen(argv[2],"rb"); if(!f){perror(argv[2]);return 1;}
    fseek(f,0,SEEK_END); long elen=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *enc=malloc(elen?elen:1);
    if(elen && fread(enc,1,elen,f)!=(size_t)elen){perror("fread");return 1;}
    fclose(f);
    size_t cap=strtoull(argv[4],0,0);
    uint8_t *out=malloc(cap?cap:1);
    size_t d=compression_decode_buffer(out,cap,enc,elen,NULL,a);
    printf("algo=%s enc=%ld cap=%zu dec=%zu\n",n,elen,cap,d);
    if(d>0 && d<=cap){ FILE *o=fopen(argv[3],"wb"); fwrite(out,1,d,o); fclose(o); }
    free(enc); free(out);
    return 0;
}
