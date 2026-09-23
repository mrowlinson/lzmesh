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
    // find REPEAT count>1: try seeds for binary n=1000
    for(int seed=1;seed<200;seed++){
        size_t n=1000; uint8_t *in=malloc(n); srand(seed); for(size_t i=0;i<n;i++) in[i]=rand()%2;
        size_t ec=n+4096; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        if(enc[0]==0x01){
            uint16_t bo=rd16le(enc+5),fo=rd16le(enc+7);
            uint8_t *ftr=enc+fo; uint16_t fl=rd16le(ftr),tc=rd16le(ftr+2),lc=rd16le(ftr+4),litc=rd16le(ftr+6),dc=rd16le(ftr+8);
            int m0=fl&7,m1=(fl>>3)&7,m2=(fl>>6)&7,m3=(fl>>9)&7;
            if((m2==1&&lc>1)||(m1==1&&tc>1)||(m0==1&&litc>1)||(m3==1&&dc>1)){
                printf("seed %d: bo=%u fo=%u br=%d m=[%d,%d,%d,%d] c t%u l%u lit%u d%u\n",
                    seed,bo,fo,bo-9,m0,m1,m2,m3,tc,lc,litc,dc);
                if(seed>10) { free(in);free(enc); break; }
            }
        }
        free(in);free(enc);
    }
    // swap tests on AB64
    {
        size_t n=64; uint8_t *in=malloc(n); for(size_t i=0;i<n;i++) in[i]=(i&1)?'B':'A';
        size_t ec=n+64; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        printf("=== AB64 swap n=%zu e=%zu ===\n",n,e);
        uint8_t *m=malloc(e);
        // swap lit0,lit1 (pos0,pos1)
        memcpy(m,enc,e); uint8_t t=m[9]; m[9]=m[10]; m[10]=t;
        tdec(in,n,m,e,"swap lit0<->lit1 (41 42->42 41)");
        // swap lit0 with tok (pos0,pos2)
        memcpy(m,enc,e); t=m[9]; m[9]=m[11]; m[11]=t;
        tdec(in,n,m,e,"swap lit0<->tok");
        // swap tok with len (pos2,pos3)
        memcpy(m,enc,e); t=m[11]; m[11]=m[12]; m[12]=t;
        tdec(in,n,m,e,"swap tok<->len");
        // swap len with dist (pos3,pos4)
        memcpy(m,enc,e); t=m[12]; m[12]=m[13]; m[13]=t;
        tdec(in,n,m,e,"swap len<->dist");
        free(in);free(enc);free(m);
    }
    // swap on sprinkle: swap two lits, two toks, lit<->tok
    {
        size_t n=2000; uint8_t *in=malloc(n); memset(in,'X',n);
        for(size_t i=200;i<n;i+=300) for(int k=0;k<20;k++) in[i+k]='a'+k;
        size_t ec=n+4096; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        printf("=== sprinkle swap e=%zu ===\n",e);
        uint8_t *m=malloc(e);
        memcpy(m,enc,e); uint8_t t=m[9+1]; m[9+1]=m[9+2]; m[9+2]=t;
        tdec(in,n,m,e,"swap lit1<->lit2 (61 62->62 61)");
        memcpy(m,enc,e); t=m[9+22]; m[9+22]=m[9+23]; m[9+23]=t;
        tdec(in,n,m,e,"swap tok0<->tok1");
        memcpy(m,enc,e); t=m[9+0]; m[9+0]=m[9+22]; m[9+22]=t;
        tdec(in,n,m,e,"swap lit0<->tok0");
        memcpy(m,enc,e); t=m[9+25]; m[9+25]=m[9+37]; m[9+37]=t;
        tdec(in,n,m,e,"swap len0<->dist0");
        free(in);free(enc);free(m);
    }
    // footer mode forge: empty dist RAW->REPEAT (should still need 0? or 1?)
    {
        size_t n=64; uint8_t *in=malloc(n); memset(in,'A',n);
        size_t ec=n+64; uint8_t *enc=malloc(ec);
        size_t e=compression_encode_buffer(enc,ec,in,n,NULL,COMPRESSION_LZMESH);
        uint16_t bo=rd16le(enc+5),fo=rd16le(enc+7);
        printf("=== A64 footer forge bo=%u fo=%u ===\n",bo,fo);
        uint8_t *m=malloc(e);
        // orig flags 0x0049 m=[1,1,1,0] d=0. Change dist mode 0->1: flags 0x0249? bits11:9 =001
        memcpy(m,enc,e); uint16_t fl=rd16le(m+fo); printf("orig flags 0x%04x\n",fl);
        wr16le(m+fo, (uint16_t)(fl | (1<<9))); // dist mode 0->1
        tdec(in,n,m,e,"dist RAW0->REPEAT0 (count0)");
        // change dist mode 0->2 (HUFFMAN) with count 0, empty bitstream: S3.2.c says HUFFMAN+empty must reject?
        memcpy(m,enc,e); wr16le(m+fo,(uint16_t)((fl&~(7<<9))|(2<<9)));
        tdec(in,n,m,e,"dist RAW0->HUFF0 empty bitstream");
        // change lit REPEAT->RAW with count1: should still need 1 byte (count=1), same payload? 41 as RAW1 vs REPEAT1 both 1 byte -> IDENT?
        memcpy(m,enc,e); wr16le(m+fo,(uint16_t)((fl&~7)|0));
        tdec(in,n,m,e,"lit REPEAT1->RAW1 (count1, same 1 byte)");
        // lit REPEAT->HUFFMAN with count1, empty bitstream -> must reject per S3.2.c?
        memcpy(m,enc,e); wr16le(m+fo,(uint16_t)((fl&~7)|2));
        tdec(in,n,m,e,"lit REPEAT1->HUFF1 empty bitstream");
        free(in);free(enc);free(m);
    }
    return 0;
}
