/* lenbound enc_any — encode arbitrary input file with LZMESH 0xE05.
 * Usage: ./enc_any in.bin out.bin
 * Prints enc size + hex.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(int argc, char **argv) {
    if (argc<3) { fprintf(stderr,"usage: %s in out\n",argv[0]); return 2; }
    FILE *f=fopen(argv[1],"rb"); if(!f){perror("in");return 1;}
    fseek(f,0,SEEK_END); long sz=ftell(f); fseek(f,0,SEEK_SET);
    if(sz<0){perror("ftell");return 1;}
    size_t n=(size_t)sz;
    uint8_t *in=malloc(n?n:1); if(!in) return 1;
    if(n && fread(in,1,n,f)!=n){perror("fread");return 1;}
    fclose(f);
    size_t cap=n+4096;
    uint8_t *enc=malloc(cap); if(!enc) return 1;
    size_t e=compression_encode_buffer(enc,cap,in,n,NULL,COMPRESSION_LZMESH);
    fprintf(stderr,"in=%zu enc=%zu\n",n,e);
    if(e==0){fprintf(stderr,"encode0\n");return 1;}
    FILE *o=fopen(argv[2],"wb"); if(!o){perror("out");return 1;}
    fwrite(enc,1,e,o); fclose(o);
    for(size_t i=0;i<e;i++) printf("%02x%s",enc[i],(i+1<e)?" ":"\n");
    free(in); free(enc);
    return 0;
}
