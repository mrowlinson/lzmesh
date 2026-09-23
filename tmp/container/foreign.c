/* foreign.c — encode with sibling algos via Apple API (own code) */
#include <compression.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc, char **argv) {
    if (argc != 4) { fprintf(stderr,"usage: %s <algo> <in> <out>\n algo=lzfse|zlib|lz4|lzma|lzmesh\n",argv[0]); return 1; }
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
    else { fprintf(stderr,"unknown algo %s\n",n); return 1; }
    FILE *f=fopen(argv[2],"rb"); if(!f){perror(argv[2]);return 1;}
    fseek(f,0,SEEK_END); long ilen=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *in=malloc(ilen?ilen:1);
    if(ilen && fread(in,1,ilen,f)!=(size_t)ilen){perror("fread");return 1;}
    fclose(f);
    size_t ocap=ilen+1024*1024+64; if(ocap<1024)ocap=1024;
    uint8_t *out=malloc(ocap);
    size_t e=compression_encode_buffer(out,ocap,in,ilen,NULL,a);
    printf("algo=%s in=%ld enc=%zu\n",n,ilen,e);
    if(e>0){ FILE *o=fopen(argv[3],"wb"); if(!o){perror(argv[3]);return 1;} fwrite(out,1,e,o); fclose(o); }
    free(in); free(out);
    return 0;
}
