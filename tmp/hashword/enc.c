/* hashword probe harness — own code, clean-room black-box only.
 * Encodes input file with 0xE05, walks framing, parses footer + RAW/REPEAT tokens.
 * Build: xcrun clang -g -O0 -o enc enc.c -lcompression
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
    if(argc<3){ fprintf(stderr,"usage: %s <infile> <outfile> [--dump]\n",argv[0]); return 2; }
    const char *inpath=argv[1], *outpath=argv[2];
    int dump = (argc>3);
    FILE *f=fopen(inpath,"rb");
    if(!f){ perror("fopen in"); return 1; }
    fseek(f,0,SEEK_END); long inlen=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *in=malloc(inlen?inlen:1);
    if(inlen && fread(in,1,inlen,f)!=(size_t)inlen){ perror("fread"); return 1; }
    fclose(f);
    size_t enc_cap = (size_t)inlen + 1024 + 16;
    uint8_t *enc=malloc(enc_cap);
    size_t e = compression_encode_buffer(enc, enc_cap, in, inlen, NULL, COMPRESSION_LZMESH);
    if(e==0){ printf("ENCODE_FAIL inlen=%ld\n",inlen); return 0; }
    FILE *g=fopen(outpath,"wb");
    if(g){ fwrite(enc,1,e,g); fclose(g); }
    printf("inlen=%ld enclen=%zu ratio=%.4f\n", inlen, e, inlen?(double)e/inlen:0);
    printf("enc_hex: "); hex(enc, e<128?e:128); if(e>128) printf(" ..."); printf("\n");
    // framing walk (own implementation of S2.8)
    size_t pos=0; int blk=0; size_t sum=0; int ok=1;
    while(1){
        if(pos>=e){ printf("WALK_TRUNC pos=%zu\n",pos); ok=0; break; }
        uint8_t tag=enc[pos];
        if(tag==0xFF){
            printf("blk%d END pos=%zu\n",blk,pos);
            if(pos!=e-1){ printf("WALK_TRAIL pos=%zu enclen=%zu\n",pos,e); ok=0; }
            break;
        } else if(tag==0x00){
            if(pos+5>e){ printf("WALK_TRUNC_RAW_HDR\n"); ok=0; break; }
            uint32_t ds=rd32(enc+pos+1);
            printf("blk%d RAW pos=%zu decoded_size=%u totlen=%u\n",blk,pos,ds,5+ds);
            sum+=ds; pos+=5+(size_t)ds; blk++;
        } else if(tag==0x01){
            if(pos+9>e){ printf("WALK_TRUNC_COMP_HDR\n"); ok=0; break; }
            uint32_t ds=rd32(enc+pos+1);
            uint16_t bito=rd16(enc+pos+5), fo=rd16(enc+pos+7);
            size_t tot=(size_t)fo+10;
            printf("blk%d COMP pos=%zu decoded_size=%u bito=%u fo=%u totlen=%zu\n",blk,pos,ds,bito,fo,tot);
            if(pos+tot>e){ printf("WALK_OVERRUN\n"); ok=0; break; }
            // footer
            const uint8_t *fp=enc+pos+fo;
            uint16_t flags=rd16(fp), tc=rd16(fp+2), lc=rd16(fp+4), litc=rd16(fp+6), dc=rd16(fp+8);
            int m0=flags&7, m1=(flags>>3)&7, m2=(flags>>6)&7, m3=(flags>>9)&7, res=(flags>>12)&0xF;
            const char *mn[8]={"RAW","REPEAT","HUFF","r3","r4","r5","r6","r7"};
            printf("  footer flags=0x%04x modes=%s/%s/%s/%s res=%d tc=%u lc=%u litc=%u dc=%u\n",
                flags,mn[m0],mn[m1],mn[m2],mn[m3],res,tc,lc,litc,dc);
            size_t region = (fo>=bito)?(size_t)(fo-bito):0;
            printf("  byte_region_len=%d bitstream_region=%zu\n",(int)(bito>=9?bito-9:0),region);
            // byte region cursor
            size_t cur = pos+9;
            size_t bend = pos+bito;
            // literals
            printf("  lit: mode=%s count=%u bytes=",mn[m0],litc);
            if(m0==0){ size_t n=litc; if(cur+n>bend) printf("OVERRUN"); else { hex(enc+cur,n<64?n:64); if(n>64)printf("..."); cur+=n; } }
            else if(m0==1){ if(litc==0) printf("(empty)"); else { if(cur+1>bend)printf("OVERRUN"); else { printf("%02x x%u",enc[cur],litc); cur+=1; } } }
            else printf("(huffman)");
            printf("\n");
            // tokens
            printf("  tok: mode=%s count=%u bytes=",mn[m1],tc);
            uint8_t toks[70000]; size_t ntok=0;
            if(m1==0){ size_t n=tc; if(cur+n>bend) printf("OVERRUN"); else { hex(enc+cur,n<64?n:64); if(n>64)printf("..."); for(size_t i=0;i<n&&ntok<sizeof toks;i++) toks[ntok++]=enc[cur+i]; cur+=n; } }
            else if(m1==1){ if(tc==0) printf("(empty)"); else { if(cur+1>bend)printf("OVERRUN"); else { printf("%02x x%u",enc[cur],tc); for(unsigned i=0;i<tc&&ntok<sizeof toks;i++) toks[ntok++]=enc[cur]; cur+=1; } } }
            else printf("(huffman)");
            printf("\n");
            // decode tokens if available
            // need length bytes for escape decode; parse lengths first into buffer
            uint8_t lens[70000]; size_t nlen=0;
            size_t lencur=0; // placeholder, will fill after printing
            // lengths
            printf("  len: mode=%s count=%u bytes=",mn[m2],lc);
            if(m2==0){ size_t n=lc; if(cur+n>bend) printf("OVERRUN"); else { hex(enc+cur,n<64?n:64); if(n>64)printf("..."); for(size_t i=0;i<n&&nlen<sizeof lens;i++) lens[nlen++]=enc[cur+i]; cur+=n; } }
            else if(m2==1){ if(lc==0) printf("(empty)"); else { if(cur+1>bend)printf("OVERRUN"); else { printf("%02x x%u",enc[cur],lc); for(unsigned i=0;i<lc&&nlen<sizeof lens;i++) lens[nlen++]=enc[cur]; cur+=1; } } }
            else printf("(huffman)");
            printf("\n");
            // distances symbols
            printf("  dist: mode=%s count=%u bytes=",mn[m3],dc);
            uint8_t dsyms[70000]; size_t nds=0;
            if(m3==0){ size_t n=dc; if(cur+n>bend) printf("OVERRUN"); else { hex(enc+cur,n<64?n:64); if(n>64)printf("..."); for(size_t i=0;i<n&&nds<sizeof dsyms;i++) dsyms[nds++]=enc[cur+i]; cur+=n; } }
            else if(m3==1){ if(dc==0) printf("(empty)"); else { if(cur+1>bend)printf("OVERRUN"); else { printf("%02x x%u",enc[cur],dc); for(unsigned i=0;i<dc&&nds<sizeof dsyms;i++) dsyms[nds++]=enc[cur]; cur+=1; } } }
            else printf("(huffman)");
            printf("\n");
            if(cur!=bend) printf("  BYTECURSOR_MISMATCH cur_off=%zu bend_off=%zu\n",cur-pos,bend-pos);
            // bitstream index
            if(region>0){
                uint8_t last=enc[pos+fo-1];
                unsigned ib=last>>3;
                size_t isz = (7*(size_t)ib+12)/8; if(isz<4) isz=4;
                long pay = (long)region-(long)isz;
                printf("  bitstream index_bits=%u index_size=%zu payload=%ld\n",ib,isz,pay);
            } else printf("  bitstream EMPTY\n");
            // token decode with length cursor
            if(ntok>0 && (m1==0||m1==1)){
                size_t lpos=0;
                printf("  tokdecode:\n");
                for(size_t i=0;i<ntok;i++){
                    unsigned t=toks[i];
                    unsigned lit_s=(t>>6)&3, nd=(t>>5)&1;
                    unsigned rep=0, ls=0, lim=0;
                    if(!nd){ rep=(t>>3)&3; ls=t&7; lim=7; }
                    else { ls=t&0x1F; lim=31; }
                    // decode lit
                    long lit_run=-1, mc=-1;
                    if(lit_s!=3) lit_run=lit_s;
                    else {
                        if(lpos>=nlen){ printf("    t%zu %02x litSHORT=3 ESCAPE_NEED_LEN OOR\n",i,t); continue; }
                        unsigned ex=lens[lpos++];
                        if(ex==255){
                            if(lpos+4>nlen){ printf("    t%zu %02x len32 OOR\n",i,t); continue; }
                            uint32_t v=lens[lpos]|(lens[lpos+1]<<8)|(lens[lpos+2]<<16)|(lens[lpos+3]<<24); lpos+=4;
                            lit_run=3+(long)v;
                        } else lit_run=3+(long)ex;
                    }
                    if(ls!=lim) mc=ls;
                    else {
                        if(lpos>=nlen){ printf("    t%zu %02x litrun=%ld LEN_ESCAPE_NEED OOR\n",i,t,lit_run); continue; }
                        unsigned ex=lens[lpos++];
                        if(ex==255){
                            if(lpos+4>nlen){ printf("    t%zu %02x len32 OOR\n",i,t); continue; }
                            uint32_t v=lens[lpos]|(lens[lpos+1]<<8)|(lens[lpos+2]<<16)|(lens[lpos+3]<<24); lpos+=4;
                            mc=(long)lim+(long)v;
                        } else mc=(long)lim+(long)ex;
                    }
                    long mlen=mc+2;
                    if(!nd) printf("    t%zu %02x lit=%ld rep%d mlen=%ld\n",i,t,lit_run,rep,mlen);
                    else printf("    t%zu %02x lit=%ld NEW mlen=%ld\n",i,t,lit_run,mlen);
                }
                printf("    length_cursor_used=%zu/%zu\n",lpos,nlen);
                // distance symbols decode (suffix_bits/low3 only, no suffix bits)
                if(nds>0){
                    printf("    distsyms:");
                    for(size_t i=0;i<nds && i<16;i++){ unsigned sb=(dsyms[i]>>3)&0x1F, lo=dsyms[i]&7; printf(" [%02x sb=%u lo=%u]",dsyms[i],sb,lo); }
                    printf("\n");
                }
            }
            sum+=ds; pos+=tot; blk++;
            if(blk>64){ printf("TOO_MANY_BLOCKS\n"); break; }
        } else { printf("BADTAG %02x pos=%zu\n",tag,pos); ok=0; break; }
    }
    printf("WALK sum=%zu inlen=%ld %s\n",sum,inlen,(ok&&sum==(size_t)inlen)?"OK":"MISMATCH");
    // decode check
    uint8_t *dec=malloc(inlen?inlen:1);
    size_t d = compression_decode_buffer(dec, inlen, enc, e, NULL, COMPRESSION_LZMESH);
    int match = (d==(size_t)inlen && (inlen==0||memcmp(in,dec,inlen)==0));
    printf("decode=%zu match=%d\n",d,match);
    if(dump){
        printf("full_hex: "); hex(enc,e); printf("\n");
    }
    free(in); free(enc); free(dec);
    return 0;
}
