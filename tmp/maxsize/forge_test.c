#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint32_t rd32le(const uint8_t *p) {
    return ((uint32_t)p[0])|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);
}
static void wr32le(uint8_t *p, uint32_t v){
    p[0]=(uint8_t)v; p[1]=(uint8_t)(v>>8); p[2]=(uint8_t)(v>>16); p[3]=(uint8_t)(v>>24);
}

/* forge block0 decoded_size to val, decode with cap, report */
static void one(const char *label, const uint8_t *enc, size_t elen,
                uint32_t true_ds, uint32_t forged, size_t dst_cap) {
    uint8_t *f=(uint8_t*)malloc(elen);
    memcpy(f,enc,elen);
    wr32le(f+1,forged);
    uint8_t *dst=(uint8_t*)malloc(dst_cap?dst_cap:1);
    memset(dst,0xCC,dst_cap?dst_cap:1);
    size_t r=compression_decode_buffer(dst,dst_cap,f,elen,NULL,COMPRESSION_LZMESH);
    printf("%-22s true=%10u forged=0x%08X (%10u) cap=%7zu -> dec=%zu%s\n",
        label,true_ds,forged,forged,dst_cap,r,
        (r==0)?" ZERO":(r==dst_cap)?" CAP":"");
    free(f);free(dst);
}

int main(void) {
    /* Build 2 real blocks: raw (1-byte 'A') and compressed (4KB 'A's + pattern) */
    uint8_t in_raw[1]={'A'};
    uint8_t enc_raw[64];
    size_t er=compression_encode_buffer(enc_raw,sizeof enc_raw,in_raw,1,NULL,COMPRESSION_LZMESH);
    printf("raw1 enc=%zu bytes:",er);
    for(size_t i=0;i<er&&i<16;i++) printf(" %02x",enc_raw[i]);
    printf(" tag=%02x ds=%u\n",enc_raw[0],rd32le(enc_raw+1));

    size_t n2=4096;
    uint8_t *in2=malloc(n2); memset(in2,'A',n2);
    /* perturb to avoid degenerate single-token? keep pure run first */
    size_t ec2cap=n2+1024;
    uint8_t *enc2=malloc(ec2cap);
    size_t e2=compression_encode_buffer(enc2,ec2cap,in2,n2,NULL,COMPRESSION_LZMESH);
    printf("cmp4k-A enc=%zu tag=%02x ds=%u\n",e2,enc2[0],rd32le(enc2+1));

    /* second compressed: 8KB counter pattern (less compressible, multi-token) */
    size_t n3=8192;
    uint8_t *in3=malloc(n3);
    for(size_t i=0;i<n3;i++) in3[i]=(uint8_t)((i*31+7)&0xFF);
    uint8_t *enc3=malloc(n3+1024);
    size_t e3=compression_encode_buffer(enc3,n3+1024,in3,n3,NULL,COMPRESSION_LZMESH);
    printf("cmp8k-ctr enc=%zu tag=%02x ds=%u\n",e3,enc3[0],e3>5?rd32le(enc3+1):0);

    /* sanity: unforged decodes */
    {
        uint8_t d[16]; size_t r=compression_decode_buffer(d,sizeof d,enc_raw,er,NULL,COMPRESSION_LZMESH);
        printf("sanity raw unforged cap=16 -> %zu (expect 1)\n",r);
        uint8_t *d2=malloc(n2); size_t r2=compression_decode_buffer(d2,n2,enc2,e2,NULL,COMPRESSION_LZMESH);
        printf("sanity cmp4k unforged cap=%zu -> %zu match=%d\n",n2,r2,r2==n2&&memcmp(d2,in2,n2)==0);
        free(d2);
        uint8_t *d3=malloc(n3); size_t r3=compression_decode_buffer(d3,n3,enc3,e3,NULL,COMPRESSION_LZMESH);
        printf("sanity cmp8k unforged cap=%zu -> %zu match=%d\n",n3,r3,r3==n3&&memcmp(d3,in3,n3)==0);
        free(d3);
    }

    uint32_t lad[]={0x7FFFFFFEUL,0x7FFFFFFFUL,0x80000000UL,0x80000001UL,0xFFFFFFFEUL,0xFFFFFFFFUL};
    uint32_t true_raw=rd32le(enc_raw+1);
    uint32_t true_c2=rd32le(enc2+1);
    uint32_t true_c3=e3>5?rd32le(enc3+1):0;

    printf("\n-- ladder on RAW 1-byte block, cap generous 4096 --\n");
    for(size_t i=0;i<sizeof lad/sizeof lad[0];i++)
        one("raw1",enc_raw,er,true_raw,lad[i],4096);
    /* baseline near-true for raw */
    printf("-- raw1 near-true baseline --\n");
    one("raw1",enc_raw,er,true_raw,0,4096);
    one("raw1",enc_raw,er,true_raw,2,4096);
    one("raw1",enc_raw,er,true_raw,true_raw,4096);
    one("raw1",enc_raw,er,true_raw,true_raw+1,4096);

    printf("\n-- ladder on CMP 4KB-A block, cap generous 16384 --\n");
    for(size_t i=0;i<sizeof lad/sizeof lad[0];i++)
        one("cmp4k-A",enc2,e2,true_c2,lad[i],16384);
    printf("-- cmp4k-A near-true baseline --\n");
    one("cmp4k-A",enc2,e2,true_c2,true_c2-1,16384);
    one("cmp4k-A",enc2,e2,true_c2,true_c2,16384);
    one("cmp4k-A",enc2,e2,true_c2,true_c2+1,16384);
    one("cmp4k-A",enc2,e2,true_c2,true_c2+2,16384);
    one("cmp4k-A",enc2,e2,true_c2,0,16384);

    if(enc3[0]==0x01){
        printf("\n-- ladder on CMP 8KB-ctr block0, cap generous 16384 --\n");
        for(size_t i=0;i<sizeof lad/sizeof lad[0];i++)
            one("cmp8k-ctr",enc3,e3,true_c3,lad[i],16384);
        printf("-- cmp8k-ctr near-true baseline --\n");
        one("cmp8k-ctr",enc3,e3,true_c3,true_c3,16384);
        one("cmp8k-ctr",enc3,e3,true_c3,true_c3+1,16384);
    } else {
        printf("\n(note cmp8k-ctr first block tag=%02x, not 0x01; still forging block0)\n",enc3[0]);
        for(size_t i=0;i<sizeof lad/sizeof lad[0];i++)
            one("blk0-8kctr",enc3,e3,true_c3,lad[i],16384);
    }

    printf("\n-- bit31-health: 0x80000005 on each --\n");
    one("raw1",enc_raw,er,true_raw,0x80000005UL,4096);
    one("cmp4k-A",enc2,e2,true_c2,0x80000005UL,16384);
    if(e3>5) one("cmp8k-ctr",enc3,e3,true_c3,0x80000005UL,16384);
    /* companion: small 5 for comparison */
    one("raw1",enc_raw,er,true_raw,5,4096);
    one("cmp4k-A",enc2,e2,true_c2,5,16384);

    /* raw with exact payload for 5? craft: 'Hello' 5 bytes -> raw? encode it */
    {
        uint8_t in5[5]={'H','e','l','l','o'};
        uint8_t e5[64]; size_t le5=compression_encode_buffer(e5,sizeof e5,in5,5,NULL,COMPRESSION_LZMESH);
        printf("\nraw5 'Hello' enc=%zu tag=%02x ds=%u bytes:",le5,e5[0],le5>5?rd32le(e5+1):0);
        for(size_t i=0;i<le5&&i<16;i++) printf(" %02x",e5[i]); printf("\n");
        if(le5>5){
            uint32_t t5=rd32le(e5+1);
            one("raw5-Hello",e5,le5,t5,t5,4096);
            one("raw5-Hello",e5,le5,t5,0x80000005UL,4096);
            one("raw5-Hello",e5,le5,t5,0x80000000UL,4096);
            one("raw5-Hello",e5,le5,t5,0x7FFFFFFFUL,4096);
        }
    }

    free(in2);free(enc2);free(in3);free(enc3);
    return 0;
}
