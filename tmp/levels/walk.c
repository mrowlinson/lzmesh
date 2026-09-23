/* walk — block framing walk per KICKOFF grammar, per selector output. Own code.
 * Grammar hypothesis under test (from KICKOFF, to be verified):
 *  tag 0x00: stored, u32le raw_size at off1, advance 5+raw_size, payload == input slice
 *  tag 0x01: compressed, u32le dec_size at off1, u16le sA at off5, u16le sB at off7, advance sB+10
 *  tag 0xFF: END, must land on final byte, nothing trailing
 *  tags 0x02-0xFE: invalid
 * Checks: exact consumption, sum(decoded)==input_len, terminator final, stored payload identity.
 * Usage: ./walk <input.bin> <encoded.lzmesh>
 * Build: xcrun clang -O2 -o walk walk.c
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint8_t *read_file(const char *path, size_t *out_n){
    FILE *f=fopen(path,"rb"); if(!f){perror(path);return NULL;}
    fseek(f,0,SEEK_END); long sz=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *b=malloc(sz?sz:1);
    if(sz && fread(b,1,sz,f)!=(size_t)sz){perror("fread");fclose(f);free(b);return NULL;}
    fclose(f); *out_n=sz; return b;
}
static uint32_t u32le(uint8_t *p){return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);}
static uint16_t u16le(uint8_t *p){return (uint16_t)p[0]|((uint16_t)p[1]<<8);}

int main(int argc,char**argv){
    if(argc!=3){fprintf(stderr,"usage: %s <input> <encoded>\n",argv[0]);return 2;}
    size_t in_n=0, enc_n=0;
    uint8_t *in=read_file(argv[1],&in_n); if(!in)return 1;
    uint8_t *enc=read_file(argv[2],&enc_n); if(!enc)return 1;
    size_t pos=0;
    size_t sum_dec=0;
    int nstored=0, ncomp=0, nblocks=0;
    int ok=1;
    size_t out_off=0;
    /* walk */
    while(1){
        if(pos>=enc_n){ printf("WALKFAIL pos>=enc_n pos=%zu enc_n=%zu\n",pos,enc_n); ok=0; break; }
        uint8_t tag=enc[pos];
        if(tag==0xFF){
            if(pos!=enc_n-1){ printf("TERMFAIL terminator at %zu but enc_n=%zu (trailing %zu)\n",pos,enc_n,enc_n-1-pos); ok=0; }
            else printf("TERM ok at %zu enc_n=%zu\n",pos,enc_n);
            pos++; break;
        } else if(tag==0x00){
            if(pos+5>enc_n){printf("STOREFAlL header overrun pos=%zu\n",pos);ok=0;break;}
            uint32_t rs=u32le(enc+pos+1);
            size_t blen=5+(size_t)rs;
            if(pos+blen>enc_n){printf("STOREFAlL block overrun pos=%zu rs=%u enc_n=%zu\n",pos,rs,enc_n);ok=0;break;}
            if(rs==0){printf("STOREWARN rs==0 pos=%zu (empty block?)\n",pos);}
            /* payload identity */
            int match=1;
            if(out_off+rs>in_n) match=-1; /* overrun input */
            else if(rs>0 && memcmp(enc+pos+5,in+out_off,rs)!=0) match=0;
            printf("block#%d STORED pos=%zu rs=%u blen=%zu out_off=%zu payload_match=%d\n",nblocks,pos,rs,blen,out_off,match);
            if(match==0){printf("  PAYLOAD MISMATCH stored block#%d\n",nblocks); ok=0;}
            if(match==-1){printf("  PAYLOAD OVERRUN stored block#%d out_off=%zu rs=%u in_n=%zu\n",nblocks,out_off,rs,in_n); ok=0;}
            sum_dec+=rs; out_off+=rs; nstored++; nblocks++;
            pos+=blen;
        } else if(tag==0x01){
            if(pos+9>enc_n){printf("COMPFAIL header overrun pos=%zu\n",pos);ok=0;break;}
            uint32_t ds=u32le(enc+pos+1);
            uint16_t sA=u16le(enc+pos+5);
            uint16_t sB=u16le(enc+pos+7);
            size_t blen=(size_t)sB+10;
            if(pos+blen>enc_n){printf("COMPFAIL block overrun pos=%zu ds=%u sA=%u sB=%u blen=%zu enc_n=%zu\n",pos,ds,sA,sB,blen,enc_n);ok=0;break;}
            /* constraint checks (hypotheses, report only) */
            int c_sA_ge9=(sA>=9), c_sA_le_sB=(sA<=sB), c_sB_lt_ds=(sB<ds), c_blen_lt_rem=((pos+blen)<enc_n);
            printf("block#%d COMP pos=%zu ds=%u sA=%u sB=%u blen=%zu out_off=%zu cA9=%d cAleB=%d cBltD=%d cStrict=%d\n",
                nblocks,pos,ds,sA,sB,blen,out_off,c_sA_ge9,c_sA_le_sB,c_sB_lt_ds,c_blen_lt_rem);
            /* footer hex: 10 bytes at pos+sB */
            printf("  footer:");
            for(int i=0;i<10;i++) printf(" %02x",enc[pos+sB+i]);
            /* footer as 5x u16le */
            uint16_t f0=u16le(enc+pos+sB),f1=u16le(enc+pos+sB+2),f2=u16le(enc+pos+sB+4),f3=u16le(enc+pos+sB+6),f4=u16le(enc+pos+sB+8);
            printf(" | u16le: %u %u %u %u %u\n",f0,f1,f2,f3,f4);
            /* byte-region / bitstream sizes */
            long bytereg=(long)sA-9, bitreg=(long)sB-(long)sA;
            printf("  bytereg=%ld bitreg=%ld\n",bytereg,bitreg);
            if(ds==0){printf("  WARN ds==0\n");}
            sum_dec+=ds; out_off+=ds; ncomp++; nblocks++;
            pos+=blen;
        } else {
            printf("BADTAG 0x%02x at pos=%zu\n",tag,pos); ok=0; break;
        }
        if(nblocks>10000){printf("TOO MANY BLOCKS, abort\n");ok=0;break;}
    }
    printf("SUMMARY in_n=%zu enc_n=%zu nblocks=%d nstored=%d ncomp=%d sum_dec=%zu sum_ok=%d walk_ok=%d final_pos=%zu\n",
        in_n,enc_n,nblocks,nstored,ncomp,sum_dec,(sum_dec==in_n),ok,pos);
    /* special: empty input */
    if(in_n==0){
        printf("EMPTY-INPUT enc_n=%zu expect 1 byte ff: %s\n",enc_n,(enc_n==1&&enc[0]==0xFF)?"OK":"FAIL");
    }
    free(in); free(enc);
    return ok?0:1;
}
