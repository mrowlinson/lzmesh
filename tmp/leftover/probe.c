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

static void hexdump(uint8_t *b, size_t n){
    for(size_t i=0;i<n;i++){ printf("%02x%s", b[i], (i+1<n)?" ":""); if((i+1)%32==0) printf("\n"); }
    if(n%32) printf("\n");
}

// Walk framing per S2.8 (own implementation). Returns 0 on invalid, 1 on valid.
// Prints blocks. Sums decoded_size.
static int walk(uint8_t *src, size_t srclen, size_t *out_sum, int *out_nblocks){
    size_t pos=0; size_t sum=0; int nb=0;
    while(1){
        if(pos>=srclen){ printf("WALK: pos %zu >= srclen %zu without END -> INVALID\n",pos,srclen); return 0; }
        uint8_t tag=src[pos];
        if(tag==0xFF){
            if(pos+1!=srclen){ printf("WALK: END at %zu but srclen %zu trailing=%zu -> INVALID\n",pos,srclen,srclen-pos-1); return 0; }
            printf("WALK: END at %zu srclen=%zu nblocks=%d sum=%zu\n",pos,srclen,nb,sum);
            if(out_sum) *out_sum=sum;
            if(out_nblocks) *out_nblocks=nb;
            return 1;
        } else if(tag==0x00){
            if(pos+5>srclen){ printf("WALK: raw hdr truncated at %zu\n",pos); return 0; }
            uint32_t ds=rd32le(src+pos+1);
            printf("WALK: blk%d raw @%zu ds=%u blen=%u\n",nb,pos,ds,5+ds);
            sum+=ds; nb++;
            pos+=5+(size_t)ds;
        } else if(tag==0x01){
            if(pos+9>srclen){ printf("WALK: comp hdr truncated at %zu\n",pos); return 0; }
            uint32_t ds=rd32le(src+pos+1);
            uint16_t bso=rd16le(src+pos+5);
            uint16_t fo=rd16le(src+pos+7);
            size_t blen=(size_t)fo+10;
            printf("WALK: blk%d comp @%zu ds=%u bso=%u fo=%u blen=%zu\n",nb,pos,ds,bso,fo,blen);
            sum+=ds; nb++;
            pos+=blen;
        } else {
            printf("WALK: bad tag 0x%02x at %zu -> INVALID\n",tag,pos); return 0;
        }
        if(nb>100000){ printf("WALK: too many blocks\n"); return 0; }
    }
}

static void dump_comp_block(uint8_t *blk, size_t blkoff, size_t srclen){
    uint32_t ds=rd32le(blk+1);
    uint16_t bso=rd16le(blk+5);
    uint16_t fo=rd16le(blk+7);
    printf("DUMP @%zu: tag=01 ds=%u bso=%u fo=%u blen=%u\n",blkoff,ds,bso,fo,fo+10);
    if((size_t)fo+10 > srclen-blkoff){ printf("DUMP: footer out of range\n"); return; }
    uint8_t *ftr=blk+fo;
    uint16_t flags=rd16le(ftr+0), tc=rd16le(ftr+2), lc=rd16le(ftr+4), litc=rd16le(ftr+6), dc=rd16le(ftr+8);
    int m0=flags&7, m1=(flags>>3)&7, m2=(flags>>6)&7, m3=(flags>>9)&7, res=(flags>>12)&0xF;
    const char *mn[8]={"RAW","REPEAT","HUFF","r3","r4","r5","r6","r7"};
    printf("  footer @%zu: flags=0x%04x [lit:%s tok:%s len:%s dist:%s res=%d] tc=%u lc=%u litc=%u dc=%u\n",
        blkoff+fo, flags, mn[m0],mn[m1],mn[m2],mn[m3], res, tc,lc,litc,dc);
    printf("  byte_region len=%d bitstream len=%d\n", (int)bso-9, (int)fo-(int)bso);
    // byte region hex (first 64)
    int brlen=(int)bso-9;
    if(brlen>0){
        printf("  byte_region[%d]: ", brlen);
        int lim=brlen>64?64:brlen;
        for(int i=0;i<lim;i++) printf("%02x ", blk[9+i]);
        if(brlen>64) printf("...");
        printf("\n");
    }
    // bitstream last byte / index_bits if nonempty
    int bslen=(int)fo-(int)bso;
    if(bslen>0){
        uint8_t last=blk[fo-1];
        printf("  bitstream[%d] last=0x%02x index_bits=%d\n", bslen, last, last>>3);
    }
}

static size_t do_encode(uint8_t *in, size_t inlen, uint8_t *enc, size_t enccap, int sel){
    return compression_encode_buffer(enc, enccap, in, inlen, NULL, (compression_algorithm)sel);
}
static size_t do_decode(uint8_t *dec, size_t deccap, uint8_t *enc, size_t enclen, int sel){
    return compression_decode_buffer(dec, deccap, enc, enclen, NULL, (compression_algorithm)sel);
}

// Forge helper: copy encoded, modify u16le at block+fo+fieldoff by delta (signed), return new buf (malloc)
static uint8_t *forge_u16(uint8_t *enc, size_t enclen, size_t blkoff, size_t field_abs_off, int delta){
    uint8_t *c=malloc(enclen); memcpy(c,enc,enclen);
    uint16_t v=rd16le(c+field_abs_off);
    int nv=(int)v+delta;
    if(nv<0) nv=0; if(nv>65535) nv=65535;
    wr16le(c+field_abs_off,(uint16_t)nv);
    (void)blkoff;
    return c;
}
static uint8_t *forge_u32(uint8_t *enc, size_t enclen, size_t field_abs_off, int delta){
    uint8_t *c=malloc(enclen); memcpy(c,enc,enclen);
    uint32_t v=rd32le(c+field_abs_off);
    int64_t nv=(int64_t)v+delta;
    if(nv<0) nv=0; if(nv>0xFFFFFFFF) nv=0xFFFFFFFF;
    wr32le(c+field_abs_off,(uint32_t)nv);
    return c;
}

int main(int argc, char **argv){
    printf("dec_scratch=%zu enc_scratch=%zu\n",
        compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
        compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    if(argc<2){ printf("usage: %s <testid>\n",argv[0]); return 1; }
    int tid=atoi(argv[1]);

    // Test 0: framing walk verification across corpora
    if(tid==0){
        struct { const char *name; int gen; size_t len; } cases[]={
            {"empty",0,0},{"A1",1,1},{"A2",1,2},{"A21",1,21},{"A22",1,22},{"A100",1,100},
            {"A1000",1,1000},{"A10000",1,10000},{"A100000",1,100000},
            {"AB1000",2,1000},{"ABC1000",3,1000},{"period16-10k",4,10000},
            {"rand8-10k",5,10000},{"rand256-10k",6,10000},{"zeros10k",7,10000},
            {NULL,0,0}
        };
        for(int ci=0;cases[ci].name;ci++){
            size_t n=cases[ci].len;
            uint8_t *in=malloc(n?n:1);
            if(cases[ci].gen==1) memset(in,'A',n);
            else if(cases[ci].gen==2){ for(size_t i=0;i<n;i++) in[i]="AB"[i%2]; }
            else if(cases[ci].gen==3){ for(size_t i=0;i<n;i++) in[i]="ABC"[i%3]; }
            else if(cases[ci].gen==4){ for(size_t i=0;i<n;i++) in[i]=(uint8_t)(i%16); }
            else if(cases[ci].gen==5){ srand(1234); for(size_t i=0;i<n;i++) in[i]=rand()%8; }
            else if(cases[ci].gen==6){ srand(1234); for(size_t i=0;i<n;i++) in[i]=rand()%256; }
            else if(cases[ci].gen==7) memset(in,0,n);
            size_t ecap=n+8192; if(ecap<8192) ecap=8192;
            uint8_t *enc=malloc(ecap);
            size_t e=do_encode(in,n,enc,ecap,0xE05);
            printf("=== %s n=%zu enc=%zu\n",cases[ci].name,n,e);
            if(e==0){ printf("encode returned 0\n"); free(in); free(enc); continue; }
            size_t sum=0; int nb=0;
            int ok=walk(enc,e,&sum,&nb);
            printf("walk_ok=%d sum=%zu expect=%zu match=%d\n",ok,sum,n,sum==n);
            // decode roundtrip
            uint8_t *dec=malloc(n?n:1);
            size_t d=do_decode(dec,n,enc,e,0xE05);
            printf("dec=%zu expect=%zu roundtrip=%d\n",d,n,(d==n&&memcmp(in,dec,n)==0));
            // dump first block if compressed
            if(e>0 && enc[0]==0x01) dump_comp_block(enc,0,e);
            if(e>64){ printf("enc head: "); for(int i=0;i<32&&i<(int)e;i++) printf("%02x ",enc[i]); printf("\n"); }
            free(in); free(enc); free(dec);
        }
        return 0;
    }

    // Test 1: survey footer modes/counts for REPEAT candidates
    if(tid==1){
        struct { const char *name; int gen; size_t len; int sel; } cases[]={
            {"A100",1,100,0xE05},{"A1000",1,1000,0xE05},{"A10000",1,10000,0xE05},
            {"A1M",1,1000000,0xE05},{"A16M",1,16777216,0xE05},
            {"AB10k",2,10000,0xE05},{"ABC10k",3,10000,0xE05},
            {"period4-50k",8,50000,0xE05},{"period64-50k",9,50000,0xE05},
            {"textlike-50k",10,50000,0xE05},{"rand16-50k",11,50000,0xE05},
            {"A10k-E00",1,10000,0xE00},{"A10k-E01",1,10000,0xE01},{"A10k-E09",1,10000,0xE09},
            {"AB10k-E09",2,10000,0xE09},{"rand16-50k-E09",11,50000,0xE09},
            {NULL,0,0,0}
        };
        for(int ci=0;cases[ci].name;ci++){
            size_t n=cases[ci].len; int sel=cases[ci].sel;
            uint8_t *in=malloc(n);
            if(cases[ci].gen==1) memset(in,'A',n);
            else if(cases[ci].gen==2){ for(size_t i=0;i<n;i++) in[i]="AB"[i%2]; }
            else if(cases[ci].gen==3){ for(size_t i=0;i<n;i++) in[i]="ABC"[i%3]; }
            else if(cases[ci].gen==8){ for(size_t i=0;i<n;i++) in[i]="ABCD"[i%4]; }
            else if(cases[ci].gen==9){ for(size_t i=0;i<n;i++) in[i]=(uint8_t)(i%64); }
            else if(cases[ci].gen==10){ const char *t="the quick brown fox jumps over the lazy dog. "; size_t tl=strlen(t); for(size_t i=0;i<n;i++) in[i]=t[i%tl]; }
            else if(cases[ci].gen==11){ srand(99); for(size_t i=0;i<n;i++) in[i]=rand()%16; }
            size_t ecap=n+8192; uint8_t *enc=malloc(ecap);
            size_t e=do_encode(in,n,enc,ecap,sel);
            printf("=== %s sel=0x%x n=%zu enc=%zu\n",cases[ci].name,sel,n,e);
            if(e==0){ free(in); free(enc); continue; }
            // walk and dump each comp block
            size_t pos=0; int bi=0;
            while(pos<e){
                uint8_t tag=enc[pos];
                if(tag==0xFF) break;
                if(tag==0x00){ uint32_t ds=rd32le(enc+pos+1); printf(" blk%d raw ds=%u\n",bi,ds); pos+=5+ds; }
                else if(tag==0x01){ dump_comp_block(enc+pos,pos,e); uint16_t fo=rd16le(enc+pos+7); pos+=fo+10; }
                else break;
                bi++; if(bi>20){ printf(" ... more blocks\n"); break; }
            }
            free(in); free(enc);
        }
        return 0;
    }
    printf("unknown test %d\n",tid);
    return 1;
}
