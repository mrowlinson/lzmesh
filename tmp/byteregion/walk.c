#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint16_t rd16le(uint8_t *p){ return (uint16_t)(p[0]|(p[1]<<8)); }
static uint32_t rd32le(uint8_t *p){ return (uint32_t)(p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24)); }

static void hexd(uint8_t *p, size_t n){
    for(size_t i=0;i<n;i++){ printf("%02x%s", p[i], (i+1<n)?" ":""); }
}

static int walk(uint8_t *enc, size_t elen, uint8_t *orig, size_t olen, const char *label){
    printf("=== %s: enc_len=%zu orig_len=%zu ===\n", label, elen, olen);
    size_t pos=0; int blk=0; size_t sum=0;
    while(pos<elen){
        uint8_t tag=enc[pos];
        if(tag==0xFF){
            printf("  [@%zu] END\n", pos);
            if(pos+1!=elen) printf("  !! TRAILING: pos+1=%zu elen=%zu\n", pos+1, elen);
            pos++;
            break;
        } else if(tag==0x00){
            if(pos+5>elen){ printf("  !! trunc raw hdr\n"); return 0; }
            uint32_t ds=rd32le(enc+pos+1);
            printf("  [@%zu] RAW ds=%u blen=%u\n", pos, ds, 5+ds);
            sum+=ds;
            pos+=5+ds;
            blk++;
        } else if(tag==0x01){
            if(pos+9>elen){ printf("  !! trunc comp hdr\n"); return 0; }
            uint32_t ds=rd32le(enc+pos+1);
            uint16_t bo=rd16le(enc+pos+5);
            uint16_t fo=rd16le(enc+pos+7);
            printf("  [@%zu] COMP ds=%u bo=%u fo=%u blen=%u bytereg=%d bitreg=%d\n",
                pos, ds, bo, fo, fo+10, (int)bo-9, (int)fo-(int)bo);
            if(pos+fo+10>elen){ printf("  !! footer past end\n"); return 0; }
            uint8_t *ftr=enc+pos+fo;
            uint16_t flags=rd16le(ftr+0);
            uint16_t tc=rd16le(ftr+2), lc=rd16le(ftr+4), litc=rd16le(ftr+6), dc=rd16le(ftr+8);
            int m0=flags&7, m1=(flags>>3)&7, m2=(flags>>6)&7, m3=(flags>>9)&7;
            printf("      flags=0x%04x modes=[%d,%d,%d,%d] counts t=%u l=%u lit=%u d=%u\n",
                flags, m0,m1,m2,m3, tc,lc,litc,dc);
            // byte region dump (cap 64)
            int brlen=(int)bo-9;
            if(brlen>0){
                printf("      bytereg[%d]: ", brlen);
                hexd(enc+pos+9, brlen>64?64:brlen);
                if(brlen>64) printf(" ...");
                printf("\n");
            } else printf("      bytereg empty\n");
            // bitstream last byte / index_bits if nonempty
            int bitlen=(int)fo-(int)bo;
            if(bitlen>0){
                uint8_t last=enc[pos+fo-1];
                printf("      bitreg[%d] last=0x%02x index_bits=%u\n", bitlen, last, last>>3);
            } else printf("      bitreg empty\n");
            sum+=ds;
            pos+=fo+10;
            blk++;
            if(blk>40){ printf("  ... stop after 40 blks\n"); break; }
        } else {
            printf("  [@%zu] BADTAG 0x%02x\n", pos, tag);
            return 0;
        }
        if(pos>elen){ printf("  !! overrun\n"); return 0; }
    }
    printf("  blocks=%d sum_ds=%zu %s terminator_pos=%zu\n", blk, sum,
        (sum==olen?"SUM-OK":"SUM-MISMATCH"), pos);
    return (sum==olen && pos==elen);
}

static void run_one(uint8_t *in, size_t n, const char *label){
    size_t ecap = n + 1024 + 64;
    if(ecap < 1024) ecap=1024;
    uint8_t *enc=malloc(ecap), *dec=malloc(n?n:1);
    size_t e = compression_encode_buffer(enc, ecap, in, n, NULL, COMPRESSION_LZMESH);
    printf("--- %s n=%zu -> e=%zu\n", label, n, e);
    if(e==0){ printf("  encode returned 0\n"); free(enc); free(dec); return; }
    printf("  enc head: "); hexd(enc, e>32?32:e); printf("\n");
    int ok = walk(enc, e, in, n, label);
    size_t dcap = n?n:1;
    size_t d = compression_decode_buffer(dec, dcap, enc, e, NULL, COMPRESSION_LZMESH);
    int match = (d==n && (n==0 || memcmp(in,dec,n)==0));
    printf("  decode=%zu match=%d walk=%d\n\n", d, match, ok);
    free(enc); free(dec);
}

int main(void){
    printf("dec_scratch=%zu enc_scratch=%zu\n",
        compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
        compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    // degenerate
    { uint8_t b[1]={0}; run_one(b,0,"empty"); }
    { uint8_t b[1]={'A'}; run_one(b,1,"A x1"); }
    { uint8_t b[2]={'A','B'}; run_one(b,2,"AB"); }
    // runs
    for(size_t n=8;n<=64;n*=2){
        uint8_t *b=malloc(n); memset(b,'A',n);
        char lab[64]; snprintf(lab,sizeof lab,"A x%zu",n);
        run_one(b,n,lab); free(b);
    }
    { size_t n=100; uint8_t *b=malloc(n); memset(b,'A',n); run_one(b,n,"A x100"); free(b); }
    { size_t n=1000; uint8_t *b=malloc(n); memset(b,'A',n); run_one(b,n,"A x1000"); free(b); }
    { size_t n=10000; uint8_t *b=malloc(n); memset(b,'A',n); run_one(b,n,"A x10000"); free(b); }
    // AB pattern
    for(size_t n=16;n<=1024;n*=4){
        uint8_t *b=malloc(n); for(size_t i=0;i<n;i++) b[i]=(i&1)?'B':'A';
        char lab[64]; snprintf(lab,sizeof lab,"AB x%zu",n);
        run_one(b,n,lab); free(b);
    }
    // distinct bytes small
    { uint8_t b[4]={'a','b','c','d'}; run_one(b,4,"abcd"); }
    { uint8_t b[16]; for(int i=0;i<16;i++) b[i]='a'+i; run_one(b,16,"a-p"); }
    // period 3,4,8
    { size_t n=300; uint8_t *b=malloc(n); for(size_t i=0;i<n;i++) b[i]='A'+(i%3); run_one(b,n,"period3 x300"); free(b); }
    { size_t n=300; uint8_t *b=malloc(n); for(size_t i=0;i<n;i++) b[i]='A'+(i%4); run_one(b,n,"period4 x300"); free(b); }
    { size_t n=300; uint8_t *b=malloc(n); for(size_t i=0;i<n;i++) b[i]='A'+(i%8); run_one(b,n,"period8 x300"); free(b); }
    return 0;
}
