#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint32_t rd32le(uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint16_t rd16le(uint8_t *p){ return (uint16_t)p[0]|((uint16_t)p[1]<<8); }
static void wr32le(uint8_t *p, uint32_t v){ p[0]=v&0xff; p[1]=(v>>8)&0xff; p[2]=(v>>16)&0xff; p[3]=(v>>24)&0xff; }
static void wr16le(uint8_t *p, uint16_t v){ p[0]=v&0xff; p[1]=(v>>8)&0xff; }
static size_t encb(uint8_t *d,size_t dc,uint8_t *s,size_t sc,int sel){ return compression_encode_buffer(d,dc,s,sc,NULL,(compression_algorithm)sel); }
static size_t decb(uint8_t *d,size_t dc,uint8_t *s,size_t sc,int sel){ return compression_decode_buffer(d,dc,s,sc,NULL,(compression_algorithm)sel); }

static void hex(uint8_t *b,size_t n){ for(size_t i=0;i<n;i++) printf("%02x%s",b[i],i+1<n?" ":""); printf("\n"); }

// Encode helper: returns malloc'd encoded + len via out param. Caller frees.
static uint8_t *mkenc(uint8_t *in,size_t n,int sel,size_t *out_e){
    size_t cap=n+8192; if(cap<8192) cap=8192;
    uint8_t *enc=malloc(cap);
    size_t e=encb(enc,cap,in,n,sel);
    *out_e=e; return enc;
}
static void dumpf(uint8_t *enc,size_t e){
    if(enc[0]!=0x01){ printf(" not comp\n"); return; }
    uint32_t ds=rd32le(enc+1); uint16_t bso=rd16le(enc+5), fo=rd16le(enc+7);
    uint8_t *f=enc+fo;
    printf(" ds=%u bso=%u fo=%u flags=0x%04x tc=%u lc=%u litc=%u dc=%u\n",
        ds,bso,fo,rd16le(f),rd16le(f+2),rd16le(f+4),rd16le(f+6),rd16le(f+8));
}

// Test decode of (possibly forged) encoding, report return + content check vs original input (if provided)
static void tdec(const char *label, uint8_t *enc, size_t e, uint8_t *orig, size_t n, size_t deccap){
    uint8_t *dec=malloc(deccap?deccap:1);
    memset(dec,0xCC,deccap?deccap:1);
    size_t d=decb(dec,deccap,enc,e,0xE05);
    int match=0;
    if(orig && d==n && n<=deccap) match=(memcmp(dec,orig,n)==0);
    else if(orig && d>0 && d<=n && deccap<n) match=(memcmp(dec,orig,d)==0); // prefix check when truncated
    printf("%s: deccap=%zu -> ret=%zu (expect_n=%zu) %s\n",label,deccap,d,n,
        (d==0?"REJECT(0)":(orig?(match?"ACCEPT+match":"ACCEPT+MISMATCH"):"ACCEPT")));
    free(dec);
}

int main(int argc,char **argv){
    if(argc<2){ printf("usage forge <tid>\n"); return 1; }
    int tid=atoi(argv[1]);

    // tid 10: C18 literals leftover on A100 (REPEAT litc=1)
    if(tid==10){
        size_t n=100; uint8_t *in=malloc(n); memset(in,'A',n);
        size_t e; uint8_t *enc=mkenc(in,n,0xE05,&e);
        printf("BASE A100: e=%zu\n",e); hex(enc,e); dumpf(enc,e);
        tdec("base deccap=100",enc,e,in,n,100);
        tdec("base deccap=1000",enc,e,in,n,1000);
        // forge litc+1
        uint16_t fo=rd16le(enc+7);
        uint8_t *f1=malloc(e); memcpy(f1,enc,e); wr16le(f1+fo+6, rd16le(f1+fo+6)+1);
        printf("FORGE litc 1->2: "); dumpf(f1,e); hex(f1,e);
        tdec("litc+1 deccap=100",f1,e,in,n,100);
        tdec("litc+1 deccap=1000",f1,e,in,n,1000);
        // forge litc-1 (1->0)
        uint8_t *f0=malloc(e); memcpy(f0,enc,e); wr16le(f0+fo+6, 0);
        printf("FORGE litc 1->0: "); dumpf(f0,e);
        tdec("litc-1 deccap=100",f0,e,in,n,100);
        tdec("litc-1 deccap=1000",f0,e,in,n,1000);
        free(in); free(enc); free(f1); free(f0); return 0;
    }
    // tid 11: C20 lengths leftover on A100 (REPEAT lc=1)
    if(tid==11){
        size_t n=100; uint8_t *in=malloc(n); memset(in,'A',n);
        size_t e; uint8_t *enc=mkenc(in,n,0xE05,&e);
        printf("BASE A100: e=%zu\n",e); dumpf(enc,e);
        uint16_t fo=rd16le(enc+7);
        uint8_t *f1=malloc(e); memcpy(f1,enc,e); wr16le(f1+fo+4, rd16le(f1+fo+4)+1);
        printf("FORGE lc 1->2: "); dumpf(f1,e); hex(f1,e);
        tdec("base",enc,e,in,n,1000);
        tdec("lc+1 cap100",f1,e,in,n,100);
        tdec("lc+1 cap1000",f1,e,in,n,1000);
        uint8_t *f0=malloc(e); memcpy(f0,enc,e); wr16le(f0+fo+4, 0);
        printf("FORGE lc 1->0: "); dumpf(f0,e);
        tdec("lc-1 cap1000",f0,e,in,n,1000);
        free(in); free(enc); free(f1); free(f0); return 0;
    }
    // tid 12: C19 distances leftover on AB10k (REPEAT dc=1, dist=2 suffix0)
    if(tid==12){
        size_t n=10000; uint8_t *in=malloc(n); for(size_t i=0;i<n;i++) in[i]="AB"[i%2];
        size_t e; uint8_t *enc=mkenc(in,n,0xE05,&e);
        printf("BASE AB10k: e=%zu\n",e); hex(enc,e); dumpf(enc,e);
        tdec("base cap10000",enc,e,in,n,10000);
        tdec("base cap20000",enc,e,in,n,20000);
        uint16_t fo=rd16le(enc+7);
        uint8_t *f1=malloc(e); memcpy(f1,enc,e); wr16le(f1+fo+8, rd16le(f1+fo+8)+1);
        printf("FORGE dc 1->2: "); dumpf(f1,e); hex(f1,e);
        tdec("dc+1 cap10000",f1,e,in,n,10000);
        tdec("dc+1 cap20000",f1,e,in,n,20000);
        uint8_t *f0=malloc(e); memcpy(f0,enc,e); wr16le(f0+fo+8, 0);
        printf("FORGE dc 1->0: "); dumpf(f0,e);
        tdec("dc-1 cap20000",f0,e,in,n,20000);
        free(in); free(enc); free(f1); free(f0); return 0;
    }
    // tid 13: C21 tokens leftover on A100 (REPEAT tc=1, token 0x07 escape)
    if(tid==13){
        size_t n=100; uint8_t *in=malloc(n); memset(in,'A',n);
        size_t e; uint8_t *enc=mkenc(in,n,0xE05,&e);
        printf("BASE A100: e=%zu\n",e); dumpf(enc,e); hex(enc,e);
        tdec("base cap1000",enc,e,in,n,1000);
        uint16_t fo=rd16le(enc+7);
        uint8_t *f1=malloc(e); memcpy(f1,enc,e); wr16le(f1+fo+2, rd16le(f1+fo+2)+1);
        printf("FORGE tc 1->2 (same token 0x07, len REPEAT lc=1): "); dumpf(f1,e); hex(f1,e);
        tdec("tc+1 cap100",f1,e,in,n,100);
        tdec("tc+1 cap1000",f1,e,in,n,1000);
        // tc+1 AND lc+1 (provide 2nd length byte to avoid C16; still overfills)
        uint8_t *f2=malloc(e); memcpy(f2,enc,e); wr16le(f2+fo+2,2); wr16le(f2+fo+4,2);
        printf("FORGE tc2 lc2: "); dumpf(f2,e);
        tdec("tc2lc2 cap1000",f2,e,in,n,1000);
        tdec("tc2lc2 cap100",f2,e,in,n,100);
        free(in); free(enc); free(f1); free(f2); return 0;
    }
    // tid 14: C17 decoded_size +-1 on A100 and AB10k
    if(tid==14){
        // A100
        { size_t n=100; uint8_t *in=malloc(n); memset(in,'A',n);
          size_t e; uint8_t *enc=mkenc(in,n,0xE05,&e);
          printf("BASE A100 e=%zu ds=%u\n",e,rd32le(enc+1)); dumpf(enc,e);
          tdec("base cap1000",enc,e,in,n,1000);
          uint8_t *fp=malloc(e); memcpy(fp,enc,e); wr32le(fp+1, rd32le(fp+1)+1);
          printf("FORGE ds 100->101: "); dumpf(fp,e);
          tdec("ds+1 cap1000",fp,e,in,n,1000);
          tdec("ds+1 cap101",fp,e,in,n,101);
          uint8_t *fm=malloc(e); memcpy(fm,enc,e); wr32le(fm+1, rd32le(fm+1)-1);
          printf("FORGE ds 100->99: "); dumpf(fm,e);
          tdec("ds-1 cap1000",fm,e,in,n,1000);
          tdec("ds-1 cap99",fm,e,in,n,99);
          free(in); free(enc); free(fp); free(fm);
        }
        // AB10k
        { size_t n=10000; uint8_t *in=malloc(n); for(size_t i=0;i<n;i++) in[i]="AB"[i%2];
          size_t e; uint8_t *enc=mkenc(in,n,0xE05,&e);
          printf("BASE AB10k e=%zu ds=%u\n",e,rd32le(enc+1)); dumpf(enc,e);
          tdec("base cap20000",enc,e,in,n,20000);
          uint8_t *fp=malloc(e); memcpy(fp,enc,e); wr32le(fp+1, rd32le(fp+1)+1);
          tdec("ds+1 cap20000",fp,e,in,n,20000);
          uint8_t *fm=malloc(e); memcpy(fm,enc,e); wr32le(fm+1, rd32le(fm+1)-1);
          tdec("ds-1 cap20000",fm,e,in,n,20000);
          free(in); free(enc); free(fp); free(fm);
        }
        return 0;
    }
    // tid 15: truncation at block end (off-by-one) on A100
    if(tid==15){
        size_t n=100; uint8_t *in=malloc(n); memset(in,'A',n);
        size_t e; uint8_t *enc=mkenc(in,n,0xE05,&e);
        printf("BASE e=%zu: ",e); hex(enc,e);
        tdec("base cap1000",enc,e,in,n,1000);
        // truncations: e-1 (drops END), e-2 (drops last footer byte + END?), block end cases
        // block is fo+10=22 bytes (0..21), END at 22. e=23.
        // cut at 22 (drop END only), 21 (drop last footer byte + END), 12 (drop footer+END), etc.
        size_t cuts[]={22,21,20,12,11,0};
        for(int i=0;cuts[i];i++){
            size_t c=cuts[i];
            char lab[64]; snprintf(lab,sizeof lab,"trunc to %zu (drop %zu)",c,e-c);
            tdec(lab,enc,c,in,n,1000);
            // also with exact cap
            snprintf(lab,sizeof lab,"trunc to %zu cap100",c);
            tdec(lab,enc,c,in,n,100);
        }
        free(in); free(enc); return 0;
    }
    // tid 16: E00 level-0 overfill investigation (A10k-E00)
    if(tid==16){
        size_t n=10000; uint8_t *in=malloc(n); memset(in,'A',n);
        size_t e; uint8_t *enc=mkenc(in,n,0xE00,&e);
        printf("BASE A10k-E00 e=%zu: ",e); hex(enc,e); dumpf(enc,e);
        tdec("E00 base cap10000",enc,e,in,n,10000);
        tdec("E00 base cap20000",enc,e,in,n,20000);
        tdec("E00 base cap10002",enc,e,in,n,10002);
        // decode with E05 selector too (should be same? decode takes no selector? Actually decode takes selector but ignores? Test)
        { uint8_t *dec=malloc(20000); size_t d=decb(dec,20000,enc,e,0xE00); printf("decode sel E00 cap20000 -> %zu\n",d); free(dec); }
        free(in); free(enc); return 0;
    }
    printf("unknown %d\n",tid); return 1;
}
