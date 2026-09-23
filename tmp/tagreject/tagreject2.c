/* tagreject2.c — depth probes: multi-block walk, exhaustive pos2 sweep, trailing-invalid-after-FF */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint8_t g_in[1<<20];
static uint8_t g_enc[(1<<20)+4096];
static uint8_t g_dec[1<<20];
static uint32_t rd32le(const uint8_t *p){ return ((uint32_t)p[0])|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint16_t rd16le(const uint8_t *p){ return (uint16_t)p[0]|((uint16_t)p[1]<<8); }
static int walk(const uint8_t *src, size_t slen, int *nb, uint64_t *sum, long *term, int *trail){
    size_t pos=0; int n=0; uint64_t s=0; *term=-1; *trail=0;
    if(!slen) return 1;
    for(;;){
        if(pos>=slen) return 2;
        uint8_t t=src[pos];
        if(t==0xFF){ *term=(long)pos; *trail=(int)(slen-pos-1); break; }
        else if(t==0x00){ if(pos+5>slen) return 3; uint32_t ds=rd32le(src+pos+1);
            if(!ds||pos+5+ds>slen) return 4; pos+=5+ds; s+=ds; n++; }
        else if(t==0x01){ if(pos+9>slen) return 5; uint32_t ds=rd32le(src+pos+1); uint16_t fo=rd16le(src+pos+7);
            if(!ds||pos+(size_t)fo+10>slen) return 6; pos+=(size_t)fo+10; s+=ds; n++; }
        else return 9;
    }
    *nb=n; *sum=s; return 0;
}
static uint32_t rng_state=0x12345678;
static uint32_t xr(void){ rng_state^=rng_state<<13; rng_state^=rng_state>>17; rng_state^=rng_state<<5; return rng_state; }
int main(void){
    printf("--- WALK-MULTIBLOCK (random alphabets) ---\n");
    int alphas[]={4,16,64,256};
    for(unsigned a=0;a<sizeof(alphas)/sizeof(alphas[0]);a++){
        rng_state=0x12345678U+a;
        size_t n=300000;
        for(size_t i=0;i<n;i++) g_in[i]=(uint8_t)(xr()%alphas[a]);
        size_t e=compression_encode_buffer(g_enc,sizeof g_enc,g_in,n,NULL,COMPRESSION_LZMESH);
        int nb=-1,trail=-1; uint64_t sum=0; long term=-1;
        int w=walk(g_enc,e,&nb,&sum,&term,&trail);
        memset(g_dec,0xCC,sizeof g_dec);
        size_t d=e?compression_decode_buffer(g_dec,sizeof g_dec,g_enc,e,NULL,COMPRESSION_LZMESH):0;
        int m=(d==n&&memcmp(g_in,g_dec,n)==0);
        printf("WALKM alpha=%d in=%zu enc=%zu w=%d nblocks=%d sum=%llu trail=%d rt=%zu match=%d\n",
               alphas[a],n,e,w,nb,(unsigned long long)sum,trail,d,m);
        /* block tag sequence */
        if(w==0&&e>0){ size_t pos=0; int bi=0; printf("WALKM-tags alpha=%d:",alphas[a]);
            while(pos<e&&bi<12){ uint8_t t=g_enc[pos]; printf(" %02X",t);
                if(t==0xFF) break; else if(t==0x00) pos+=5+rd32le(g_enc+pos+1);
                else if(t==0x01) pos+=rd16le(g_enc+pos+7)+10; else break; bi++; }
            printf("\n"); }
    }
    /* text-like 1MB: lorem-ish repeat with variation -> force multiblock */
    {
        const char *words[]={"the ","quick ","brown ","fox ","jumps ","over ","lazy ","dog. ","lorem ","ipsum "};
        rng_state=999; size_t n=1000000, p=0; int wi=0;
        while(p<n){ const char *wstr=words[wi%10]; size_t L=strlen(wstr);
            if(p+L>n) L=n-p; memcpy(g_in+p,wstr,L); p+=L; wi++;
            if((xr()%37)==0&&p<n) g_in[p++]=(uint8_t)('0'+xr()%10); }
        size_t e=compression_encode_buffer(g_enc,sizeof g_enc,g_in,n,NULL,COMPRESSION_LZMESH);
        int nb=-1,trail=-1; uint64_t sum=0; long term=-1;
        int w=walk(g_enc,e,&nb,&sum,&term,&trail);
        static uint8_t bigdec[1<<20]; memset(bigdec,0xCC,sizeof bigdec);
        size_t d=e?compression_decode_buffer(bigdec,sizeof bigdec,g_enc,e,NULL,COMPRESSION_LZMESH):0;
        int m=(d==n&&memcmp(g_in,bigdec,n)==0);
        printf("WALKM text1M in=%zu enc=%zu w=%d nblocks=%d sum=%llu trail=%d rt=%zu match=%d\n",n,e,w,nb,(unsigned long long)sum,trail,d,m);
    }
    printf("--- EXHAUSTIVE POS2 (prefix rawA + TT/raw1B + END) ---\n");
    int acc=0, partial_prefix=0;
    for(int t=0x02;t<=0xFE;t++){
        uint8_t s[13]={0x00,0x01,0x00,0x00,0x00,0x41,(uint8_t)t,0x01,0x00,0x00,0x00,0x42,0xFF};
        memset(g_dec,0xCC,64);
        size_t r=compression_decode_buffer(g_dec,64,s,sizeof s,NULL,COMPRESSION_LZMESH);
        if(r!=0){acc++; printf("TAG2X-ACCEPT %02X ret=%zu\n",t,r);}
        if(r==0&&g_dec[0]==0x41) partial_prefix++;
        printf("TAG2X %02X ret=%zu d0=%02x d1=%02x\n",t,r,g_dec[0],g_dec[1]);
    }
    printf("TAG2X-SUMMARY tested=253 accepted=%d ret0_with_A-prefix=%d\n",acc,partial_prefix);
    printf("--- TRAILING-INVALID-AFTER-FF (rawA+END+[TT]+END) ---\n");
    {
        int tags[]={0x02,0x03,0x7F,0x80,0xFE};
        for(unsigned i=0;i<sizeof(tags)/sizeof(tags[0]);i++){
            uint8_t s[14]={0x00,0x01,0x00,0x00,0x00,0x41,0xFF,(uint8_t)tags[i],0x01,0x00,0x00,0x00,0x42,0xFF};
            memset(g_dec,0xCC,64);
            size_t r=compression_decode_buffer(g_dec,64,s,sizeof s,NULL,COMPRESSION_LZMESH);
            printf("FFTI %02X ret=%zu d0=%02x d1=%02x (expect 1,41: trailing invalid ignored)\n",tags[i],r,g_dec[0],g_dec[1]);
        }
    }
    printf("--- TRUNCATED-INVALID (TT + END only, no body) ---\n");
    {
        int tags[]={0x02,0x7F,0xFE};
        for(unsigned i=0;i<sizeof(tags)/sizeof(tags[0]);i++){
            uint8_t s[2]={(uint8_t)tags[i],0xFF};
            memset(g_dec,0xCC,64);
            size_t r=compression_decode_buffer(g_dec,64,s,sizeof s,NULL,COMPRESSION_LZMESH);
            printf("TRUNC %02X ret=%zu d0=%02x (expect 0; tag-vs-trunc ambiguous)\n",tags[i],r,g_dec[0]);
        }
        /* control: truncated VALID raw (00 + END only) */
        uint8_t s[2]={0x00,0xFF};
        memset(g_dec,0xCC,64);
        size_t r=compression_decode_buffer(g_dec,64,s,sizeof s,NULL,COMPRESSION_LZMESH);
        printf("TRUNC-validprefix ret=%zu d0=%02x (truncated valid tag)\n",r,g_dec[0]);
    }
    printf("DONE2\n");
    return 0;
}
