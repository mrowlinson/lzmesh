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
static void tdec(uint8_t *in,size_t n,uint8_t *m,size_t e,const char *tag){
    size_t dcap=n+64; uint8_t *d=malloc(dcap);
    size_t r=compression_decode_buffer(d,dcap,m,e,NULL,COMPRESSION_LZMESH);
    if(r==0) printf("%s -> REJECT\n",tag);
    else{ size_t cmp=r<n?r:n; long f=-1; size_t nd=0;
        for(size_t i=0;i<cmp;i++) if(d[i]!=in[i]){ if(f<0)f=i; nd++; }
        printf("%s -> ret=%zu %s f=%ld nd=%zu\n",tag,r,(r==n&&nd==0)?"IDENT":(r!=n?"LENDIFF":"CONTENT"),f,nd); }
    free(d);
}
int main(void){
    // REPEAT count2 with 0 available
    {
        size_t n=1000; uint8_t *in=malloc(n); srand(36); for(size_t i=0;i<n;i++) in[i]=rand()%2;
        size_t ec=n+4096; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        uint16_t bo=rd16le(enc+5),fo=rd16le(enc+7);
        uint8_t *ftr=enc+fo; uint16_t fl=rd16le(ftr),tc=rd16le(ftr+2),lc=rd16le(ftr+4),litc=rd16le(ftr+6),dc=rd16le(ftr+8);
        printf("=== repCnt2 seed36 n=%zu e=%zu bo=%u fo=%u br=%d bit=%d fl=0x%04x m=[%d,%d,%d,%d] c t%u l%u lit%u d%u bytereg=%02x ===\n",
            n,e,bo,fo,bo-9,fo-bo,fl,fl&7,(fl>>3)&7,(fl>>6)&7,(fl>>9)&7,tc,lc,litc,dc,enc[9]);
        uint8_t *m=malloc(e);
        memcpy(m,enc,e); wr16le(m+5,bo-1); tdec(in,n,m,e,"bo-1 (0 avail, need 1 for REPEAT cnt2)");
        memcpy(m,enc,e); tdec(in,n,m,e,"base (1 avail)");
        // mutate the single REPEAT byte
        memcpy(m,enc,e); m[9]^=0xFF; tdec(in,n,m,e,"repeat byte xorFF");
        memcpy(m,enc,e); m[9]+=1; tdec(in,n,m,e,"repeat byte plus1");
        free(in);free(enc);free(m);
    }
    // REPEAT0 with gap: does it need 1?
    {
        size_t n=64; uint8_t *in=malloc(n); memset(in,'A',n);
        size_t ec=n+64; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        uint16_t bo=rd16le(enc+5),fo=rd16le(enc+7);
        printf("=== A64 REPEAT0+gap bo=%u fo=%u e=%zu ===\n",bo,fo,e);
        // forge dist RAW0->REPEAT0 + insert 1 gap byte (br 3->4), bit preserved (empty)
        for(int gap=0;gap<=2;gap++){
            size_t ne=e+gap; uint8_t *m=malloc(ne);
            memcpy(m,enc,bo); memset(m+bo,0xAA,gap); memcpy(m+bo+gap,enc+bo,e-bo);
            uint16_t nbo=bo+gap, nfo=fo+gap;
            wr16le(m+5,nbo); wr16le(m+7,nfo);
            uint16_t fl=rd16le(enc+fo); wr16le(m+nfo,(uint16_t)(fl|(1<<9)));
            char tag[96]; snprintf(tag,sizeof tag,"REPEAT0 gap=%d (bo %u->%u)",gap,bo,nbo);
            // tdec needs orig n
            size_t dcap=n+64; uint8_t *d=malloc(dcap);
            size_t r=compression_decode_buffer(d,dcap,m,ne,NULL,COMPRESSION_LZMESH);
            if(r==0) printf("%s -> REJECT\n",tag);
            else printf("%s -> ret=%zu %s\n",tag,r,(r==n&&!memcmp(d,in,n))?"IDENT":"DIFF");
            free(m);free(d);
        }
        free(in);free(enc);
    }
    // RAW count forge: AB64 lit count 2->3 (need 6>5) vs 2->1 (need 4<5 gap)
    {
        size_t n=64; uint8_t *in=malloc(n); for(size_t i=0;i<n;i++) in[i]=(i&1)?'B':'A';
        size_t ec=n+64; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        uint16_t bo=rd16le(enc+5),fo=rd16le(enc+7);
        printf("=== AB64 count forge bo=%u fo=%u ===\n",bo,fo);
        uint8_t *m=malloc(e);
        // lit count 2->3
        memcpy(m,enc,e); wr16le(m+fo+6,3); tdec(in,n,m,e,"litcnt 2->3 (need 6>5)");
        memcpy(m,enc,e); wr16le(m+fo+6,1); tdec(in,n,m,e,"litcnt 2->1 (need 4<5 gap1)");
        memcpy(m,enc,e); wr16le(m+fo+6,0); tdec(in,n,m,e,"litcnt 2->0 (need 3<5, empty lit?)");
        // tok count 1->2 (REPEAT, still 1 byte? need still 5? or 5? REPEAT count2 still 1 byte, so br still enough)
        memcpy(m,enc,e); wr16le(m+fo+2,2); tdec(in,n,m,e,"tokcnt 1->2 REPEAT (still 1 byte?)");
        // len count 1->2 REPEAT
        memcpy(m,enc,e); wr16le(m+fo+4,2); tdec(in,n,m,e,"lencnt 1->2 REPEAT");
        // dist count 1->2 REPEAT
        memcpy(m,enc,e); wr16le(m+fo+8,2); tdec(in,n,m,e,"distcnt 1->2 REPEAT");
        // dist count 1->0 (need 4<5)
        memcpy(m,enc,e); wr16le(m+fo+8,0); tdec(in,n,m,e,"distcnt 1->0 (need 4<5)");
        free(in);free(enc);free(m);
    }
    // RAW count forge on multi-RAW: sprinkle lit 22->23 (need 39>38) vs 22->21 (need 37<38)
    {
        size_t n=2000; uint8_t *in=malloc(n); memset(in,'X',n);
        for(size_t i=200;i<n;i+=300) for(int k=0;k<20;k++) in[i+k]='a'+k;
        size_t ec=n+4096; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        uint16_t bo=rd16le(enc+5),fo=rd16le(enc+7);
        printf("=== sprinkle count forge bo=%u fo=%u br=38 ===\n",bo,fo);
        uint8_t *m=malloc(e);
        memcpy(m,enc,e); wr16le(m+fo+6,23); tdec(in,n,m,e,"litcnt 22->23 (need 39>38)");
        memcpy(m,enc,e); wr16le(m+fo+6,21); tdec(in,n,m,e,"litcnt 22->21 (need 37<38 gap1)");
        memcpy(m,enc,e); wr16le(m+fo+2,4); tdec(in,n,m,e,"tokcnt 3->4 RAW (need 39>38)");
        memcpy(m,enc,e); wr16le(m+fo+2,2); tdec(in,n,m,e,"tokcnt 3->2 RAW (need 37<38)");
        memcpy(m,enc,e); wr16le(m+fo+4,13); tdec(in,n,m,e,"lencnt 12->13 (need 39>38)");
        memcpy(m,enc,e); wr16le(m+fo+4,11); tdec(in,n,m,e,"lencnt 12->11 (need 37<38)");
        free(in);free(enc);free(m);
    }
    return 0;
}
