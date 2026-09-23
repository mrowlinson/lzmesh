/* matchgain2 — clean match-gain isolation. Own code.
 * Base = incompressible random; plant exact repeat; measure gain vs L and D per level.
 * Build: xcrun clang -O2 -o matchgain2 matchgain2.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t xs_state;
static void xs_seed(uint64_t s){ xs_state=s; for(int i=0;i<10;i++){xs_state^=xs_state>>12;xs_state^=xs_state<<25;xs_state^=xs_state>>27;xs_state*=0x2545F4914F6CDD1DULL;} }
static uint8_t xs_byte(void){ xs_state^=xs_state>>12; xs_state^=xs_state<<25; xs_state^=xs_state>>27; xs_state*=0x2545F4914F6CDD1DULL; return (uint8_t)(xs_state&0xFF); }
/* need multi-byte: call xs_byte 8x per state? simpler: */
static void fill_rand(uint8_t *b, size_t n, uint64_t seed){
    xs_seed(seed);
    for(size_t i=0;i<n;i++){
        /* advance every byte for simplicity (still pseudorandom) */
        xs_state^=xs_state>>12; xs_state^=xs_state<<25; xs_state^=xs_state>>27; xs_state*=0x2545F4914F6CDD1DULL;
        b[i]=(uint8_t)((xs_state>>((i%8)*8))&0xFF);
    }
}
static size_t enc_size(uint8_t *in, size_t n, int sel){
    size_t cap=n+65536+1024; if(cap<131072)cap=131072;
    uint8_t *enc=malloc(cap);
    size_t e=compression_encode_buffer(enc,cap,in,n,NULL,(compression_algorithm)sel);
    free(enc); return e;
}

int main(void){
    int sels[]={0xE00,0xE01,0xE05,0xE09};
    /* baseline: pure random 16k */
    size_t n=16384;
    uint8_t *base=malloc(n);
    fill_rand(base,n,0xA11CE1111ULL);
    printf("===baseline-random-16k===\n");
    printf("e00=%zu e01=%zu e05=%zu e09=%zu (expect in+6=%zu)\n",
        enc_size(base,n,sels[0]),enc_size(base,n,sels[1]),enc_size(base,n,sels[2]),enc_size(base,n,sels[3]), n+6);
    /* length sweep: copy base[0..L) to base[8192..8192+L), D=8192 fixed */
    printf("===length-sweep-D8192-randombase-16k===\n");
    printf("L,e00,e01,e05,e09,gain01,gain05\n");
    int lens[]={1,2,3,4,5,6,7,8,9,10,11,12,16,20,32,64,128,256,512,1024,2048,4096};
    size_t base_e01=enc_size(base,n,sels[1]);
    size_t base_e05=enc_size(base,n,sels[2]);
    for(unsigned li=0;li<sizeof(lens)/sizeof(lens[0]);li++){
        int L=lens[li];
        uint8_t *buf=malloc(n); memcpy(buf,base,n);
        memcpy(buf+8192,buf,L);
        size_t es[4]; for(int si=0;si<4;si++)es[si]=enc_size(buf,n,sels[si]);
        long g01=(long)base_e01-(long)es[1];
        long g05=(long)base_e05-(long)es[3-1]; /* e05 */
        /* note base_e05 computed above */
        printf("%d,%zu,%zu,%zu,%zu,%ld,%ld\n",L,es[0],es[1],es[2],es[3],g01,g05);
        free(buf);
    }
    /* distance sweep: L=512 fixed, D varies */
    printf("===distance-sweep-L512-randombase-16k===\n");
    printf("D,e00,e01,e05,e09\n");
    int dists[]={512,1024,2048,4096,6000,8000,10000,12000,14000};
    for(unsigned di=0;di<sizeof(dists)/sizeof(dists[0]);di++){
        int D=dists[di];
        uint8_t *buf=malloc(n); memcpy(buf,base,n);
        /* copy base[0..512) to base[D..D+512) if fits */
        if(D+512<=(int)n) memcpy(buf+D,buf,512);
        size_t es[4]; for(int si=0;si<4;si++)es[si]=enc_size(buf,n,sels[si]);
        printf("%d,%zu,%zu,%zu,%zu\n",D,es[0],es[1],es[2],es[3]);
        free(buf);
    }
    /* level-0 literals-only test: repeated-block vs random, multiple sizes */
    printf("===level0-repblk-vs-random===\n");
    printf("size,rand_e00,rep1k_e00,rand_e01,rep1k_e01,rand_e05,rep1k_e05\n");
    size_t sizes[]={4096,16384,65536,262144};
    for(unsigned si2=0;si2<sizeof(sizes)/sizeof(sizes[0]);si2++){
        size_t nn=sizes[si2];
        uint8_t *rb=malloc(nn), *rep=malloc(nn);
        fill_rand(rb,nn,0xBEAD1000+si2);
        /* rep: 1k random block repeated */
        uint8_t blk[1024]; fill_rand(blk,1024,0xB10C0000+si2);
        for(size_t o=0;o<nn;o+=1024){ size_t t=nn-o<1024?nn-o:1024; memcpy(rep+o,blk,t); }
        size_t r00=enc_size(rb,nn,sels[0]), rp00=enc_size(rep,nn,sels[0]);
        size_t r01=enc_size(rb,nn,sels[1]), rp01=enc_size(rep,nn,sels[1]);
        size_t r05=enc_size(rb,nn,sels[2]), rp05=enc_size(rep,nn,sels[2]);
        printf("%zu,%zu,%zu,%zu,%zu,%zu,%zu\n",nn,r00,rp00,r01,rp01,r05,rp05);
        free(rb); free(rep);
    }
    /* zeros vs random: entropy coding without matches? */
    printf("===zeros-vs-random-16k===\n");
    {
        uint8_t *zb=malloc(n); memset(zb,0,n);
        printf("rand: e00=%zu e01=%zu e05=%zu e09=%zu\n",enc_size(base,n,sels[0]),enc_size(base,n,sels[1]),enc_size(base,n,sels[2]),enc_size(base,n,sels[3]));
        printf("zeros: e00=%zu e01=%zu e05=%zu e09=%zu\n",enc_size(zb,n,sels[0]),enc_size(zb,n,sels[1]),enc_size(zb,n,sels[2]),enc_size(zb,n,sels[3]));
        free(zb);
    }
    /* low-entropy (2-symbol) vs random: does E00 exploit entropy? */
    printf("===2symbol-vs-random-16k===\n");
    {
        uint8_t *tb=malloc(n);
        /* deterministic 50/50 A/B with PRNG */
        xs_seed(0x2DEC0DEULL);
        for(size_t i=0;i<n;i++){
            xs_state^=xs_state>>12; xs_state^=xs_state<<25; xs_state^=xs_state>>27; xs_state*=0x2545F4914F6CDD1DULL;
            tb[i]=((xs_state&1)?'A':'B');
        }
        printf("2sym: e00=%zu e01=%zu e05=%zu e09=%zu\n",enc_size(tb,n,sels[0]),enc_size(tb,n,sels[1]),enc_size(tb,n,sels[2]),enc_size(tb,n,sels[3]));
        free(tb);
    }
    free(base);
    return 0;
}
