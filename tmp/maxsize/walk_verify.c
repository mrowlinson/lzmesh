#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint32_t rd32le(const uint8_t *p) {
    return ((uint32_t)p[0]) | ((uint32_t)p[1] << 8) |
           ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}
static uint16_t rd16le(const uint8_t *p) {
    return (uint16_t)p[0] | ((uint16_t)p[1] << 8);
}

/* Own framing walk per container grammar: tag 0x00 raw (5+u32),
   0x01 compressed (u16 at +7 +10), 0xFF end. Returns 0 ok, nonzero fail. */
static int walk(const uint8_t *src, size_t n, size_t *out_sum, size_t *out_blocks) {
    size_t pos = 0, sum = 0, blocks = 0;
    while (1) {
        if (pos >= n) return 1; /* ran off end, no terminator */
        uint8_t tag = src[pos];
        if (tag == 0xFF) {
            *out_sum = sum; *out_blocks = blocks;
            return (pos == n - 1) ? 0 : 2; /* trailing bytes? */
        } else if (tag == 0x00) {
            if (pos + 5 > n) return 3;
            uint32_t ds = rd32le(src + pos + 1);
            if (ds == 0) return 4;
            if (pos + 5 + (size_t)ds > n) return 5; /* would overrun */
            sum += ds; blocks++; pos += 5 + (size_t)ds;
        } else if (tag == 0x01) {
            if (pos + 9 > n) return 6;
            uint32_t ds = rd32le(src + pos + 1);
            uint16_t bso = rd16le(src + pos + 5);
            uint16_t fo = rd16le(src + pos + 7);
            if (ds == 0) return 7;
            if (bso < 9) return 8;
            if (bso > fo) return 9;
            if (pos + (size_t)fo + 10 > n) return 10;
            sum += ds; blocks++; pos += (size_t)fo + 10;
        } else {
            return 11; /* bad tag */
        }
    }
}

static void fill_pat(uint8_t *p, size_t n, int kind) {
    /* 0=zeros,1=As,2=counter,3=rand(alpha 4) */
    if (kind == 0) memset(p, 0, n);
    else if (kind == 1) memset(p, 'A', n);
    else if (kind == 2) { for (size_t i=0;i<n;i++) p[i]=(uint8_t)(i&0xFF); }
    else { uint32_t s=0x12345; for (size_t i=0;i<n;i++){ s=s*1103515245+12345; p[i]=(uint8_t)((s>>16)&3); } }
}

int main(void) {
    printf("dec_scratch=%zu enc_scratch=%zu\n",
        compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
        compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    struct { size_t n; int kind; const char *nm; } cases[] = {
        {0,1,"empty"}, {1,1,"A1"}, {2,1,"A2"}, {21,1,"A21"}, {22,1,"A22"},
        {64,1,"A64"}, {1000,1,"A1k"}, {10000,1,"A10k"},
        {1000,2,"ctr1k"}, {10000,2,"ctr10k"}, {65536,2,"ctr64k"},
        {1000,3,"r4-1k"}, {100000,2,"ctr100k"}, {1000000,1,"A1M"},
    };
    int fails=0;
    for (size_t ci=0; ci<sizeof(cases)/sizeof(cases[0]); ci++) {
        size_t n=cases[ci].n;
        uint8_t *in=(uint8_t*)malloc(n?n:1);
        size_t enc_cap = n+1024+64;
        if (enc_cap<64) enc_cap=64;
        uint8_t *enc=(uint8_t*)malloc(enc_cap);
        uint8_t *dec=(uint8_t*)malloc(n?n:1);
        if(!in||!enc||!dec){printf("OOM case %s\n",cases[ci].nm);return 9;}
        fill_pat(in,n,cases[ci].kind);
        size_t e=compression_encode_buffer(enc,enc_cap,in,n,NULL,COMPRESSION_LZMESH);
        if(n==0){
            int ok=(e==1&&enc[0]==0xFF);
            printf("case %-8s n=0 enc=%zu expect1+ff %s\n",cases[ci].nm,e,ok?"OK":"FAIL");
            if(!ok)fails++;
            free(in);free(enc);free(dec);continue;
        }
        if(e==0){printf("case %-8s n=%zu ENC=0 FAIL\n",cases[ci].nm,n);fails++;free(in);free(enc);free(dec);continue;}
        size_t sum=0,blocks=0;
        int w=walk(enc,e,&sum,&blocks);
        size_t d=0;
        if(w==0) d=compression_decode_buffer(dec,n,enc,e,NULL,COMPRESSION_LZMESH);
        int match=(d==n&&memcmp(in,dec,n)==0);
        int wok=(w==0&&sum==n);
        printf("case %-8s n=%7zu enc=%7zu tag0=%02x blocks=%zu sum=%zu walk=%d(%s) dec=%zu match=%d %s\n",
            cases[ci].nm,n,e,enc[0],blocks,sum,w,wok?"OK":"FAIL",d,match,
            (wok&&match)?"OK":"FAIL");
        if(!(wok&&match))fails++;
        /* dump first block header fields for small cases */
        if(n<=1000&&e>=9){
            if(enc[0]==0x00) printf("  raw ds=%u tot=%u\n",rd32le(enc+1),5+rd32le(enc+1));
            else if(enc[0]==0x01) printf("  cmp ds=%u bso=%u fo=%u tot=%u\n",
                rd32le(enc+1),rd16le(enc+5),rd16le(enc+7),rd16le(enc+7)+10);
        }
        free(in);free(enc);free(dec);
    }
    printf("walk_verify %s (%d fails)\n",fails?"FAIL":"PASS",fails);
    return fails?1:0;
}
