#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint16_t rd16le(uint8_t *p){ return (uint16_t)(p[0]|(p[1]<<8)); }
static void wr16le(uint8_t *p, uint16_t v){ p[0]=v&0xff; p[1]=(v>>8)&0xff; }
static void test_bo(const char *id, uint8_t *in,size_t n,uint8_t *enc,size_t e, int new_bo){
    uint8_t *m=malloc(e); memcpy(m,enc,e);
    wr16le(m+5,(uint16_t)new_bo);
    size_t dcap=n+64; uint8_t *dec=malloc(dcap); memset(dec,0xCC,dcap);
    size_t r=compression_decode_buffer(dec,dcap,m,e,NULL,COMPRESSION_LZMESH);
    uint16_t fo=rd16le(enc+7);
    if(r==0) printf("%s bo %d->%d (fo=%u br=%d bit=%d) -> REJECT\n", id, rd16le(enc+5), new_bo, fo, new_bo-9, (int)fo-new_bo);
    else {
        size_t cmp=r<n?r:n; long first=-1; size_t nd=0;
        for(size_t i=0;i<cmp;i++) if(dec[i]!=in[i]){ if(first<0) first=i; nd++; }
        printf("%s bo %d->%d (fo=%u) -> ret=%zu %s first=%ld nd=%zu\n", id, rd16le(enc+5), new_bo, fo, r,
            (r==n&&nd==0)?"IDENT":(r!=n?"LENDIFF":"CONTENT"), first, nd);
    }
    free(m); free(dec);
}
static void run_case(const char *id, uint8_t *in, size_t n){
    size_t ec=n+4096; uint8_t *enc=malloc(ec);
    size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
    uint16_t bo=rd16le(enc+5), fo=rd16le(enc+7);
    uint8_t *ftr=enc+fo; uint16_t fl=rd16le(ftr);
    printf("=== %s n=%zu e=%zu bo=%u fo=%u br=%d bit=%d flags=0x%04x ===\n", id,n,e,bo,fo,bo-9,fo-bo,fl);
    // smaller: bo-1 .. bo-br-1 (down to 9 and below)
    for(int nb=bo; nb>=9 && nb>=bo-6; nb--){
        if(nb==bo) continue;
        test_bo(id,in,n,enc,e,nb);
    }
    // exact: bo is baseline (should IDENT) - test it
    test_bo(id,in,n,enc,e,bo);
    // larger: bo+1 .. fo (and fo+1 to violate C5)
    for(int nb=bo+1; nb<=(int)fo+2; nb++){
        test_bo(id,in,n,enc,e,nb);
        if(nb>bo+6 && nb<fo-1) { /* skip middle for large bitstreams */ if(fo-bo>12 && nb==bo+4){ nb=fo-2; } }
    }
    // extreme small: 9 (empty bytereg), 8 (violates C4)
    if(bo-6>9){ test_bo(id,in,n,enc,e,9); }
    test_bo(id,in,n,enc,e,8);
    free(enc);
}
int main(void){
    { size_t n=64; uint8_t *b=malloc(n); memset(b,'A',n); run_case("A64-empty",b,n); free(b); }
    { size_t n=64; uint8_t *b=malloc(n); for(size_t i=0;i<n;i++) b[i]=(i&1)?'B':'A'; run_case("AB64-empty",b,n); free(b); }
    { size_t n=2000; uint8_t *b=malloc(n); memset(b,'X',n);
      for(size_t i=200;i<n;i+=300) for(int k=0;k<20;k++) b[i+k]='a'+k;
      run_case("sprinkle-bit5",b,n); free(b); }
    { size_t n=100; uint8_t *b=malloc(n); srand(999); for(size_t i=0;i<n;i++) b[i]=rand()%4;
      run_case("randA4-bit29",b,n); free(b); }
    { size_t n=100; uint8_t *b=malloc(n); srand(777); for(size_t i=0;i<n;i++) b[i]=rand()%2;
      run_case("randA2-bit21",b,n); free(b); }
    return 0;
}
