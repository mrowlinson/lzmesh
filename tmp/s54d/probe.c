/* probe.c — own framing+footer walk + encode measurement.
 * Source: S2.1-S2.8, S2.5 footer layout (Part A lines 1-1001).
 * Build: xcrun clang -g -O2 -o probe probe.c -lcompression
 * Usage: ./probe <input_file> <selector_hex> [save_enc_path]
 * Prints per-block fields + derived S5.4.d / S4.2.e metrics.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint32_t u32le(const uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint32_t u16le(const uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8); }
static size_t r32(size_t x){ return (x+31)&~(size_t)31; }

int main(int argc, char **argv){
    if(argc<3){ fprintf(stderr,"usage: %s <input> <selector_hex> [save_enc]\n",argv[0]); return 2; }
    const char *inpath=argv[1];
    unsigned sel=0; sscanf(argv[2],"%x",&sel);
    FILE *f=fopen(inpath,"rb");
    if(!f){ perror("fopen in"); return 2; }
    fseek(f,0,SEEK_END); long in_len=ftell(f); fseek(f,0,SEEK_SET);
    if(in_len<0) in_len=0;
    size_t in_n=(size_t)in_len;
    uint8_t *in_buf=(uint8_t*)malloc(in_n?in_n:1);
    if(in_n && fread(in_buf,1,in_n,f)!=(size_t)in_n){ perror("fread"); return 2; }
    fclose(f);
    size_t enc_cap = in_n + 65536 + 16;
    if(enc_cap < 1024) enc_cap=1024;
    uint8_t *enc=(uint8_t*)malloc(enc_cap);
    size_t enc_n = compression_encode_buffer(enc, enc_cap, in_buf, in_n, NULL, (compression_algorithm)sel);
    if(enc_n==0){ printf("ENCODE_FAIL sel=0x%x in=%zu\n", sel, in_n); free(in_buf); free(enc); return 0; }
    if(argc>=4){
        FILE *o=fopen(argv[3],"wb");
        if(o){ fwrite(enc,1,enc_n,o); fclose(o); }
    }
    /* decode check */
    uint8_t *dec=(uint8_t*)malloc(in_n?in_n:1);
    size_t d_n = compression_decode_buffer(dec, in_n?in_n:1, enc, enc_n, NULL, (compression_algorithm)0xE05);
    int match = (d_n==in_n) && (in_n==0 || memcmp(in_buf,dec,in_n)==0);
    printf("STREAM file=%s sel=0x%x in=%zu enc=%zu dec_ret=%zu match=%d\n", inpath, sel, in_n, enc_n, d_n, match);
    /* walk */
    size_t pos=0; size_t total=0; int bi=0; int nraw=0, ncomp=0;
    size_t max_tok=0,max_len=0,max_lit=0,max_dist=0,max_sum=0,max_sum16=0,max_scratch=0;
    while(pos<enc_n){
        uint8_t tag=enc[pos];
        size_t remaining=enc_n-pos;
        if(tag==0xFF){
            if(pos!=enc_n-1) printf("WALK_ERR terminator at %zu but enc_n=%zu (trailing %zu)\n",pos,enc_n,enc_n-1-pos);
            pos++; break;
        } else if(tag==0x00){
            if(remaining<5){ printf("WALK_ERR raw truncated at %zu\n",pos); break; }
            uint32_t ds=u32le(enc+pos+1);
            if(ds==0) printf("WALK_WARN raw ds==0 at %zu\n",pos);
            if(remaining<5+(size_t)ds){ printf("WALK_ERR raw overrun at %zu ds=%u rem=%zu\n",pos,ds,remaining); break; }
            /* payload identity check vs input at total */
            int ident=-1;
            if(total+ds<=in_n) ident=(memcmp(enc+pos+5,in_buf+total,ds)==0);
            printf("BLOCK i=%d RAW pos=%zu ds=%u ident=%d\n",bi,pos,ds,ident);
            total+=ds; pos+=5+(size_t)ds; bi++; nraw++;
        } else if(tag==0x01){
            if(remaining<9){ printf("WALK_ERR comp header truncated at %zu\n",pos); break; }
            uint32_t ds=u32le(enc+pos+1);
            uint32_t bs=u16le(enc+pos+5);
            uint32_t fo=u16le(enc+pos+7);
            size_t blen=(size_t)fo+10;
            int ok_c4=(bs>=9), ok_c5=(bs<=fo), ok_c6=(fo<ds), ok_c7=(fo+10<remaining);
            if(pos+fo+10>enc_n){ printf("WALK_ERR comp footer overrun i=%d pos=%zu fo=%u blen=%zu rem=%zu\n",bi,pos,fo,blen,remaining); break; }
            const uint8_t *fp=enc+pos+fo;
            uint32_t flags=u16le(fp+0), tok=u16le(fp+2), lenc=u16le(fp+4), litc=u16le(fp+6), distc=u16le(fp+8);
            uint32_t ml=flags&7, mt=(flags>>3)&7, mlen=(flags>>6)&7, md=(flags>>9)&7, rsv=(flags>>12)&15;
            size_t sum=(size_t)lenc+(size_t)litc+(size_t)tok+(size_t)5*(size_t)distc;
            size_t sum16=sum/16;
            size_t scratch=r32((size_t)4*distc)+r32(distc)+r32(lenc)+r32(litc)+r32(tok)+2576;
            if(tok>max_tok)max_tok=tok; if(lenc>max_len)max_len=lenc;
            if(litc>max_lit)max_lit=litc; if(distc>max_dist)max_dist=distc;
            if(sum>max_sum)max_sum=sum; if(sum16>max_sum16)max_sum16=sum16;
            if(scratch>max_scratch)max_scratch=scratch;
            printf("BLOCK i=%d COMP pos=%zu ds=%u bs=%u fo=%u blen=%zu flags=0x%04x modes=%u/%u/%u/%u rsv=%u tok=%u len=%u lit=%u dist=%u sum=%zu sum16=%zu thr3904=%d scratch=%zu c4=%d c5=%d c6=%d c7=%d\n",
                bi,pos,ds,bs,fo,blen,flags,ml,mt,mlen,md,rsv,tok,lenc,litc,distc,sum,sum16,(sum16>0xf40),scratch,ok_c4,ok_c5,ok_c6,ok_c7);
            total+=ds; pos+=blen; bi++; ncomp++;
            if(bi>5000){ printf("WALK_STOP too many blocks\n"); break; }
        } else {
            printf("WALK_ERR bad tag 0x%02x at %zu\n",tag,pos); break;
        }
    }
    printf("WALK_END blocks=%d(raw=%d,comp=%d) total_decoded=%zu in=%zu exact=%d term_ok=%d enc_n=%zu\n",
        bi,nraw,ncomp,total,in_n,(total==in_n),(pos==enc_n),enc_n);
    printf("MAXIMA tok=%zu len=%zu lit=%zu dist=%zu sum=%zu sum16=%zu scratch=%zu\n",
        max_tok,max_len,max_lit,max_dist,max_sum,max_sum16,max_scratch);
    free(in_buf); free(enc); free(dec);
    return 0;
}
