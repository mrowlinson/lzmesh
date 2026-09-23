/* foot.c — dump footer counts for compressed blocks (own harness).
 * Footer layout from 02 S2.5 (allowed doc): 10 bytes at footer_offset:
 *   +0 u16le flags, +2 token_count, +4 length_count, +6 literal_count, +8 distance_count
 * Prints per-block footer + derived sums.
 * Build: xcrun clang -O2 -o foot foot.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint32_t rd32le(const uint8_t *p){ return ((uint32_t)p[0])|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint16_t rd16le(const uint8_t *p){ return (uint16_t)(p[0]|(p[1]<<8)); }
int main(int argc,char**argv){
    if(argc<2){ fprintf(stderr,"usage: foot in.bin\n"); return 2; }
    FILE*f=fopen(argv[1],"rb"); if(!f){perror("fopen");return 2;}
    fseek(f,0,SEEK_END); long len=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t*in=malloc(len>0?len:1); if(len>0 && fread(in,1,len,f)!=((size_t)len))return 3; fclose(f);
    size_t enccap=len+1024+len/100; if(enccap<1024)enccap=1024;
    uint8_t*enc=malloc(enccap);
    size_t e=compression_encode_buffer(enc,enccap,in,len,NULL,COMPRESSION_LZMESH);
    if(e==0){enccap=len*2+1024; enc=realloc(enc,enccap); e=compression_encode_buffer(enc,enccap,in,len,NULL,COMPRESSION_LZMESH);}
    printf("# in=%ld enc=%zu\n",len,e);
    if(e==0){printf("# ENC0\n");return 0;}
    size_t pos=0; long idx=0;
    printf("# idx,tag,off,ds,bo,fo,el,flags,tok,lenc,litc,distc,sum1,sum2\n");
    while(1){
        if(pos>=e)break;
        uint8_t tag=enc[pos];
        if(tag==0xFF)break;
        else if(tag==0x00){ uint32_t ds=rd32le(enc+pos+1); size_t bl=5+ds;
            printf("%ld,0x00,%zu,%u,NA,NA,%zu,NA,NA,NA,NA,NA,NA,NA\n",idx,pos,ds,bl);
            pos+=bl; idx++; }
        else if(tag==0x01){
            uint32_t ds=rd32le(enc+pos+1); uint16_t bo=rd16le(enc+pos+5); uint16_t fo=rd16le(enc+pos+7);
            size_t bl=fo+10;
            uint8_t*fp=enc+pos+fo;
            uint16_t flags=rd16le(fp+0), tok=rd16le(fp+2), lenc=rd16le(fp+4), litc=rd16le(fp+6), distc=rd16le(fp+8);
            long sum1=(long)lenc+(long)litc+(long)tok+5L*(long)distc;
            long sum2=(long)litc+(long)lenc+(long)tok; /* without distance weight */
            printf("%ld,0x01,%zu,%u,%u,%u,%zu,0x%04x,%u,%u,%u,%u,%ld,%ld\n",idx,pos,ds,bo,fo,bl,flags,tok,lenc,litc,distc,sum1,sum2);
            pos+=bl; idx++;
        } else { printf("# BADTAG %02x\n",tag); break; }
    }
    free(in); free(enc); return 0;
}
