/* walk.c — own block-walk harness, clean-room budget track.
 * Encodes stdin/file with COMPRESSION_LZMESH (0xE05), walks blocks.
 * Block walk (from allowed docs KICKOFF + 02 S2.8, re-verified here):
 *   tag 0x00: advance 5 + u32le(decoded_size @+1), payload verbatim
 *   tag 0x01: advance u16le(footer_offset @+7) + 10
 *   tag 0xFF: terminator, must land on final byte
 * Prints per-block CSV + verification summary.
 * Build: xcrun clang -O2 -o walk walk.c -lcompression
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

int main(int argc, char **argv){
    const char *inpath = (argc>1)? argv[1] : NULL;
    const char *outraw = NULL; /* optional: write encoded stream to file */
    for(int i=2;i<argc;i++){ if(strcmp(argv[i],"--dump")==0 && i+1<argc){ outraw=argv[++i]; } }
    FILE *f = inpath? fopen(inpath,"rb") : stdin;
    if(!f){ perror("fopen"); return 2; }
    size_t cap=1<<20, len=0;
    uint8_t *in=malloc(cap);
    if(!in) return 3;
    size_t r;
    while((r=fread(in+len,1,cap-len,f))>0){ len+=r; if(len==cap){ cap*=2; in=realloc(in,cap); if(!in) return 3; } }
    if(inpath) fclose(f);

    size_t enccap = len + 1024 + len/100; /* plenty; worst case +6 per spec but be safe */
    if(enccap < 1024) enccap=1024;
    uint8_t *enc=malloc(enccap);
    if(!enc) return 3;
    size_t e = compression_encode_buffer(enc, enccap, in, len, NULL, COMPRESSION_LZMESH);
    if(e==0){
        /* retry with bigger buffer (should not happen, but be explicit) */
        enccap = len*2+1024;
        enc=realloc(enc,enccap);
        e = compression_encode_buffer(enc, enccap, in, len, NULL, COMPRESSION_LZMESH);
    }
    printf("# in_len=%zu enc_len=%zu\n", len, e);
    if(e==0){ printf("# ENCODE_RETURNED_0\n"); free(in); free(enc); return 0; }
    if(outraw){
        FILE *of=fopen(outraw,"wb");
        if(of){ fwrite(enc,1,e,of); fclose(of); }
    }

    /* block walk */
    size_t pos=0;
    long nblocks=0;
    unsigned long long sum_decoded=0;
    int ok=1;
    printf("# idx,tag,offset,decoded_size,bitstream_off,footer_off,enc_len\n");
    while(1){
        if(pos>=e){ printf("# WALK_OVERRUN pos=%zu e=%zu\n",pos,e); ok=0; break; }
        uint8_t tag=enc[pos];
        if(tag==0xFF){
            printf("# terminator_at=%zu expect=%zu trailing=%lld\n", pos, e-1, (long long)(e-1-pos));
            if(pos!=e-1) ok=0;
            break;
        } else if(tag==0x00){
            if(pos+5>e){ printf("# TRUNC_RAW_HDR\n"); ok=0; break; }
            uint32_t ds=rd32le(enc+pos+1);
            size_t blen=5+(size_t)ds;
            uint16_t bo=0,fo=0;
            printf("%ld,0x00,%zu,%u,NA,NA,%zu\n",nblocks,pos,ds,blen);
            /* payload verbatim check vs input at running offset */
            if(sum_decoded+ds>len){ printf("# RAW_SUM_EXCEEDS_INPUT\n"); ok=0; }
            else if(ds>0 && memcmp(enc+pos+5, in+sum_decoded, ds)!=0){
                printf("# RAW_PAYLOAD_MISMATCH blk=%ld\n",nblocks); ok=0;
            }
            if(ds==0){ printf("# RAW_ZERO_DECODED\n"); ok=0; }
            if(pos+blen>e){ printf("# RAW_OVERRUN\n"); ok=0; break; }
            (void)bo; (void)fo;
            sum_decoded+=ds; pos+=blen; nblocks++;
        } else if(tag==0x01){
            if(pos+9>e){ printf("# TRUNC_COMP_HDR\n"); ok=0; break; }
            uint32_t ds=rd32le(enc+pos+1);
            uint16_t bo=rd16le(enc+pos+5);
            uint16_t fo=rd16le(enc+pos+7);
            size_t blen=(size_t)fo+10;
            printf("%ld,0x01,%zu,%u,%u,%u,%zu\n",nblocks,pos,ds,bo,fo,blen);
            if(ds==0){ printf("# COMP_ZERO_DECODED\n"); ok=0; }
            if(bo<9){ printf("# COMP_BO_LT9 blk=%ld bo=%u\n",nblocks,bo); ok=0; }
            if(bo>fo){ printf("# COMP_BO_GT_FO blk=%ld\n",nblocks); ok=0; }
            if(!((size_t)fo < (size_t)ds)){ printf("# COMP_FO_GE_DS blk=%ld fo=%u ds=%u (C6?)\n",nblocks,fo,ds); /* note, not fatal for walk */ }
            if(pos+blen>e){ printf("# COMP_OVERRUN blk=%ld pos=%zu blen=%zu e=%zu\n",nblocks,pos,blen,e); ok=0; break; }
            sum_decoded+=ds; pos+=blen; nblocks++;
        } else {
            printf("# BADTAG 0x%02x at %zu\n", tag, pos); ok=0; break;
        }
        if(nblocks>100000){ printf("# TOO_MANY_BLOCKS\n"); ok=0; break; }
    }
    printf("# nblocks=%ld sum_decoded=%llu in_len=%zu match=%d walk_ok=%d\n",
        nblocks, sum_decoded, len, (sum_decoded==len), (ok && sum_decoded==len));
    /* decode round-trip check */
    uint8_t *dec=NULL;
    if(len>0){ dec=malloc(len); if(dec){
        size_t d=compression_decode_buffer(dec,len,enc,e,NULL,COMPRESSION_LZMESH);
        printf("# decode_ret=%zu expect=%zu roundtrip=%d\n", d, len, (d==len && memcmp(dec,in,len)==0));
        free(dec);
    }}
    free(in); free(enc);
    return 0;
}
