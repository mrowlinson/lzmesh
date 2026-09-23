#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint16_t rd16(const uint8_t *p){ return p[0]|(p[1]<<8); }
static uint32_t rd32(const uint8_t *p){ return p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24); }
int main(int argc, char **argv){
    if(argc<4){ fprintf(stderr,"usage: %s level_hex infile outfile\n",argv[0]); return 2; }
    unsigned lvl=0; sscanf(argv[1],"%x",&lvl);
    FILE *f=fopen(argv[2],"rb"); if(!f){perror("in");return 1;}
    fseek(f,0,SEEK_END); long inlen=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *in=malloc(inlen>0?inlen:1);
    if(inlen>0 && fread(in,1,inlen,f)!=(size_t)inlen){perror("read");return 1;}
    fclose(f);
    size_t cap=(inlen>0?inlen+65536:1024);
    uint8_t *enc=malloc(cap);
    size_t e=compression_encode_buffer(enc,cap,in,inlen,NULL,(compression_algorithm)lvl);
    printf("inlen=%ld enclen=%zu\n",inlen,e);
    if(e==0) return 0;
    FILE *o=fopen(argv[3],"wb"); fwrite(enc,1,e,o); fclose(o);
    // walk + dump token bytes for RAW/REPEAT token modes
    size_t pos=0; int blk=0;
    while(pos<e){
        uint8_t tag=enc[pos];
        if(tag==0xFF){ printf("END at %zu\n",pos); break; }
        if(tag==0x00){ uint32_t ds=rd32(enc+pos+1); printf("blk%d RAW ds=%u\n",blk,ds); pos+=5+ds; blk++; continue; }
        if(tag!=0x01){ printf("BADTAG %02x at %zu\n",tag,pos); break; }
        uint32_t ds=rd32(enc+pos+1); uint16_t bs=rd16(enc+pos+5), fo=rd16(enc+pos+7);
        const uint8_t *fp=enc+pos+fo;
        uint16_t flags=rd16(fp), tc=rd16(fp+2), lc=rd16(fp+4), litc=rd16(fp+6), dc=rd16(fp+8);
        int mL=flags&7, mT=(flags>>3)&7, mN=(flags>>6)&7, mD=(flags>>9)&7;
        printf("blk%d COMP ds=%u bs=%u fo=%u flags=0x%04x L=%d(%u) T=%d(%u) N=%d(%u) D=%d(%u)\n",
            blk,ds,bs,fo,flags,mL,litc,mT,tc,mN,lc,mD,dc);
        // byte region cursor
        size_t cur=pos+9;
        size_t lit_start=0,lit_n=0, tok_start=0,tok_n=0, len_start=0,len_n=0, dist_start=0,dist_n=0;
        // lit
        if(mL==0){ lit_start=cur; lit_n=litc; cur+=litc; }
        else if(mL==1){ lit_start=cur; lit_n=(litc>0?1:0); cur+=(litc>0?1:0); }
        // tok
        if(mT==0){ tok_start=cur; tok_n=tc; cur+=tc; }
        else if(mT==1){ tok_start=cur; tok_n=(tc>0?1:0); cur+=(tc>0?1:0); }
        // len
        if(mN==0){ len_start=cur; len_n=lc; cur+=lc; }
        else if(mN==1){ len_start=cur; len_n=(lc>0?1:0); cur+=(lc>0?1:0); }
        // dist symbols? distances substream: symbol bytes + suffix bits. Byte region holds symbol bytes if RAW/REPEAT?
        // Per S3.1 distances element symbol u8 + suffix. Assume byte region holds dc symbol bytes if RAW, 1 if REPEAT.
        if(mD==0){ dist_start=cur; dist_n=dc; cur+=dc; }
        else if(mD==1){ dist_start=cur; dist_n=(dc>0?1:0); cur+=(dc>0?1:0); }
        printf("  byteregion cur_end=%zu expect_bs=%u %s\n",cur,pos+bs,cur==pos+bs?"OK":"MISMATCH?");
        if(mT==0 || mT==1){
            printf("  tokens mode=%s count=%u bytes at file+%zu:",mT==0?"RAW":"REPEAT",tc,tok_start);
            size_t show = (mT==0? (tc>16?16:tc) : 1);
            // for RAW show first 8 and last 8 if many
            if(mT==0 && tc>16){
                for(size_t i=0;i<8;i++) printf(" %02x",enc[tok_start+i]);
                printf(" ...");
                for(size_t i=tc-8;i<tc;i++) printf(" %02x",enc[tok_start+i]);
            } else {
                for(size_t i=0;i<show;i++) printf(" %02x",enc[tok_start+i]);
            }
            printf("\n");
            if(mT==0 && tc>0){
                uint8_t last=enc[tok_start+tc-1];
                int lit_short=(last>>6)&3, new_dist=(last>>5)&1;
                int rep=(last>>3)&3, len3=last&7, len5=last&31;
                printf("  last_token=0x%02x lit_short=%d new_dist=%d rep=%d len3=%d len5=%d\n",
                    last,lit_short,new_dist,rep,len3,len5);
                // check terminator pattern: new_dist==0, rep==0, len3==0 (len2)?
                // len_short==0 -> match_code 0 -> len2
                if(new_dist==0 && rep==0 && len3==0) printf("  => TERMINATOR-CANDIDATE len2 rep0 lits=%d\n",lit_short);
                else printf("  => NOT terminator-len2-rep0\n");
            }
            if(mT==1 && tc>0){
                uint8_t v=enc[tok_start];
                int lit_short=(v>>6)&3, new_dist=(v>>5)&1;
                int rep=(v>>3)&3, len3=v&7;
                printf("  repeat_token=0x%02x lit=%d new=%d rep=%d len3=%d %s\n",v,lit_short,new_dist,rep,len3,
                    (new_dist==0&&rep==0&&len3==0)?"=> TERMINATOR-CANDIDATE":"=> NOT");
            }
        } else {
            printf("  tokens mode=HUFFMAN count=%u (not readable)\n",tc);
        }
        // also dump length bytes if RAW and small?
        if((mN==0) && lc>0 && lc<=32){
            printf("  len_bytes:");
            for(size_t i=0;i<lc;i++) printf(" %02x",enc[len_start+i]);
            printf("\n");
        }
        pos+=fo+10; blk++;
        if(blk>50){printf("too many\n");break;}
    }
    free(in); free(enc);
    return 0;
}
