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

static void summarize(uint8_t *in, size_t n, const char *label){
    size_t ecap = n + 4096;
    uint8_t *enc=malloc(ecap);
    size_t e = compression_encode_buffer(enc, ecap, in, n, NULL, COMPRESSION_LZMESH);
    if(e==0){ printf("%s n=%zu e=0\n", label, n); free(enc); return; }
    // walk first block only
    if(enc[0]==0x00){
        printf("%s n=%zu e=%zu RAW ds=%u\n", label, n, e, rd32le(enc+1));
    } else if(enc[0]==0x01){
        uint32_t ds=rd32le(enc+1); uint16_t bo=rd16le(enc+5), fo=rd16le(enc+7);
        uint8_t *ftr=enc+fo;
        uint16_t flags=rd16le(ftr); uint16_t tc=rd16le(ftr+2),lc=rd16le(ftr+4),litc=rd16le(ftr+6),dc=rd16le(ftr+8);
        int m0=flags&7,m1=(flags>>3)&7,m2=(flags>>6)&7,m3=(flags>>9)&7;
        // count blocks
        size_t pos=0; int nb=0;
        while(pos<e){ uint8_t t=enc[pos]; if(t==0xFF) break;
            else if(t==0x00) pos+=5+rd32le(enc+pos+1);
            else if(t==0x01) pos+=rd16le(enc+pos+7)+10; else break; nb++; }
        printf("%s n=%zu e=%zu COMP#%d ds=%u bo=%u fo=%u br=%d bit=%d flags=0x%04x m=[%d,%d,%d,%d] c=[t%u,l%u,lit%u,d%u]\n",
            label,n,e,nb,ds,bo,fo,bo-9,fo-bo,flags,m0,m1,m2,m3,tc,lc,litc,dc);
    } else printf("%s n=%zu e=%zu tag=%02x\n", label,n,e,enc[0]);
    free(enc);
}
int main(void){
    // random alphabets
    srand(12345);
    int alphas[]={2,4,16,256};
    for(int a=0;a<4;a++){
        for(size_t n=100;n<=10000;n*=10){
            uint8_t *b=malloc(n);
            for(size_t i=0;i<n;i++) b[i]=(uint8_t)(rand()%alphas[a]);
            char lab[64]; snprintf(lab,sizeof lab,"randA%d",alphas[a]);
            summarize(b,n,lab); free(b);
        }
    }
    // text-like
    {
        const char *words[]={"the ","quick ","brown ","fox ","jumps ","over ","lazy ","dog. "};
        for(size_t n=500;n<=20000;n*=4){
            uint8_t *b=malloc(n); size_t p=0; int w=0;
            while(p<n){ const char *s=words[w%8]; size_t l=strlen(s);
                for(size_t i=0;i<l&&p<n;i++) b[p++]=s[i]; w++; }
            char lab[64]; snprintf(lab,sizeof lab,"text%zu",n);
            summarize(b,n,lab); free(b);
        }
    }
    // mixed: literals + matches, medium size to force huffman
    for(size_t n=2000;n<=60000;n*=3){
        uint8_t *b=malloc(n);
        for(size_t i=0;i<n;i++){
            if(i%97<80) b[i]='a'+(rand()%26);
            else b[i]=b[i-50-(rand()%10)];
        }
        char lab[64]; snprintf(lab,sizeof lab,"mix%zu",n);
        summarize(b,n,lab); free(b);
    }
    // incompressible: random bytes 256 alphabet large
    {
        size_t n=5000; uint8_t *b=malloc(n);
        for(size_t i=0;i<n;i++) b[i]=(uint8_t)rand();
        summarize(b,n,"incomp5k"); free(b);
    }
    // two-distinct tokens attempt: construct input with varied match lengths
    {
        size_t n=2000; uint8_t *b=malloc(n);
        memset(b,'X',n);
        // sprinkle distinct regions
        for(size_t i=200;i<n;i+=300){ for(int k=0;k<20;k++) b[i+k]='a'+k; }
        summarize(b,n,"sprinkle2k"); free(b);
    }
    return 0;
}
