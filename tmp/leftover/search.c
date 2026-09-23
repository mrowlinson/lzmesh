#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint32_t rd32le(uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint16_t rd16le(uint8_t *p){ return (uint16_t)p[0]|((uint16_t)p[1]<<8); }
static size_t encb(uint8_t *d,size_t dc,uint8_t *s,size_t sc,int sel){ return compression_encode_buffer(d,dc,s,sc,NULL,(compression_algorithm)sel); }
int main(void){
    // brute force small inputs to find tok RAW + empty bitstream + multi-token
    // try: pattern + mutation, two runs, etc.
    struct { const char *name; int gen; size_t n; } cs[]={
        {"A50B50",20,100},{"A10B10x5",21,100},{"ABAB+CDCD",22,200},{"inc-bytes",23,500},
        {"two-words",24,1000},{"repeat-mix",25,2000},{"abc-repeat",26,5000},
        {"A500B500",27,1000},{"pattern12",28,3000},{"lorem",29,8000},
        {NULL,0,0}
    };
    for(int ci=0;cs[ci].name;ci++){
        size_t n=cs[ci].n; uint8_t *in=malloc(n);
        if(cs[ci].gen==20){ memset(in,'A',50); memset(in+50,'B',50); }
        else if(cs[ci].gen==21){ for(int k=0;k<5;k++){ memset(in+k*20,'A'+k,10); memset(in+k*20+10,'a'+k,10);} }
        else if(cs[ci].gen==22){ for(size_t i=0;i<100;i++) in[i]="AB"[i%2]; for(size_t i=100;i<200;i++) in[i]="CD"[(i-100)%2]; }
        else if(cs[ci].gen==23){ for(size_t i=0;i<n;i++) in[i]=(uint8_t)(i%251); }
        else if(cs[ci].gen==24){ const char *a="hello world "; const char *b="goodbye moon "; for(size_t i=0;i<n;i++){ const char *s=(i/100)%2?a:b; in[i]=s[i%strlen(s)]; } }
        else if(cs[ci].gen==25){ for(size_t i=0;i<n;i++) in[i]=(i%100<50)?'X':('0'+(i%10)); }
        else if(cs[ci].gen==26){ const char *t="abcabcabxabcabcabx"; for(size_t i=0;i<n;i++) in[i]=t[i%strlen(t)]; }
        else if(cs[ci].gen==27){ memset(in,'A',500); memset(in+500,'B',500); }
        else if(cs[ci].gen==28){ for(size_t i=0;i<n;i++) in[i]=(i%12<6)?'M':('0'+(i%6)); }
        else if(cs[ci].gen==29){ const char *t="Lorem ipsum dolor sit amet, consectetur adipiscing elit. "; for(size_t i=0;i<n;i++) in[i]=t[i%strlen(t)]; }
        size_t cap=n+8192; uint8_t *enc=malloc(cap);
        size_t e=encb(enc,cap,in,n,0xE05);
        printf("=== %s n=%zu e=%zu\n",cs[ci].name,n,e);
        if(e==0||enc[0]!=0x01){ printf(" not single-comp\n"); free(in); free(enc); continue; }
        uint32_t ds=rd32le(enc+1); uint16_t bso=rd16le(enc+5), fo=rd16le(enc+7);
        uint8_t *f=enc+fo; uint16_t fl=rd16le(f),tc=rd16le(f+2),lc=rd16le(f+4),litc=rd16le(f+6),dc=rd16le(f+8);
        int m0=fl&7,m1=(fl>>3)&7,m2=(fl>>6)&7,m3=(fl>>9)&7;
        printf(" ds=%u bso=%u fo=%u fl=0x%04x m=[%d,%d,%d,%d] tc=%u lc=%u litc=%u dc=%u bslen=%d\n",
            ds,bso,fo,fl,m0,m1,m2,m3,tc,lc,litc,dc,fo-bso);
        if(m1==0) { // tok RAW
            printf("  TOK-RAW CANDIDATE: byte_region[%d]: ",bso-9);
            for(int i=0;i<bso-9&&i<80;i++) printf("%02x ",enc[9+i]);
            printf("\n");
        }
        free(in); free(enc);
    }
    return 0;
}
