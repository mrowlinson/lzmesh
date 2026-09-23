/* enc0_phase2.c — precise divergence + extent + incompressible + empty */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <sys/wait.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
#define ALG_E00 ((compression_algorithm)0xE00)

static uint64_t rng_state;
static uint64_t xs(void){uint64_t x=rng_state;x^=x>>12;x^=x<<25;x^=x>>27;rng_state=x;return x*0x2545F4914F6CDD1DULL;}
static void rng_reset(uint64_t s){rng_state=s;}
static void fill_alpha(uint8_t*b,size_t n,int a,uint64_t s){rng_reset(s);for(size_t i=0;i<n;i++)b[i]=(uint8_t)(xs()%(uint64_t)a);}
static void fill_textlike(uint8_t*b,size_t n,uint64_t s){
    static const char*W[]={"the ","quick ","brown ","fox ","jumps ","over ","lazy ","dog ","lorem ","ipsum ","dolor ","sit ","amet ","mesh ","block ","huffman ","lazy ","parse "};
    int nw=sizeof(W)/sizeof(W[0]);rng_reset(s);size_t o=0;
    while(o<n){const char*w=W[xs()%(uint64_t)nw];size_t wl=strlen(w);
        if((xs()%17)==0){size_t nb=1+xs()%8;for(size_t k=0;k<nb&&o<n;k++,o++)b[o]=(uint8_t)(xs()&0xFF);}
        else{for(size_t k=0;k<wl&&o<n;k++,o++)b[o]=(uint8_t)w[k];}}}
static int block_walk(const uint8_t*s,size_t len,int*nb,size_t*ds,size_t*bl,int mb){
    size_t pos=0;int n=0;size_t d=0;if(len<1)return 0;
    while(1){if(pos>=len)return 0;uint8_t t=s[pos];
        if(t==0xFF){if(pos!=len-1)return 0;if(nb)*nb=n;if(ds)*ds=d;return 1;}
        else if(t==0x00){if(pos+5>len)return 0;uint32_t v=s[pos+1]|(s[pos+2]<<8)|(s[pos+3]<<16)|(s[pos+4]<<24);
            if(bl&&n<mb)bl[n]=5+(size_t)v;d+=v;n++;pos+=5+(size_t)v;}
        else if(t==0x01){if(pos+9>len)return 0;uint32_t v=s[pos+1]|(s[pos+2]<<8)|(s[pos+3]<<16)|(s[pos+4]<<24);
            uint16_t fo=s[pos+7]|(s[pos+8]<<8);size_t blen=(size_t)fo+10;
            if(bl&&n<mb)bl[n]=blen;d+=v;n++;pos+=blen;}
        else return 0;if(n>100000)return 0;}}
static size_t ample_size(size_t n){return n+65536+16;}

/* precise: first diff in [0,cmp) between dst and ample; cmp=min(cap,needed).
 * written_extent = max i<cap with dst[i]!=sent +1, else 0.
 * beyond = count i in [cap,ample) with dst[i]!=sent. */
static void probe_cap(const char*c,const uint8_t*src,size_t slen,compression_algorithm alg,const char*an,
                      size_t needed,const uint8_t*ample,size_t cap){
    size_t ample_sz=ample_size(slen);
    uint8_t *dst=malloc(ample_sz);
    memset(dst,0xA5,ample_sz);
    size_t ret=compression_encode_buffer(dst,cap,src,slen,NULL,alg);
    size_t cmp = cap<needed?cap:needed;
    long first=-1;for(size_t i=0;i<cmp;i++){if(dst[i]!=ample[i]){first=(long)i;break;}}
    size_t extent=0;for(size_t i=0;i<cap&&i<ample_sz;i++){if(dst[i]!=0xA5)extent=i+1;}
    size_t beyond=0;for(size_t i=cap;i<ample_sz;i++){if(dst[i]!=0xA5)beyond++;}
    /* tag bytes at ample block starts, as seen in dst (if within cap) */
    /* recompute block starts */
    size_t starts[64];int nst=0;{size_t p=0;while(p<needed){if(ample[p]==0xFF)break;
        if(nst<64)starts[nst++]=p;
        if(ample[p]==0x00){uint32_t v=ample[p+1]|(ample[p+2]<<8)|(ample[p+3]<<16)|(ample[p+4]<<24);p+=5+(size_t)v;}
        else if(ample[p]==0x01){uint16_t fo=ample[p+7]|(ample[p+8]<<8);p+=(size_t)fo+10;}
        else break;}}
    printf("P2 c=%s a=%s cap=%zu(need%+ld) ret=%zu extent=%zu beyond=%zu firstdiff=%ld",
           c,an,cap,(long)cap-(long)needed,ret,extent,beyond,first);
    if(first>=0){
        printf(" dst[%ld]=%02x ample=%02x ctx_dst=",first,dst[first],ample[first]);
        long s=first-8;if(s<0)s=0;long e=first+8;if(e>=(long)cap)e=(long)cap-1;
        for(long i=s;i<=e;i++){printf("%02x",dst[i]);if(i==first)printf("*");if(i<e)printf(" ");}
        printf(" ctx_ample=");
        for(long i=s;i<=e&&i<(long)needed;i++){printf("%02x",ample[i]);if(i==first)printf("*");if(i<e)printf(" ");}
    }
    printf(" tags(dst/ample)=");
    for(int i=0;i<nst;i++){size_t o=starts[i];
        if(o<cap)printf("[%zu:%02x/%02x]",o,dst[o],ample[o]);
        else printf("[%zu:--/%02x]",o,ample[o]);}
    printf("\n");
    /* full hex for tiny caps */
    if(cap<=64){
        printf("  dst_full:");
        for(size_t i=0;i<cap;i++)printf(" %02x",dst[i]);
        printf("\n  amp_full:");
        for(size_t i=0;i<cmp;i++)printf(" %02x",ample[i]);
        printf("\n");
    }
    fflush(stdout);
    free(dst);
}
static void test_one(const char*c,uint8_t*src,size_t slen,compression_algorithm alg,const char*an,
                     long *deltas,int nd,size_t *abscaps,int na){
    size_t asz=ample_size(slen);uint8_t*out=malloc(asz);memset(out,0xA5,asz);
    size_t need=compression_encode_buffer(out,asz,src,slen,NULL,alg);
    int nb=-1;size_t ds=0;size_t bl[64];int v=0;
    if(need>0&&need<=asz)v=block_walk(out,need,&nb,&ds,bl,64);
    printf("AMPLE2 c=%s a=%s slen=%zu need=%zu walk=%d nblocks=%d dsum=%zu\n",c,an,slen,need,v,nb,ds);
    if(nb>0){printf("BLENS2 c=%s a=%s",c,an);for(int i=0;i<nb&&i<64;i++)printf(" %zu(tag%02x)",bl[i],out[i==0?0:({size_t p=0;for(int k=0;k<i;k++)p+=bl[k];p;})]);printf(" total=%zu\n",need);}
    /* block-start offsets for prefix caps */
    size_t cum=0;size_t starts[64];for(int i=0;i<nb&&i<64;i++){starts[i]=cum;cum+=bl[i];}
    for(int i=0;i<nd;i++){long capl=(long)need+deltas[i];if(capl<0)continue;probe_cap(c,src,slen,alg,an,need,out,(size_t)capl);}
    for(int i=0;i<na;i++){probe_cap(c,src,slen,alg,an,need,out,abscaps[i]);}
    /* prefix boundaries */
    cum=0;for(int k=0;k<nb&&k<64;k++){cum+=bl[k];
        if(cum>=1)probe_cap(c,src,slen,alg,an,need,out,cum-1);
        probe_cap(c,src,slen,alg,an,need,out,cum);
        if(cum+1<need)probe_cap(c,src,slen,alg,an,need,out,cum+1);}
    free(out);
}
static void null_fork(const char*lab,uint8_t*d,size_t c,const uint8_t*s,size_t sl,compression_algorithm a){
    int p[2];pipe(p);pid_t pid=fork();
    if(pid==0){close(p[0]);size_t r=compression_encode_buffer(d,c,s,sl,NULL,a);ssize_t w=write(p[1],&r,sizeof r);(void)w;close(p[1]);_exit(0);}
    close(p[1]);size_t r=0;int got=(read(p[0],&r,sizeof r)==(ssize_t)sizeof r);close(p[0]);int st=0;waitpid(pid,&st,0);
    if(WIFEXITED(st)&&WEXITSTATUS(st)==0&&got)printf("NULL2 %s ret=%zu crash=0\n",lab,r);
    else if(WIFSIGNALED(st))printf("NULL2 %s crash=1 sig=%d\n",lab,WTERMSIG(st));
    else printf("NULL2 %s crash=1 st=%d got=%d\n",lab,st,got);
}
int main(void){
    printf("phase2 start\n");
    size_t nT=300000,nA=200000,nR=20000,nR2=100,nE=0,n1=1;
    uint8_t *bT=malloc(nT),*bA=malloc(nA),*bR=malloc(nR),*bR2=malloc(nR2),*b1=malloc(1);
    fill_textlike(bT,nT,0xC0FFEE1ULL);
    fill_alpha(bA,nA,32,0xBEEF2ULL);
    fill_alpha(bR,nR,256,0xDEAD1ULL);
    fill_alpha(bR2,nR2,256,0xDEAD2ULL);
    b1[0]='Z';
    uint8_t tiny[64];memset(tiny,'X',64);
    long deltas[]={-3,-2,-1,0,1};
    size_t smallcaps[]={0,1,2,5,6,9,10};
    test_one("text300k",bT,nT,COMPRESSION_LZMESH,"E05",deltas,5,smallcaps,7);
    test_one("alpha32-200k",bA,nA,COMPRESSION_LZMESH,"E05",deltas,5,smallcaps,7);
    test_one("rand256-20k",bR,nR,COMPRESSION_LZMESH,"E05",deltas,5,smallcaps,7);
    test_one("rand256-100",bR2,nR2,COMPRESSION_LZMESH,"E05",deltas,5,smallcaps,7);
    /* empty + 1-byte in-process safe checks */
    {
        uint8_t dst[16];memset(dst,0xA5,16);
        size_t r0=compression_encode_buffer(dst,sizeof dst,tiny,0,NULL,COMPRESSION_LZMESH);
        printf("EMPTY slen=0 cap=16 ret=%zu dst0=%02x dst1=%02x\n",r0,dst[0],r0>1?dst[1]:0xA5);
        memset(dst,0xA5,16);
        size_t r1=compression_encode_buffer(dst,0,tiny,0,NULL,COMPRESSION_LZMESH);
        printf("EMPTY slen=0 cap=0 ret=%zu touched=%d\n",r1,dst[0]!=0xA5);
        memset(dst,0xA5,16);
        size_t r2=compression_encode_buffer(dst,1,tiny,0,NULL,COMPRESSION_LZMESH);
        printf("EMPTY slen=0 cap=1 ret=%zu dst0=%02x\n",r2,dst[0]);
        /* srcNULL len0 in-process, check content */
        memset(dst,0xA5,16);
        size_t r3=compression_encode_buffer(dst,sizeof dst,NULL,0,NULL,COMPRESSION_LZMESH);
        printf("SRCNULL0 E05 ret=%zu dst0=%02x\n",r3,dst[0]);
        memset(dst,0xA5,16);
        size_t r4=compression_encode_buffer(dst,sizeof dst,NULL,0,NULL,ALG_E00);
        printf("SRCNULL0 E00 ret=%zu dst0=%02x\n",r4,dst[0]);
        /* 1-byte input ladder */
        size_t asz=ample_size(1);uint8_t*o=malloc(asz);
        size_t need=compression_encode_buffer(o,asz,b1,1,NULL,COMPRESSION_LZMESH);
        printf("ONEBYTE E05 need=%zu bytes:",need);for(size_t i=0;i<need;i++)printf(" %02x",o[i]);printf("\n");
        for(long d=-2;d<=1;d++){uint8_t dd[16];memset(dd,0xA5,16);size_t cap=(size_t)((long)need+d);
            size_t rr=compression_encode_buffer(dd,cap,b1,1,NULL,COMPRESSION_LZMESH);
            printf("ONEBYTE cap=need%+ld(%zu) ret=%zu dst:",d,cap,rr);for(size_t i=0;i<cap&&i<16;i++)printf(" %02x",dd[i]);printf("\n");}
        free(o);
    }
    /* E00 contrast on one multi + incompressible */
    test_one("text300k",bT,nT,ALG_E00,"E00",deltas,5,smallcaps,7);
    test_one("rand256-20k",bR,nR,ALG_E00,"E00",deltas,5,smallcaps,7);
    /* NULL matrix */
    printf("# null2\n");
    static uint8_t db[65536];memset(db,0xA5,sizeof db);
    null_fork("E05/dstNULL-cap0-srcVALID-len0",NULL,0,tiny,0,COMPRESSION_LZMESH);
    null_fork("E05/dstNULL-cap16-srcVALID-len0",NULL,16,tiny,0,COMPRESSION_LZMESH);
    null_fork("E05/dstNULL-cap0-srcNULL-len0",NULL,0,NULL,0,COMPRESSION_LZMESH);
    null_fork("E00/dstNULL-cap0-srcVALID-len0",NULL,0,tiny,0,ALG_E00);
    printf("phase2 done\n");
    return 0;
}
