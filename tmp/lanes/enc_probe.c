#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint16_t u16le(uint8_t *p){ return (uint16_t)p[0] | ((uint16_t)p[1]<<8); }
static uint32_t u32le(uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }

int main(int argc, char **argv){
    const char *inpath = argv[1];
    const char *outpath = argc>2? argv[2] : NULL;
    FILE *f = fopen(inpath,"rb");
    if(!f){ perror("fopen in"); return 1; }
    size_t cap=1<<16; size_t n=0;
    uint8_t *in = malloc(cap?cap:1);
    size_t r;
    while((r=fread(in+n,1,cap-n,f))>0){ n+=r; if(n==cap){cap*=2; in=realloc(in,cap);} }
    fclose(f);
    size_t encsz = n + 1024*1024 + 1024;
    // for large inputs, need bigger: use 2x+1MB
    if(encsz < n*2+1024) encsz = n*2+1024;
    uint8_t *enc = malloc(encsz);
    size_t e = compression_encode_buffer(enc, encsz, in, n, NULL, COMPRESSION_LZMESH);
    fprintf(stderr,"in=%zu enc=%zu dec_scratch=%zu enc_scratch=%zu\n", n, e,
        compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
        compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    if(e==0){ fprintf(stderr,"encode returned 0\n"); return 2; }
    if(outpath){
        FILE *o=fopen(outpath,"wb");
        if(!o){perror("fopen out");return 1;}
        fwrite(enc,1,e,o); fclose(o);
    } else {
        fwrite(enc,1,e,stdout);
    }
    // framing walk (own): tag 00 raw (5+u32), 01 compressed (footer_off+10), FF end
    size_t pos=0; int blk=0; size_t sum_raw=0;
    while(1){
        if(pos>=e){ fprintf(stderr,"WALK-FAIL: pos %zu >= e %zu no terminator\n",pos,e); return 3; }
        uint8_t tag=enc[pos];
        if(tag==0xFF){
            fprintf(stderr,"walk: blocks=%d sum_raw=%zu term_pos=%zu total=%zu trailing=%zu\n",
                blk,sum_raw,pos,e,e-pos-1);
            if(pos+1!=e) fprintf(stderr,"WALK-WARN: trailing bytes %zu\n",e-pos-1);
            if(sum_raw!=n) fprintf(stderr,"WALK-WARN: sum_raw %zu != in %zu\n",sum_raw,n);
            break;
        } else if(tag==0x00){
            if(pos+5>e){fprintf(stderr,"WALK-FAIL: raw header truncated\n");return 3;}
            uint32_t rs=u32le(enc+pos+1);
            fprintf(stderr,"blk%d RAW pos=%zu raw_size=%u blen=%u\n",blk,pos,rs,5+rs);
            sum_raw+=rs; pos+=5+(size_t)rs; blk++;
        } else if(tag==0x01){
            if(pos+9>e){fprintf(stderr,"WALK-FAIL: comp header truncated\n");return 3;}
            uint32_t ds=u32le(enc+pos+1);
            uint16_t bo=u16le(enc+pos+5), fo=u16le(enc+pos+7);
            fprintf(stderr,"blk%d COMP pos=%zu decoded=%u bo=%u fo=%u blen=%u\n",blk,pos,ds,bo,fo,fo+10);
            sum_raw+=ds; pos+=(size_t)fo+10; blk++;
            if(blk>100000){fprintf(stderr,"WALK-FAIL: too many blocks\n");return 3;}
        } else {
            fprintf(stderr,"WALK-FAIL: bad tag 0x%02x at pos %zu\n",tag,pos);
            return 3;
        }
    }
    // roundtrip check
    uint8_t *dec=malloc(n?n:1);
    size_t d=compression_decode_buffer(dec,n?n:1,enc,e,NULL,COMPRESSION_LZMESH);
    fprintf(stderr,"dec=%zu match=%d\n",d, n==0? (d==0):(d==n && memcmp(in,dec,n)==0));
    return 0;
}
