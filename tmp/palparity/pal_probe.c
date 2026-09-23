/* pal_probe.c — Pal-vs-Msh behavioral delta probe.
 * Built twice: host (macOS 27) and sim (iOS simulator, run via simctl spawn).
 * Drives codec ONLY by raw numeric selector values. Never references
 * COMPRESSION_LZMESH macro. Single source, two builds; PROBE_TAG set via -D.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef PROBE_TAG
#define PROBE_TAG "unknown"
#endif

static uint32_t xs_state = 0x12345678u;
static uint32_t xs_next(void) {
    uint32_t x = xs_state;
    x ^= x << 13; x ^= x >> 17; x ^= x << 5;
    xs_state = x;
    return x;
}

/* corpus generators: fill buf, return length */
static size_t gen_empty(uint8_t *b) { (void)b; return 0; }
static size_t gen_oneA(uint8_t *b) { b[0]='A'; return 1; }
static size_t gen_twoAB(uint8_t *b) { b[0]='A'; b[1]='B'; return 2; }
static size_t gen_run(uint8_t *b, size_t n, uint8_t v) { memset(b,v,n); return n; }
static size_t gen_text_short(uint8_t *b) {
    const char *s="hello world, this is a short english text sample for codec probing. ";
    size_t n=strlen(s); memcpy(b,s,n); return n;
}
static size_t gen_text_64k(uint8_t *b) {
    const char *s="The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs! ";
    size_t sl=strlen(s), n=65536, o=0;
    while(o<n){ size_t c=sl; if(c>n-o)c=n-o; memcpy(b+o,s,c); o+=c; }
    return n;
}
static size_t gen_text_256k(uint8_t *b) {
    const char *s="The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs! ";
    size_t sl=strlen(s), n=262144, o=0;
    while(o<n){ size_t c=sl; if(c>n-o)c=n-o; memcpy(b+o,s,c); o+=c; }
    return n;
}
static size_t gen_rand(uint8_t *b, size_t n, uint32_t seed, int alpha) {
    xs_state=seed;
    for(size_t i=0;i<n;i++) b[i]=(uint8_t)(xs_next()% (uint32_t)alpha);
    return n;
}
static size_t gen_period(uint8_t *b, size_t n, const char *pat) {
    size_t pl=strlen(pat);
    for(size_t i=0;i<n;i++) b[i]=(uint8_t)pat[i%pl];
    return n;
}
static size_t gen_dupdist(uint8_t *b) {
    /* 8KB random then repeat first 4KB at distance 8192 */
    xs_state=0xdeadbeefu;
    for(size_t i=0;i<8192;i++) b[i]=(uint8_t)(xs_next()&0xff);
    memcpy(b+8192,b,4096);
    return 12288;
}

typedef size_t (*genfn)(uint8_t*);
static size_t g_run21(uint8_t*b){return gen_run(b,21,'A');}
static size_t g_run22(uint8_t*b){return gen_run(b,22,'A');}
static size_t g_run1k(uint8_t*b){return gen_run(b,1024,'A');}
static size_t g_run64k(uint8_t*b){return gen_run(b,65536,'A');}
static size_t g_run16M(uint8_t*b){return gen_run(b,16777216,'A');}
static size_t g_rand1k(uint8_t*b){return gen_rand(b,1024,0x1111,256);}
static size_t g_rand64k(uint8_t*b){return gen_rand(b,65536,0x2222,256);}
static size_t g_rand4alpha(uint8_t*b){return gen_rand(b,16384,0x3333,4);}
static size_t g_zeros4k(uint8_t*b){return gen_run(b,4096,0);}
static size_t g_perAB(uint8_t*b){return gen_period(b,1024,"AB");}
static size_t g_per4(uint8_t*b){return gen_period(b,4096,"ABCD");}
static size_t g_per64(uint8_t*b){
    char pat[65]; for(int i=0;i<64;i++) pat[i]=(char)('A'+(i%26)); pat[64]=0;
    return gen_period(b,8192,pat);
}
static size_t g_text_1M(uint8_t *b) {
    const char *s="The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs! ";
    size_t sl=strlen(s), n=1048576, o=0;
    while(o<n){ size_t c=sl; if(c>n-o)c=n-o; memcpy(b+o,s,c); o+=c; }
    return n;
}
static size_t g_rand256k(uint8_t*b){return gen_rand(b,262144,0x4444,256);}
static size_t g_mixed(uint8_t *b) {
    const char *s="Lorem ipsum dolor sit amet, consectetur adipiscing elit. ";
    size_t sl=strlen(s);
    size_t o=0;
    while(o<65536){ size_t c=sl; if(c>65536-o)c=65536-o; memcpy(b+o,s,c); o+=c; }
    xs_state=0x5555;
    for(size_t i=0;i<65536;i++) b[65536+i]=(uint8_t)(xs_next()&0xff);
    o=0;
    while(o<65536){ size_t c=sl; if(c>65536-o)c=65536-o; memcpy(b+131072+o,s,c); o+=c; }
    return 196608;
}
static size_t g_matchfar(uint8_t *b) {
    xs_state=0x6666;
    for(size_t i=0;i<1048576;i++) b[i]=(uint8_t)(xs_next()&0xff);
    memcpy(b+1048576,b+12345,65536);
    return 1114112;
}

struct corpus { const char *name; genfn fn; size_t maxlen; int hexcap; };
static struct corpus CORPORA[]={
    {"c00_empty",gen_empty,1,1},
    {"c01_oneA",gen_oneA,8,1},
    {"c02_twoAB",gen_twoAB,8,1},
    {"c03_run21",g_run21,64,1},
    {"c04_run22",g_run22,64,1},
    {"c05_run1k",g_run1k,2048,1},
    {"c06_run64k",g_run64k,65536+64,1},
    {"c07_text_short",gen_text_short,256,1},
    {"c08_text_64k",gen_text_64k,65536+64,1},
    {"c09_rand1k",g_rand1k,2048,1},
    {"c10_rand64k",g_rand64k,65536+64,1},
    {"c11_perAB_1k",g_perAB,2048,1},
    {"c12_per4_4k",g_per4,8192,1},
    {"c13_zeros4k",g_zeros4k,8192,1},
    {"c14_dupdist",gen_dupdist,12288+64,1},
    {"c15_text_256k",gen_text_256k,262144+64,1},
    {"c16_rand4alpha16k",g_rand4alpha,16384+64,1},
    {"c17_per64_8k",g_per64,8192+64,1},
    {"c18_run16M",g_run16M,16777216+64,1},
    {"c19_text_1M",g_text_1M,1048576+64,1},
    {"c20_rand256k",g_rand256k,262144+64,1},
    {"c21_mixed192k",g_mixed,196608+64,1},
    {"c22_matchfar1M",g_matchfar,1114112+64,1},
    {NULL,NULL,0,0},
};

static void print_hex(const uint8_t *b, size_t n) {
    for(size_t i=0;i<n;i++) printf("%02x",b[i]);
}

/* FNV-1a 64 for quick equality without huge hex */
static uint64_t fnv(const uint8_t *b, size_t n){
    uint64_t h=14695981039346656037ull;
    for(size_t i=0;i<n;i++){h^=b[i];h*=1099511628211ull;}
    return h;
}

int main(int argc, char **argv) {
    /* decode mode: probe decode <selhex> <hexbytes> <expected_len> */
    if(argc==5 && strcmp(argv[1],"decode")==0){
        unsigned sel=0; sscanf(argv[2],"%x",&sel);
        const char *hx=argv[3];
        size_t hlen=strlen(hx);
        if(hlen%2){printf("DEC err=oddhex\n");return 0;}
        size_t slen=hlen/2;
        size_t elen=(size_t)strtoull(argv[4],NULL,10);
        uint8_t *src=(uint8_t*)malloc(slen? slen:1);
        uint8_t *dst=(uint8_t*)malloc(elen? elen:1);
        for(size_t i=0;i<slen;i++){unsigned v=0;sscanf(hx+2*i,"%02x",&v);src[i]=(uint8_t)v;}
        size_t d=compression_decode_buffer(dst,elen,src,slen,NULL,(compression_algorithm)sel);
        printf("DEC probe=%s sel=0x%x src=%zu elen=%zu got=%zu fnv=%016llx\n",
            PROBE_TAG,sel,slen,elen,d,(unsigned long long)fnv(dst,d?d:0));
        if(d>0 && d<=4096){printf("DEC_HEX ");print_hex(dst,d);printf("\n");}
        free(src);free(dst);
        return 0;
    }

    printf("PROBE tag=%s\n", PROBE_TAG);

    /* acceptance sweep 0xE00-0xE0F on 1KB text */
    uint8_t *sweep_in=(uint8_t*)malloc(2048);
    uint8_t *sweep_enc=(uint8_t*)malloc(8192);
    size_t sweep_n=gen_text_64k(sweep_in); /* reuse text gen start; only first 1K used */
    sweep_n=1024;
    for(unsigned sel=0xE00; sel<=0xE0F; sel++){
        size_t es=compression_encode_scratch_buffer_size((compression_algorithm)sel);
        size_t ds=compression_decode_scratch_buffer_size((compression_algorithm)sel);
        size_t e=compression_encode_buffer(sweep_enc,8192,sweep_in,sweep_n,NULL,(compression_algorithm)sel);
        printf("SELECTOR sel=0x%x enc_scratch=%zu dec_scratch=%zu enc1k=%zu\n",sel,es,ds,e);
    }
    /* scratch for well-known algos as positive controls */
    printf("CONTROL algo=0x100(lzfse) enc_scratch=%zu dec_scratch=%zu\n",
        compression_encode_scratch_buffer_size((compression_algorithm)0x100),
        compression_decode_scratch_buffer_size((compression_algorithm)0x100));
    printf("CONTROL algo=0x205(zlib) enc_scratch=%zu dec_scratch=%zu\n",
        compression_encode_scratch_buffer_size((compression_algorithm)0x205),
        compression_decode_scratch_buffer_size((compression_algorithm)0x205));
    free(sweep_in); free(sweep_enc);

    /* corpus encode with raw 0xE05 */
    unsigned SEL=0xE05;
    for(struct corpus *c=CORPORA; c->name; c++){
        uint8_t *in=(uint8_t*)malloc(c->maxlen);
        size_t n=c->fn(in);
        size_t enc_cap = n + 65536 + 1024;
        if(enc_cap < (1<<20)) enc_cap=(1<<20);
        uint8_t *enc=(uint8_t*)malloc(enc_cap);
        uint8_t *dec=(uint8_t*)malloc(n?n:1);
        size_t e=compression_encode_buffer(enc,enc_cap,in,n,NULL,(compression_algorithm)SEL);
        size_t d=0; int ok=0;
        if(e>0 && n>0){
            d=compression_decode_buffer(dec,n,enc,e,NULL,(compression_algorithm)SEL);
            ok=(d==n && memcmp(in,dec,n)==0);
        } else if(e>0 && n==0){
            /* decode empty: expect 0 bytes out? try decode into 1 byte */
            uint8_t one=0;
            d=compression_decode_buffer(&one,1,enc,e,NULL,(compression_algorithm)SEL);
            ok=(d==0);
        }
        printf("CORPUS name=%s in=%zu enc=%zu dec=%zu ok=%d fnv=%016llx\n",
            c->name,n,e,d,ok,(unsigned long long)(e?fnv(enc,e):0));
        if(e>0 && (c->hexcap || e<=4096)){
            printf("HEX name=%s ",c->name); print_hex(enc,e); printf("\n");
        } else if(e>0){
            printf("HEAD name=%s ",c->name); print_hex(enc,64); printf("\n");
            printf("TAIL name=%s ",c->name); print_hex(enc+e-64,64); printf("\n");
        }
        /* framing peek: tag walk of first block */
        if(e>0){
            printf("FRAME name=%s tag0=0x%02x",c->name,enc[0]);
            if(e>=5) printf(" u32_1=%u", (unsigned)(enc[1]|(enc[2]<<8)|(enc[3]<<16)|(enc[4]<<24)));
            if(enc[0]==0x01 && e>=9) printf(" u16_5=%u u16_7=%u",
                (unsigned)(enc[5]|(enc[6]<<8)), (unsigned)(enc[7]|(enc[8]<<8)));
            printf(" last=0x%02x\n",enc[e-1]);
        }
        free(in);free(enc);free(dec);
    }

    /* multi-selector encode comparison on one corpus (levels?) */
    {
        uint8_t *in=(uint8_t*)malloc(65536+64);
        size_t n=gen_text_64k(in);
        uint8_t *enc=(uint8_t*)malloc(n+65536+1024);
        for(unsigned sel=0xE00; sel<=0xE0F; sel++){
            size_t e=compression_encode_buffer(enc,n+65536+1024,in,n,NULL,(compression_algorithm)sel);
            printf("LEVEL name=c08_text_64k sel=0x%x enc=%zu fnv=%016llx\n",
                sel,e,(unsigned long long)(e?fnv(enc,e):0));
        }
        free(in);free(enc);
    }
    printf("DONE tag=%s\n", PROBE_TAG);
    return 0;
}
