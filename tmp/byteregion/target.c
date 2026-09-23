#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint16_t rd16le(uint8_t *p){ return (uint16_t)(p[0]|(p[1]<<8)); }
static void test_mut(uint8_t *g_in,size_t g_n,uint8_t *mut,size_t elen,const char *tag){
    size_t dcap = g_n+64;
    uint8_t *dec=malloc(dcap); memset(dec,0xCC,dcap);
    size_t r = compression_decode_buffer(dec,dcap,mut,elen,NULL,COMPRESSION_LZMESH);
    if(r==0){ printf("%s -> ret=0 REJECT\n", tag); }
    else {
        size_t cmp = r<g_n?r:g_n;
        long first=-1; size_t ndiff=0;
        for(size_t i=0;i<cmp;i++) if(dec[i]!=g_in[i]){ if(first<0) first=i; ndiff++; }
        printf("%s -> ret=%zu %s first=%ld nd=%zu", tag, r,
            (r==g_n&&ndiff==0)?"IDENT":(r!=g_n?"LENDIFF":"CONTENT"), first, ndiff);
        if(first>=0 && first<16){
            printf(" o="); for(int k=0;k<8 && first+k<(long)g_n;k++) printf("%02x", g_in[first+k]);
            printf(" g="); for(int k=0;k<8 && first+k<(long)r;k++) printf("%02x", dec[first+k]);
        }
        printf("\n");
    }
    free(dec);
}
static void hexrow(uint8_t*p,int n){ for(int i=0;i<n;i++) printf("%02x ",p[i]); }
int main(void){
    // A64 len byte smaller mutations
    {
        size_t n=64; uint8_t *in=malloc(n); memset(in,'A',n);
        size_t ec=n+64; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        printf("A64 e=%zu bytereg: ",e); hexrow(enc+9,3); printf("\n");
        uint8_t *m=malloc(e);
        uint8_t vals[]={0x00,0x01,0x10,0x35,0x36,0x37,0xFF};
        for(int k=0;k<7;k++){ memcpy(m,enc,e); m[9+2]=vals[k];
            char t[64]; snprintf(t,sizeof t," len=0x%02x",vals[k]); test_mut(in,n,m,e,t); }
        // token mutations small
        uint8_t toks[]={0x00,0x01,0x06,0x07,0x08,0x0F,0x27,0xFF};
        for(int k=0;k<8;k++){ memcpy(m,enc,e); m[9+1]=toks[k];
            char t[64]; snprintf(t,sizeof t," tok=0x%02x",toks[k]); test_mut(in,n,m,e,t); }
        // dist: none (count 0). lit already done.
        free(in);free(enc);free(m);
    }
    // AB64 dist + len smaller
    {
        size_t n=64; uint8_t *in=malloc(n); for(size_t i=0;i<n;i++) in[i]=(i&1)?'B':'A';
        size_t ec=n+64; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        printf("AB64 e=%zu bytereg: ",e); hexrow(enc+9,5); printf("\n");
        uint8_t *m=malloc(e);
        uint8_t lens[]={0x00,0x01,0x1C,0x1D,0x1E,0xFF};
        for(int k=0;k<6;k++){ memcpy(m,enc,e); m[9+3]=lens[k];
            char t[64]; snprintf(t,sizeof t," len=0x%02x",lens[k]); test_mut(in,n,m,e,t); }
        uint8_t dists[]={0x00,0x01,0x02,0x08,0x09,0x10,0xFE};
        for(int k=0;k<7;k++){ memcpy(m,enc,e); m[9+4]=dists[k];
            char t[64]; snprintf(t,sizeof t," dist=0x%02x",dists[k]); test_mut(in,n,m,e,t); }
        free(in);free(enc);free(m);
    }
    // AB1024: len RAW 5 bytes
    {
        size_t n=1024; uint8_t *in=malloc(n); for(size_t i=0;i<n;i++) in[i]=(i&1)?'B':'A';
        size_t ec=n+64; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        printf("AB1024 e=%zu bytereg: ",e); hexrow(enc+9,9); printf("\n");
        uint8_t *m=malloc(e);
        // mutate each len byte individually
        for(int i=0;i<5;i++){
            memcpy(m,enc,e); m[9+3+i]^=0x01;
            char t[64]; snprintf(t,sizeof t," lenbyte[%d] xor01",i); test_mut(in,n,m,e,t);
            memcpy(m,enc,e); m[9+3+i]=0x00;
            snprintf(t,sizeof t," lenbyte[%d]=00",i); test_mut(in,n,m,e,t);
        }
        free(in);free(enc);free(m);
    }
    return 0;
}
