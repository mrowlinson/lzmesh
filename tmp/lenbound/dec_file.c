/* lenbound dec_file — decode src, compare to expected file bytes.
 * Usage: ./dec_file src.bin expected.bin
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
    if(argc<3){fprintf(stderr,"usage: %s src exp\n",argv[0]);return 2;}
    FILE *f=fopen(argv[1],"rb"); if(!f){perror("src");return 1;}
    fseek(f,0,SEEK_END); long sz=ftell(f); fseek(f,0,SEEK_SET);
    size_t ss=(size_t)sz; uint8_t *src=malloc(ss); fread(src,1,ss,f); fclose(f);
    FILE *g=fopen(argv[2],"rb"); if(!g){perror("exp");return 1;}
    fseek(g,0,SEEK_END); long esz=ftell(g); fseek(g,0,SEEK_SET);
    size_t es=(size_t)esz; uint8_t *exp=malloc(es?es:1); if(es) fread(exp,1,es,g); fclose(g);
    size_t cap=es+65536; if(cap<65536) cap=65536;
    uint8_t *dst=malloc(cap); memset(dst,0xCC,cap);
    size_t r=compression_decode_buffer(dst,cap,src,ss,NULL,COMPRESSION_LZMESH);
    printf("src=%s ss=%zu exp=%s es=%zu cap=%zu ret=%zu\n",argv[1],ss,argv[2],es,cap,r);
    if(r==0){printf("verdict=REJECT ret0\n");free(src);free(exp);free(dst);return 0;}
    size_t cmp=r<es?r:es; size_t fd=cmp;
    for(size_t i=0;i<cmp;i++) if(dst[i]!=exp[i]){fd=i;break;}
    int pm=(fd==cmp);
    printf("ret_eq_exp=%d prefix_match=%d first_diff=%zu\n",(r==es),pm,fd);
    if(r!=es) printf("verdict=LENGTH-MISMATCH ret=%zu es=%zu\n",r,es);
    else if(!pm) printf("verdict=CONTENT-MISMATCH diff=%zu got=%02x want=%02x\n",fd,dst[fd],exp[fd]);
    else printf("verdict=ACCEPT full-match\n");
    printf("dec_head:"); for(size_t i=0;i<r&&i<32;i++) printf(" %02x",dst[i]); printf("\n");
    free(src);free(exp);free(dst); return 0;
}
