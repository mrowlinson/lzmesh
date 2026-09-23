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

static void test_forge(uint8_t *in,size_t n,uint8_t *enc,size_t e,int new_bo,const char *tag){
    uint8_t *m=malloc(e); memcpy(m,enc,e); wr16le(m+5,(uint16_t)new_bo);
    size_t dcap=n+64; uint8_t *dec=malloc(dcap);
    size_t r=compression_decode_buffer(dec,dcap,m,e,NULL,COMPRESSION_LZMESH);
    uint16_t fo=rd16le(enc+7);
    if(r==0) printf("%s bo->%d (br=%d bit=%d) REJECT\n",tag,new_bo,new_bo-9,(int)fo-new_bo);
    else{
        size_t cmp=r<n?r:n; long f=-1; size_t nd=0;
        for(size_t i=0;i<cmp;i++) if(dec[i]!=in[i]){ if(f<0)f=i; nd++; }
        printf("%s bo->%d (br=%d bit=%d) ret=%zu %s f=%ld nd=%zu\n",tag,new_bo,new_bo-9,(int)fo-new_bo,r,
            (r==n&&nd==0)?"IDENT":(r!=n?"LENDIFF":"CONTENT"),f,nd);
    }
    free(m);free(dec);
}
// insert N gap bytes at offset bo (between bytereg and bitstream), bump bo+fo by N, bitstream preserved
static void test_gap_insert(uint8_t *in,size_t n,uint8_t *enc,size_t e,int gapN,uint8_t fill,const char *tag){
    uint16_t bo=rd16le(enc+5), fo=rd16le(enc+7);
    size_t ne=e+gapN;
    uint8_t *m=malloc(ne);
    // copy 0..bo-1 (header+bytereg)
    memcpy(m,enc,bo);
    // gap
    memset(m+bo,fill,gapN);
    // copy bo..e-1 (bitstream+footer+rest) shifted
    memcpy(m+bo+gapN,enc+bo,e-bo);
    wr16le(m+5,bo+gapN); wr16le(m+7,fo+gapN);
    size_t dcap=n+64; uint8_t *dec=malloc(dcap);
    size_t r=compression_decode_buffer(dec,dcap,m,ne,NULL,COMPRESSION_LZMESH);
    if(r==0) printf("%s gapN=%d fill=0x%02x (bo %u->%u fo %u->%u) REJECT\n",tag,gapN,fill,bo,bo+gapN,fo,fo+gapN);
    else{
        size_t cmp=r<n?r:n; long f=-1; size_t nd=0;
        for(size_t i=0;i<cmp;i++) if(dec[i]!=in[i]){ if(f<0)f=i; nd++; }
        printf("%s gapN=%d fill=0x%02x ret=%zu %s f=%ld nd=%zu\n",tag,gapN,fill,r,
            (r==n&&nd==0)?"IDENT":(r!=n?"LENDIFF":"CONTENT"),f,nd);
    }
    free(m);free(dec);
}
int main(void){
    // REPEAT single-byte block: randA2 n=1000 with seed? use sweep-like but deterministic own
    // Build: binary alphabet, n=1000, seed 555
    {
        size_t n=1000; uint8_t *in=malloc(n); srand(555); for(size_t i=0;i<n;i++) in[i]=rand()%2;
        size_t ec=n+4096; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        uint16_t bo=rd16le(enc+5),fo=rd16le(enc+7);
        uint8_t *ftr=enc+fo; uint16_t fl=rd16le(ftr),tc=rd16le(ftr+2),lc=rd16le(ftr+4),litc=rd16le(ftr+6),dc=rd16le(ftr+8);
        printf("=== rep1k n=%zu e=%zu bo=%u fo=%u br=%d bit=%d fl=0x%04x m=[%d,%d,%d,%d] c t%u l%u lit%u d%u ===\n",
            n,e,bo,fo,bo-9,fo-bo,fl,fl&7,(fl>>3)&7,(fl>>6)&7,(fl>>9)&7,tc,lc,litc,dc);
        // forge smaller by 1 (0 available if br==1)
        test_forge(in,n,enc,e,bo-1,"rep1k-1");
        test_forge(in,n,enc,e,9,"rep1k-empty");
        test_forge(in,n,enc,e,bo,"rep1k-base");
        test_gap_insert(in,n,enc,e,1,0x00,"rep1k");
        test_gap_insert(in,n,enc,e,1,0xFF,"rep1k");
        test_gap_insert(in,n,enc,e,5,0x00,"rep1k");
        free(in);free(enc);
    }
    // RAW-only len block: binary n=10000? too big; use n=2000 seed 556
    {
        size_t n=2000; uint8_t *in=malloc(n); srand(556); for(size_t i=0;i<n;i++) in[i]=rand()%2;
        size_t ec=n+8192; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        // first block
        uint16_t bo=rd16le(enc+5),fo=rd16le(enc+7);
        uint8_t *ftr=enc+fo; uint16_t fl=rd16le(ftr),tc=rd16le(ftr+2),lc=rd16le(ftr+4),litc=rd16le(ftr+6),dc=rd16le(ftr+8);
        printf("=== rawlen2k n=%zu e=%zu bo=%u fo=%u br=%d bit=%d fl=0x%04x m=[%d,%d,%d,%d] c t%u l%u lit%u d%u ===\n",
            n,e,bo,fo,bo-9,fo-bo,fl,fl&7,(fl>>3)&7,(fl>>6)&7,(fl>>9)&7,tc,lc,litc,dc);
        test_forge(in,n,enc,e,bo-1,"rawlen2k-1");
        test_forge(in,n,enc,e,bo,"rawlen2k-base");
        test_gap_insert(in,n,enc,e,1,0x00,"rawlen2k");
        test_gap_insert(in,n,enc,e,8,0x00,"rawlen2k");
        free(in);free(enc);
    }
    // empty-bitstream gap insert: A64, AB64
    {
        size_t n=64; uint8_t *in=malloc(n); memset(in,'A',n);
        size_t ec=n+64; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        printf("=== A64 gap n=%zu e=%zu bo=%u fo=%u ===\n",n,e,rd16le(enc+5),rd16le(enc+7));
        test_gap_insert(in,n,enc,e,1,0x00,"A64");
        test_gap_insert(in,n,enc,e,1,0xFF,"A64");
        test_gap_insert(in,n,enc,e,4,0x00,"A64");
        free(in);free(enc);
    }
    {
        size_t n=64; uint8_t *in=malloc(n); for(size_t i=0;i<n;i++) in[i]=(i&1)?'B':'A';
        size_t ec=n+64; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        printf("=== AB64 gap n=%zu e=%zu bo=%u fo=%u ===\n",n,e,rd16le(enc+5),rd16le(enc+7));
        test_gap_insert(in,n,enc,e,1,0x00,"AB64");
        test_gap_insert(in,n,enc,e,2,0xAA,"AB64");
        free(in);free(enc);
    }
    // sprinkle gap insert (bitstream preserved)
    {
        size_t n=2000; uint8_t *in=malloc(n); memset(in,'X',n);
        for(size_t i=200;i<n;i+=300) for(int k=0;k<20;k++) in[i+k]='a'+k;
        size_t ec=n+4096; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        printf("=== sprinkle gap n=%zu e=%zu bo=%u fo=%u ===\n",n,e,rd16le(enc+5),rd16le(enc+7));
        test_gap_insert(in,n,enc,e,1,0x00,"sprinkle");
        test_gap_insert(in,n,enc,e,3,0x00,"sprinkle");
        free(in);free(enc);
    }
    // randA4 gap insert
    {
        size_t n=100; uint8_t *in=malloc(n); srand(999); for(size_t i=0;i<n;i++) in[i]=rand()%4;
        size_t ec=n+4096; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        printf("=== randA4 gap n=%zu e=%zu bo=%u fo=%u ===\n",n,e,rd16le(enc+5),rd16le(enc+7));
        test_gap_insert(in,n,enc,e,1,0x00,"randA4");
        test_gap_insert(in,n,enc,e,1,0xFF,"randA4");
        free(in);free(enc);
    }
    return 0;
}
