/* recentx probe harness - cleanroom RE, own code
 * build: clang -g -O0 -o probe probe.c -lcompression
 * usage: ./probe <inputfile>  -> dumps framing walk + footer + RAW/REPEAT substreams
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint16_t rd16(const uint8_t *p){ return (uint16_t)(p[0]|(p[1]<<8)); }
static uint32_t rd32(const uint8_t *p){ return (uint32_t)(p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24)); }

static void hex(const uint8_t *p, size_t n){
    for(size_t i=0;i<n;i++){ printf("%02x",p[i]); if(i+1<n) printf(" "); }
}

int main(int argc, char **argv){
    if(argc<2){ fprintf(stderr,"usage: %s <inputfile> [level]\n",argv[0]); return 2; }
    const char *path=argv[1];
    int level = 0xE05;
    if(argc>=3){ level = (int)strtol(argv[2],NULL,0); }
    FILE *f=fopen(path,"rb");
    if(!f){ perror("fopen in"); return 1; }
    fseek(f,0,SEEK_END); long inlen=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *in=malloc(inlen>0?inlen:1);
    if(inlen>0 && fread(in,1,inlen,f)!=(size_t)inlen){ perror("fread"); return 1; }
    fclose(f);
    size_t enc_cap = (size_t)inlen + 1024*1024 + 64;
    if(enc_cap < 65536) enc_cap=65536;
    uint8_t *enc=malloc(enc_cap);
    size_t e = compression_encode_buffer(enc, enc_cap, in, inlen, NULL, (compression_algorithm)level);
    printf("inlen=%ld enc=%zu level=0x%x\n",inlen,e,level);
    if(e==0){ printf("encode returned 0\n"); free(in); free(enc); return 0; }
    printf("enc hex (%zu bytes): ",e);
    hex(enc, e>128?128:e);
    if(e>128) printf(" ...");
    printf("\n");
    // framing walk S2.8
    size_t pos=0; int bi=0; size_t total_raw=0;
    while(1){
        if(pos>=e){ printf("walk: pos %zu >= e %zu without END -> TRUNC\n",pos,e); break; }
        uint8_t tag=enc[pos];
        if(tag==0xFF){
            printf("walk: block end marker at pos %zu (e=%zu) trailing=%zu\n",pos,e,e-pos-1);
            break;
        } else if(tag==0x00){
            if(pos+5>e){ printf("walk: raw header trunc\n"); break; }
            uint32_t ds=rd32(enc+pos+1);
            printf("block%d: RAW pos=%zu decoded_size=%u total_len=%u\n",bi,pos,ds,5+ds);
            total_raw+=ds;
            pos+=5+(size_t)ds;
            bi++;
        } else if(tag==0x01){
            if(pos+9>e){ printf("walk: comp header trunc\n"); break; }
            uint32_t ds=rd32(enc+pos+1);
            uint16_t bso=rd16(enc+pos+5);
            uint16_t fo=rd16(enc+pos+7);
            size_t blen=(size_t)fo+10;
            printf("block%d: COMP pos=%zu decoded_size=%u bitstream_off=%u footer_off=%u total_len=%zu\n",bi,pos,ds,bso,fo,blen);
            total_raw+=ds;
            // footer
            if(pos+fo+10>e){ printf("  footer out of range\n"); }
            else{
                const uint8_t *fp=enc+pos+fo;
                uint16_t flags=rd16(fp+0);
                uint16_t tc=rd16(fp+2), lc=rd16(fp+4), litc=rd16(fp+6), dc=rd16(fp+8);
                int m0=flags&7, m1=(flags>>3)&7, m2=(flags>>6)&7, m3=(flags>>9)&7, res=(flags>>12)&15;
                const char *mn[8]={"RAW","REPEAT","HUFFMAN","?3","?4","?5","?6","?7"};
                printf("  footer flags=0x%04x lit:%s tok:%s len:%s dist:%s res=%d\n",flags,mn[m0],mn[m1],mn[m2],mn[m3],res);
                printf("  counts tok=%u len=%u lit=%u dist=%u\n",tc,lc,litc,dc);
                size_t region = (fo>=bso)?(size_t)(fo-bso):0;
                printf("  byte_region len=%d bitstream_region len=%zu\n",(int)((bso>=9)?(bso-9):0),region);
                // byte region cursor
                size_t cur=pos+9;
                size_t bend=pos+bso;
                // helper macro inline
                // literals
                printf("  byte_region hex: "); hex(enc+pos+9, (bso>9)?(bso-9):0); printf("\n");
                size_t off_lit=cur, off_tok=0, off_len=0, off_dist=0;
                size_t need=0;
                // compute consumption
                // lit
                if(m0==0) need=litc; else if(m0==1) need=(litc>0?1:0); else need=0;
                printf("  lit substream file_off=%zu need=%zu ",cur,need);
                if(m0==2) printf("(huffman)\n");
                else { printf("bytes: "); hex(enc+cur, need>32?32:need); if(need>32) printf("..."); printf("\n"); }
                cur+=need; off_tok=cur;
                // tok
                if(m1==0) need=tc; else if(m1==1) need=(tc>0?1:0); else need=0;
                printf("  tok substream file_off=%zu need=%zu ",cur,need);
                if(m1==2) printf("(huffman)\n");
                else { printf("bytes: "); hex(enc+cur, need>64?64:need); if(need>64) printf("..."); printf("\n"); }
                // decode tokens if raw/repeat
                if(m1!=2 && tc>0){
                    printf("  token decode:\n");
                    // build token array
                    for(unsigned i=0;i<tc && i<64;i++){
                        uint8_t t;
                        if(m1==0) t=enc[off_tok+i];
                        else t=enc[off_tok];
                        int lit_short=(t>>6)&3;
                        int new_dist=(t>>5)&1;
                        if(new_dist){
                            int ls=t&31;
                            printf("    tok[%u]=0x%02x lit_short=%d new_dist=1 len_short5=%d%s\n",i,t,lit_short,ls,ls==31?" ESC":"");
                        } else {
                            int rep=(t>>3)&3;
                            int ls=t&7;
                            printf("    tok[%u]=0x%02x lit_short=%d new_dist=0 rep=%d len_short3=%d%s\n",i,t,lit_short,rep,ls,ls==7?" ESC":"");
                        }
                    }
                    if(tc>64) printf("    ... (%u total)\n",tc);
                }
                cur+=need; off_len=cur;
                // len
                if(m2==0) need=lc; else if(m2==1) need=(lc>0?1:0); else need=0;
                printf("  len substream file_off=%zu need=%zu ",cur,need);
                if(m2==2) printf("(huffman)\n");
                else { printf("bytes: "); hex(enc+cur, need>64?64:need); if(need>64) printf("..."); printf("\n"); }
                cur+=need; off_dist=cur;
                // dist symbols
                if(m3==0) need=dc; else if(m3==1) need=(dc>0?1:0); else need=0;
                printf("  dist substream file_off=%zu need=%zu ",cur,need);
                if(m3==2) printf("(huffman)\n");
                else {
                    printf("bytes: "); hex(enc+cur, need>64?64:need); if(need>64) printf("..."); printf("\n");
                    if(dc>0 && need>0){
                        printf("  dist symbol decode (symbol->suffix_bits/low3/dist-if-sb0):\n");
                        for(unsigned i=0;i<dc && i<64;i++){
                            uint8_t s = (m3==0)?enc[off_dist+i]:enc[off_dist];
                            int sb=s>>3, lo=s&7;
                            if(sb==0) printf("    dist[%u]=0x%02x sb=0 lo=%d => d=%d\n",i,s,lo,lo+1);
                            else printf("    dist[%u]=0x%02x sb=%d lo=%d => NEEDS SUFFIX BITS (d base=%d)\n",i,s,sb,lo,(8<<sb)+lo-7);
                        }
                        if(dc>64) printf("    ...\n");
                    }
                }
                cur+=need;
                if(cur!=bend) printf("  CURSOR MISMATCH cur=%zu bend=%zu diff=%zd\n",cur,bend,(ssize_t)(cur-(ssize_t)bend));
                else printf("  cursor OK ends at bitstream_off\n");
                // bitstream index tail if nonempty
                if(region>0){
                    uint8_t last=enc[pos+fo-1];
                    int ib=last>>3;
                    printf("  bitstream nonempty region=%zu last=0x%02x index_bits=%d\n",region,last,ib);
                } else {
                    printf("  bitstream EMPTY\n");
                }
                (void)off_lit; (void)off_len; (void)off_dist;
            }
            pos+=blen;
            bi++;
            if(bi>200){ printf("too many blocks, stop\n"); break; }
        } else {
            printf("walk: INVALID tag 0x%02x at pos %zu\n",tag,pos);
            break;
        }
    }
    printf("walk total_raw=%zu inlen=%ld match=%d\n",total_raw,inlen,total_raw==(size_t)inlen);
    free(in); free(enc);
    return 0;
}
