#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint32_t rd32le(uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint16_t rd16le(uint8_t *p){ return (uint16_t)p[0]|((uint16_t)p[1]<<8); }

int main(int argc, char **argv){
    if(argc<4){ fprintf(stderr,"usage: %s <selector-hex> <infile> <mode> [extra]\n",argv[0]); return 2; }
    unsigned sel = (unsigned)strtoul(argv[1],NULL,0);
    const char *inpath = argv[2];
    FILE *f=fopen(inpath,"rb");
    if(!f){perror("fopen in");return 2;}
    fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *in=NULL;
    if(n>0){ in=malloc(n); if(!in){perror("malloc");return 2;} if(fread(in,1,n,f)!=(size_t)n){perror("fread");return 2;} }
    fclose(f);
    size_t enc_cap = (size_t)(n>0?n:1) + 1048576 + 1024;
    uint8_t *enc=malloc(enc_cap);
    uint8_t *dec=NULL;
    if(n>0){ dec=malloc(n?n:1); }
    if(!enc){perror("malloc enc");return 2;}
    size_t e = compression_encode_buffer(enc, enc_cap, in?in:(uint8_t*)"", n, NULL, (compression_algorithm)sel);
    printf("sel=0x%x in=%ld enc=%zu enc_cap=%zu\n", sel, n, e, enc_cap);
    if(e==0){ printf("ENCODE_RETURNED_0\n"); return 0; }
    // block walk
    size_t pos=0; int bi=0; size_t sum_dec=0; int ok=1;
    // for machine parsing, also emit one line per block to stdout
    while(1){
        if(pos>=e){ printf("WALK_OVERRUN pos=%zu e=%zu\n",pos,e); ok=0; break; }
        uint8_t tag=enc[pos];
        if(tag==0xFF){
            printf("block[%d] END pos=%zu\n", bi, pos);
            if(pos+1!=e){ printf("TRAILING_AFTER_END pos=%zu e=%zu trail=%zu\n",pos,e,e-pos-1); ok=0; }
            break;
        } else if(tag==0x00){
            if(pos+5>e){ printf("RAW_TRUNC pos=%zu\n",pos); ok=0; break; }
            uint32_t ds=rd32le(enc+pos+1);
            size_t blen=5+(size_t)ds;
            printf("block[%d] RAW pos=%zu ds=%u blen=%zu flags=- tok=- lenc=- lit=- dist=- boff=- foff=-\n",bi,pos,ds,blen);
            sum_dec+=ds;
            // verify payload identical to input at sum offset? check
            size_t in_off = sum_dec - ds;
            if(ds>0 && n>0 && in_off+ds<=(size_t)n){
                if(memcmp(enc+pos+5, in+in_off, ds)!=0){ printf("RAW_PAYLOAD_MISMATCH block=%d\n",bi); ok=0; }
            }
            pos+=blen; bi++;
            if(bi>2000){ printf("TOO_MANY_BLOCKS\n"); ok=0; break; }
        } else if(tag==0x01){
            if(pos+9>e){ printf("COMP_TRUNC_HDR pos=%zu\n",pos); ok=0; break; }
            uint32_t ds=rd32le(enc+pos+1);
            uint16_t boff=rd16le(enc+pos+5);
            uint16_t foff=rd16le(enc+pos+7);
            size_t blen=(size_t)foff+10;
            // footer
            uint16_t flags=0,tok=0,lenc=0,lit=0,dist=0;
            int fok=1;
            if(pos+foff+10>e){ printf("COMP_FOOTER_OVERRUN pos=%zu foff=%u\n",pos,foff); ok=0; fok=0; }
            else{
                flags=rd16le(enc+pos+foff+0);
                tok=rd16le(enc+pos+foff+2);
                lenc=rd16le(enc+pos+foff+4);
                lit=rd16le(enc+pos+foff+6);
                dist=rd16le(enc+pos+foff+8);
            }
            printf("block[%d] COMP pos=%zu ds=%u blen=%zu boff=%u foff=%u flags=0x%04x tok=%u lenc=%u lit=%u dist=%u\n",
                bi,pos,ds,blen,boff,foff,flags,tok,lenc,lit,dist);
            // constraint checks C1..C7
            size_t remaining = e - pos;
            if(!(remaining>=9)) {printf("C1_FAIL "); ok=0;}
            if(!(ds!=0)) {printf("C2_FAIL "); ok=0;}
            if(!((int32_t)ds>0)) {printf("C3_FAIL(ds=0x%x) ",ds); }
            if(!(boff>=9)) {printf("C4_FAIL "); ok=0;}
            if(!(boff<=foff)) {printf("C5_FAIL "); ok=0;}
            if(!(foff<ds)) {printf("C6_FAIL(foff=%u ds=%u) ",foff,ds); ok=0;}
            if(!(foff+10<remaining)) {printf("C7_FAIL "); ok=0;}
            sum_dec+=ds;
            pos+=blen; bi++;
            if(bi>20000){ printf("TOO_MANY_BLOCKS\n"); ok=0; break; }
            (void)fok;
        } else {
            printf("BAD_TAG 0x%02x pos=%zu\n",tag,pos); ok=0; break;
        }
    }
    printf("walk_blocks=%d sum_dec=%zu in=%ld match=%d walk_ok=%d\n",bi,sum_dec,n,(sum_dec==(size_t)n),ok);
    // roundtrip decode with same selector
    if(n>0 && e>0){
        size_t d = compression_decode_buffer(dec, n, enc, e, NULL, (compression_algorithm)sel);
        int m = (d==(size_t)n && memcmp(in,dec,n)==0);
        printf("decode_same sel=0x%x d=%zu match=%d\n",sel,d,m);
        // cross decode with 0xE05 if different
        if(sel!=0xE05){
            memset(dec,0,n);
            size_t d2 = compression_decode_buffer(dec, n, enc, e, NULL, (compression_algorithm)0xE05);
            int m2 = (d2==(size_t)n && memcmp(in,dec,n)==0);
            printf("decode_E05 d=%zu match=%d\n",d2,m2);
        }
    } else if(n==0){
        printf("empty_input enc0=%02x\n", e>0?enc[0]:0x100);
    }
    free(in); free(enc); free(dec);
    return 0;
}
