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
static void wr16le(uint8_t *p, uint16_t v){ p[0]=v&0xff; p[1]=(v>>8)&0xff; }

static uint8_t *g_in; static size_t g_n; static uint8_t *g_enc; static size_t g_e;

// encode baseline by id, returns 1 ok
static int make_baseline(const char *id){
    free(g_in); free(g_enc); g_in=NULL; g_enc=NULL;
    if(!strcmp(id,"A64")){
        g_n=64; g_in=malloc(g_n); memset(g_in,'A',g_n);
    } else if(!strcmp(id,"AB64")){
        g_n=64; g_in=malloc(g_n); for(size_t i=0;i<g_n;i++) g_in[i]=(i&1)?'B':'A';
    } else if(!strcmp(id,"AB1024")){
        g_n=1024; g_in=malloc(g_n); for(size_t i=0;i<g_n;i++) g_in[i]=(i&1)?'B':'A';
    } else if(!strcmp(id,"A1000")){
        g_n=1000; g_in=malloc(g_n); memset(g_in,'A',g_n);
    } else if(!strcmp(id,"sprinkle2k")){
        g_n=2000; g_in=malloc(g_n); memset(g_in,'X',g_n);
        for(size_t i=200;i<g_n;i+=300){ for(int k=0;k<20;k++) g_in[i+k]='a'+k; }
    } else if(!strcmp(id,"randA4_100")){
        g_n=100; g_in=malloc(g_n); srand(12345);
        // must reproduce sweep sequence? sweep did randA2 100,1000,10000 then randA4 100...
        // To match sweep exactly, replay all prior rands. Simpler: reseed and skip.
        // sweep order: A2:100+1000+10000=11100 rands, then A4 100 is next.
        // Instead: generate with dedicated seed for reproducibility (own baseline).
        srand(999);
        for(size_t i=0;i<g_n;i++) g_in[i]=(uint8_t)(rand()%4);
    } else if(!strcmp(id,"randA2_100")){
        g_n=100; g_in=malloc(g_n); srand(777);
        for(size_t i=0;i<g_n;i++) g_in[i]=(uint8_t)(rand()%2);
    } else return 0;
    size_t ecap=g_n+4096; g_enc=malloc(ecap);
    g_e=compression_encode_buffer(g_enc,ecap,g_in,g_n,NULL,COMPRESSION_LZMESH);
    return g_e!=0;
}

static void dump_baseline(const char *id){
    printf("=== BASE %s n=%zu e=%zu ===\n", id, g_n, g_e);
    printf("enc: ");
    for(size_t i=0;i<g_e && i<80;i++) printf("%02x ", g_enc[i]);
    if(g_e>80) printf("...");
    printf("\n");
    if(g_enc[0]==0x01){
        uint32_t ds=rd32le(g_enc+1); uint16_t bo=rd16le(g_enc+5), fo=rd16le(g_enc+7);
        uint8_t *ftr=g_enc+fo;
        uint16_t fl=rd16le(ftr),tc=rd16le(ftr+2),lc=rd16le(ftr+4),litc=rd16le(ftr+6),dc=rd16le(ftr+8);
        printf("ds=%u bo=%u fo=%u br=%d bit=%d flags=0x%04x m=[%d,%d,%d,%d] c t=%u l=%u lit=%u d=%u\n",
            ds,bo,fo,bo-9,fo-bo,fl,fl&7,(fl>>3)&7,(fl>>6)&7,(fl>>9)&7,tc,lc,litc,dc);
        // expected consumption
        int m0=fl&7,m1=(fl>>3)&7,m2=(fl>>6)&7,m3=(fl>>9)&7;
        int e0=(m0==0)?litc:(m0==1?(litc>0?1:0):0);
        int e1=(m1==0)?tc:(m1==1?(tc>0?1:0):0);
        int e2=(m2==0)?lc:(m2==1?(lc>0?1:0):0);
        int e3=(m3==0)?dc:(m3==1?(dc>0?1:0):0);
        printf("expect RAW/REPEAT bytes: lit=%d tok=%d len=%d dist=%d sum=%d br=%d %s\n",
            e0,e1,e2,e3,e0+e1+e2+e3,bo-9,(e0+e1+e2+e3==bo-9)?"SUM-MATCH":"SUM-DIFF");
        printf("bytereg: ");
        for(int i=0;i<bo-9;i++) printf("%02x ", g_enc[9+i]);
        printf("\n");
    }
}

// decode mutated copy, report ret + first diff
static void test_mut(const char *tag, uint8_t *mut, size_t elen){
    size_t dcap = g_n+64;
    uint8_t *dec=malloc(dcap);
    memset(dec,0xCC,dcap);
    size_t r = compression_decode_buffer(dec,dcap,mut,elen,NULL,COMPRESSION_LZMESH);
    if(r==0){ printf("%s -> ret=0 REJECT\n", tag); }
    else {
        // compare first min(r,g_n)
        size_t cmp = r<g_n?r:g_n;
        long first=-1; size_t ndiff=0;
        for(size_t i=0;i<cmp;i++) if(dec[i]!=g_in[i]){ if(first<0) first=i; ndiff++; }
        printf("%s -> ret=%zu %s firstdiff=%ld ndiff=%zu", tag, r,
            (r==g_n&&ndiff==0)?"IDENTICAL":(r!=g_n?"LEN-DIFF":"CONTENT-DIFF"), first, ndiff);
        if(first>=0 && first<32){
            printf(" orig[%ld..]= ", first);
            for(int k=0;k<8 && first+k<(long)g_n;k++) printf("%02x ", g_in[first+k]);
            printf(" got= ");
            for(int k=0;k<8 && first+k<(long)r;k++) printf("%02x ", dec[first+k]);
        }
        printf("\n");
    }
    free(dec);
}

static void order_scan(const char *id){
    if(!make_baseline(id)){ printf("bad id %s\n", id); return; }
    dump_baseline(id);
    if(g_enc[0]!=0x01){ printf("not COMP, skip\n"); return; }
    uint16_t bo=rd16le(g_enc+5);
    int br=bo-9;
    uint8_t *mut=malloc(g_e);
    for(int i=0;i<br;i++){
        memcpy(mut,g_enc,g_e);
        mut[9+i]^=0xFF;
        char tag[64]; snprintf(tag,sizeof tag,"  pos[%d] 0x%02x->0x%02x xorFF", i, g_enc[9+i], mut[9+i]);
        test_mut(tag,mut,g_e);
    }
    // also +1 mutation
    for(int i=0;i<br;i++){
        memcpy(mut,g_enc,g_e);
        mut[9+i]=(uint8_t)(mut[9+i]+1);
        char tag[64]; snprintf(tag,sizeof tag,"  pos[%d] 0x%02x->0x%02x plus1", i, g_enc[9+i], mut[9+i]);
        test_mut(tag,mut,g_e);
    }
    free(mut);
}

int main(int argc, char **argv){
    if(argc<2){ printf("usage: %s <baseline-id>...\n", argv[0]); return 1; }
    for(int i=1;i<argc;i++) order_scan(argv[i]);
    return 0;
}
