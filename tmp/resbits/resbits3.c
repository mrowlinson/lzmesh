/* resbits3.c — clean boundary tests: F1==9 block, DEC small sweep, raw DEC0/MAX, F2 shifts.
 * Build: xcrun clang -g -O0 -o resbits3 resbits3.c -lcompression
 * Uses saved encode-*.bin files in cwd (own outputs from resbits/resbits2).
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
static void wr16(uint8_t *p, uint16_t v){ p[0]=v&0xff; p[1]=(v>>8)&0xff; }
static void wr32(uint8_t *p, uint32_t v){ p[0]=v&0xff; p[1]=(v>>8)&0xff; p[2]=(v>>16)&0xff; p[3]=(v>>24)&0xff; }
static uint8_t *g_dec=NULL; static size_t gcap=0;
static size_t trydec(const uint8_t *s,size_t sl,size_t dc,int *m){
    if(dc>gcap){ free(g_dec); g_dec=malloc(dc?dc:1); gcap=dc; }
    size_t r=compression_decode_buffer(g_dec,dc,s,sl,NULL,COMPRESSION_LZMESH);
    *m=0; return r;
}
static uint8_t* load(const char *fn,size_t *outlen){
    FILE *f=fopen(fn,"rb"); if(!f){printf("missing %s\n",fn);return NULL;}
    fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *b=malloc(n); if(fread(b,1,n,f)!=(size_t)n){fclose(f);free(b);return NULL;}
    fclose(f); *outlen=n; return b;
}
/* regenerate orig inputs for comparison (same generators as resbits/resbits2) */
static void gen_xor(uint8_t *b,size_t n,uint32_t s){ uint32_t x=s; for(size_t i=0;i<n;i++){x^=x<<13;x^=x>>17;x^=x<<5;b[i]=x&0xFF;} }
static void gen_alpha(uint8_t *b,size_t n,int a,uint32_t s){ uint32_t x=s; for(size_t i=0;i<n;i++){x^=x<<13;x^=x>>17;x^=x<<5;b[i]='A'+(x%a);} }
static const char *lorem="Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. ";
static void gen_lorem(uint8_t *b,size_t n){ size_t L=strlen(lorem); for(size_t i=0;i<n;i++)b[i]=lorem[i%L]; }

int main(void){
    /* 1. F1 boundary on F-alpha16 (true f1==9, f2==5716) */
    {
        size_t el; uint8_t *enc=load("encode-F-alpha16-20K.bin",&el);
        size_t L=20000; uint8_t *orig=malloc(L); gen_alpha(orig,L,16,456);
        size_t boff=0; uint16_t tf1=rd16(enc+5), tf2=rd16(enc+7);
        printf("\n=== F1-BOUNDARY F-alpha16 true f1=%u f2=%u ===\n",tf1,tf2);
        uint16_t tests[]={9,8,10,0,1,7};
        for(size_t i=0;i<sizeof(tests)/sizeof(tests[0]);i++){
            uint8_t *b=malloc(el);memcpy(b,enc,el); wr16(b+boff+5,tests[i]);
            uint8_t *d=malloc(L); size_t r=compression_decode_buffer(d,L,b,el,NULL,COMPRESSION_LZMESH);
            int ok=(r==L&&memcmp(d,orig,L)==0);
            printf("VERDICT F-alpha16 F1-%u ret=%zu %s%s\n",tests[i],r,r==0?"REJECT":(ok?"ACCEPT-EXACT":"ACCEPT-OTHER"),tests[i]==tf1?" (no-op)":"");
            free(b);free(d);
        }
        /* F2 shifts */
        int16_t deltas[]={-2,-1,1,2};
        for(size_t i=0;i<4;i++){
            uint16_t nf=(uint16_t)(tf2+deltas[i]);
            uint8_t *b=malloc(el);memcpy(b,enc,el); wr16(b+boff+7,nf);
            uint8_t *d=malloc(L); size_t r=compression_decode_buffer(d,L,b,el,NULL,COMPRESSION_LZMESH);
            printf("VERDICT F-alpha16 F2-%+d (%u->%u) ret=%zu %s\n",deltas[i],tf2,nf,r,r==0?"REJECT":"ACCEPT");
            free(b);free(d);
        }
        /* DEC0 on multi-block first block */
        { uint8_t *b=malloc(el);memcpy(b,enc,el); wr32(b+boff+1,0);
          uint8_t *d=malloc(L); size_t r=compression_decode_buffer(d,L,b,el,NULL,COMPRESSION_LZMESH);
          printf("VERDICT F-alpha16 DEC0 ret=%zu %s\n",r,r==0?"REJECT":"ACCEPT"); free(b);free(d); }
        free(enc);free(orig);
    }
    /* 2. F1==F2 boundary on single-token block (I2, true f1==f2==16) */
    {
        size_t el; uint8_t *enc=load("encode-I2-1000A.bin",&el);
        size_t L=1000; uint8_t *orig=malloc(L); memset(orig,'A',L);
        printf("\n=== F1==F2 BOUNDARY I2 true f1=%u f2=%u ===\n",rd16(enc+5),rd16(enc+7));
        uint16_t tf2=rd16(enc+7);
        uint16_t tests[]={16,17,15,9,8};
        for(size_t i=0;i<5;i++){
            uint8_t *b=malloc(el);memcpy(b,enc,el); wr16(b+5,tests[i]);
            uint8_t *d=malloc(L); size_t r=compression_decode_buffer(d,L,b,el,NULL,COMPRESSION_LZMESH);
            int ok=(r==L&&memcmp(d,orig,L)==0);
            printf("VERDICT I2 F1-%u (f2=%u) ret=%zu %s\n",tests[i],tf2,r,r==0?"REJECT":(ok?"ACCEPT-EXACT":"ACCEPT-OTHER"));
            free(b);free(d);
        }
        free(enc);free(orig);
    }
    /* 3. DEC small sweep on single-token block (F-zeros-10K, true=10000) */
    {
        size_t el; uint8_t *enc=load("encode-F-zeros-10K.bin",&el);
        size_t L=10000; uint8_t *orig=malloc(L); memset(orig,0,L);
        printf("\n=== DEC-SMALL-SWEEP F-zeros true=10000 ===\n");
        uint32_t vals[]={0,1,2,3,4,5,6,7,8,9,10,16,100,1000,5000,9999,10000,10001};
        for(size_t i=0;i<sizeof(vals)/sizeof(vals[0]);i++){
            uint8_t *b=malloc(el);memcpy(b,enc,el); wr32(b+1,vals[i]);
            uint8_t *d=malloc(L); size_t r=compression_decode_buffer(d,L,b,el,NULL,COMPRESSION_LZMESH);
            int ok=(vals[i]==L)?(r==L&&memcmp(d,orig,L)==0):0;
            /* check prefix correctness when r>0 */
            long fd=-1; if(r>0&&r<=L){ for(size_t k=0;k<r;k++) if(d[k]!=orig[k]){fd=(long)k;break;} }
            printf("VERDICT F-zeros DEC-%u ret=%zu fd=%ld %s\n",vals[i],r,fd,r==0?"REJECT":(r==L&&fd==-1?"ACCEPT-EXACT":"ACCEPT-TRUNC"));
            free(b);free(d);
        }
        free(enc);free(orig);
    }
    /* 4. Raw DEC0 / DEC-MAX (I5 raw, I0 raw) */
    {
        size_t el; uint8_t *enc=load("encode-I5-512rand.bin",&el);
        size_t L=512; uint8_t *orig=malloc(L); gen_xor(orig,L,1);
        printf("\n=== RAW I5 true raw=512 ===\n");
        uint32_t vals[]={0,1,511,512,513,0x7fffffff,0x80000000,0x80000200};
        for(size_t i=0;i<sizeof(vals)/sizeof(vals[0]);i++){
            uint8_t *b=malloc(el);memcpy(b,enc,el); wr32(b+1,vals[i]);
            uint8_t *d=malloc(4096); size_t r=compression_decode_buffer(d,4096,b,el,NULL,COMPRESSION_LZMESH);
            printf("VERDICT I5 RAW-DEC-0x%x(%u) ret=%zu %s\n",vals[i],vals[i],r,r==0?"REJECT":"ACCEPT");
            free(b);free(d);
        }
        free(enc);free(orig);
    }
    {
        size_t el; uint8_t *enc=load("encode-I0-1A.bin",&el);
        printf("\n=== RAW I0 true raw=1 enc=%zu ===\n",el);
        uint8_t orig[1]={'A'};
        uint32_t vals[]={0,1,2,0x7fffffff,0x80000000,0x80000001};
        for(size_t i=0;i<sizeof(vals)/sizeof(vals[0]);i++){
            uint8_t *b=malloc(el);memcpy(b,enc,el); wr32(b+1,vals[i]);
            uint8_t d[16]; size_t r=compression_decode_buffer(d,sizeof d,b,el,NULL,COMPRESSION_LZMESH);
            printf("VERDICT I0 RAW-DEC-0x%x ret=%zu %s\n",vals[i],r,r==0?"REJECT":"ACCEPT");
            free(b);
        }
        free(enc);
    }
    /* 5. Tag sweep 0x02..0xFE sample */
    {
        size_t el; uint8_t *enc=load("encode-I2-1000A.bin",&el);
        size_t L=1000;
        printf("\n=== TAG-SWEEP I2 ===\n");
        uint8_t tags[]={0x02,0x03,0x7F,0x80,0xFE};
        for(size_t i=0;i<sizeof(tags);i++){
            uint8_t *b=malloc(el);memcpy(b,enc,el); b[0]=tags[i];
            uint8_t *d=malloc(L); size_t r=compression_decode_buffer(d,L,b,el,NULL,COMPRESSION_LZMESH);
            printf("VERDICT TAG-%02X ret=%zu %s\n",tags[i],r,r==0?"REJECT":"ACCEPT");
            free(b);free(d);
        }
        free(enc);
    }
    free(g_dec); return 0;
}
