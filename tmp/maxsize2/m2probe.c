/* m2probe.c — maxsize2 boundary probe, Apple codec ONLY via dlopen(TARGET_DYLIB).
 * No LZMESH knowledge. Ops: info | enc | dec | cliff | census
 * Build: cc -O2 -o m2probe m2probe.c
 * Exit: 0 ok, 2 OOM-HOST (malloc fail), 3 dylib/symbol fail.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include <dlfcn.h>

typedef int compression_algorithm_t;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm_t);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm_t);
typedef size_t (*sz_fn)(compression_algorithm_t);

static enc_fn f_enc; static dec_fn f_dec; static sz_fn f_encsz, f_decsz;
static const char *used_dylib;

static uint64_t now_ns(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t);
    return (uint64_t)t.tv_sec*1000000000u+(uint64_t)t.tv_nsec; }
static uint64_t fnv(const uint8_t*p,size_t n){ uint64_t h=1469598103934665603ULL;
    for(size_t i=0;i<n;i++){ h^=p[i]; h*=1099511628211ULL; } return h; }
static uint64_t xs; static uint8_t xbyte(void){ xs^=xs<<13; xs^=xs>>7; xs^=xs<<17;
    return (uint8_t)(xs>>11); }

static const char lorem[]="lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod "
    "tempor incididunt ut labore et dolore magna aliqua enim ad minim veniam quis nostrud ";
/* fill dst[n] with pattern; id: 0 zeros,1 text(lorem cycle),2 rand(xorshift seed9) */
static void fill(uint8_t*d,size_t n,int pat){
    if(pat==0){ memset(d,0,n); }
    else if(pat==1){ size_t L=strlen(lorem); for(size_t i=0;i<n;i++) d[i]=(uint8_t)lorem[i%L]; }
    else { xs=9; for(size_t i=0;i<n;i++) d[i]=xbyte(); }
}
static int patid(const char*s){
    if(!strcmp(s,"zeros"))return 0; if(!strcmp(s,"text"))return 1;
    if(!strcmp(s,"rand"))return 2; return -1; }
static size_t parse_sz(const char*s){ return (size_t)strtoull(s,NULL,0); }

static int load_codec(void){
    const char *env=getenv("TARGET_DYLIB");
    const char *cands[4]={ env, "/usr/lib/libcompression.dylib",
        "libcompression.dylib", "/usr/lib/system/libcompression.dylib" };
    void *h=NULL;
    for(int i=0;i<4;i++){ if(!cands[i]||!*cands[i])continue;
        h=dlopen(cands[i],RTLD_NOW); if(h){ used_dylib=cands[i]; break; } }
    if(!h){ fprintf(stderr,"DLOPEN_FAIL env=%s err=%s\n",env?env:"(null)",dlerror()); return 3; }
    f_enc=(enc_fn)dlsym(h,"compression_encode_buffer");
    f_dec=(dec_fn)dlsym(h,"compression_decode_buffer");
    f_encsz=(sz_fn)dlsym(h,"compression_encode_scratch_buffer_size");
    f_decsz=(sz_fn)dlsym(h,"compression_decode_scratch_buffer_size");
    if(!f_enc||!f_dec||!f_encsz||!f_decsz){
        fprintf(stderr,"DLSYM_FAIL %p %p %p %p\n",(void*)f_enc,(void*)f_dec,
            (void*)f_encsz,(void*)f_decsz); return 3; }
    return 0;
}

int main(int argc,char**argv){
    if(argc<2){ fprintf(stderr,"usage: info|enc|dec|cliff|census ...\n"); return 1; }
    int rc=load_codec(); if(rc) return rc;
    if(!strcmp(argv[1],"info")){
        int sels[4]={0xE00,0xE01,0xE05,0xE09};
        printf("DYLIB=%s\n",used_dylib);
        for(int i=0;i<4;i++) printf("SEL=0x%X enc_scratch=%zu dec_scratch=%zu\n",
            sels[i],f_encsz(sels[i]),f_decsz(sels[i]));
        return 0;
    }
    if(!strcmp(argv[1],"enc")){
        /* enc <algohex> <pattern> <srclen> <dstcap> [savefile] */
        if(argc<6) return 1;
        int algo=(int)strtol(argv[2],NULL,0); int pat=patid(argv[3]);
        size_t sl=parse_sz(argv[4]), dc=parse_sz(argv[5]);
        if(pat<0) return 1;
        uint8_t *src=(uint8_t*)malloc(sl?sl:1);
        if(!src){ printf("OOM-HOST stage=src len=%zu\n",sl); return 2; }
        fill(src,sl,pat);
        uint8_t *dst=(uint8_t*)malloc(dc?dc:1);
        if(!dst){ printf("OOM-HOST stage=dst len=%zu\n",dc); free(src); return 2; }
        uint64_t t0=now_ns();
        size_t r=f_enc(dst,dc,src,sl,NULL,(compression_algorithm_t)algo);
        uint64_t dt=now_ns()-t0;
        int trunc=(r==dc&&dc>0);
        printf("ENC algo=0x%X pat=%s src=%zu dstcap=%zu ret=%zu ns=%llu trunc_suspect=%d fnv=%016llx\n",
            algo,argv[3],sl,dc,r,(unsigned long long)dt,trunc,
            (unsigned long long)(r?fnv(dst,r):0));
        if(argc>=7&&r>0){ FILE*f=fopen(argv[6],"wb");
            if(f){ fwrite(dst,1,r,f); fclose(f); printf("SAVED=%s\n",argv[6]); }
            else printf("SAVE_FAIL=%s\n",argv[6]); }
        free(dst); free(src); return 0;
    }
    if(!strcmp(argv[1],"dec")){
        /* dec <algohex> <encfile> <dstlen> <expectpat> <expectlen> */
        if(argc<7) return 1;
        int algo=(int)strtol(argv[2],NULL,0);
        size_t dl=parse_sz(argv[4]); int epat=patid(argv[5]);
        size_t el=parse_sz(argv[6]);
        FILE*f=fopen(argv[3],"rb"); if(!f){ printf("OPEN_FAIL=%s\n",argv[3]); return 1; }
        fseek(f,0,SEEK_END); long fl=ftell(f); fseek(f,0,SEEK_SET);
        uint8_t *src=(uint8_t*)malloc(fl>0?fl:1);
        if(!src){ fclose(f); printf("OOM-HOST stage=esrc len=%ld\n",fl); return 2; }
        if(fl>0&&(long)fread(src,1,fl,f)!=(long)fl){ fclose(f); return 1; } fclose(f);
        uint8_t *dst=(uint8_t*)malloc(dl?dl:1);
        if(!dst){ printf("OOM-HOST stage=ddst len=%zu\n",dl); free(src); return 2; }
        memset(dst,0xA5,dl);
        uint64_t t0=now_ns();
        size_t r=f_dec(dst,dl,src,(size_t)fl,NULL,(compression_algorithm_t)algo);
        uint64_t dt=now_ns()-t0;
        /* verify without 2nd giant buffer: zeros->scan; else regen small only */
        long bad=-1; size_t cmp=(r<dl?r:dl); if(cmp>el) cmp=el;
        if(epat==0){ bad=0; for(size_t i=0;i<cmp;i++) if(dst[i]!=0){bad++; if(bad>5)break;} }
        else if(el<=8*1024*1024){ uint8_t*ex=(uint8_t*)malloc(el?el:1);
            if(ex){ fill(ex,el,epat); bad=(memcmp(dst,ex,cmp)?1:0); free(ex);} }
        printf("DEC algo=0x%X encfile=%s enclen=%ld dstlen=%zu ret=%zu ns=%llu expect=%s/%zu badoff=%ld exact=%d\n",
            algo,argv[3],fl,dl,r,(unsigned long long)dt,argv[5],el,bad,(r==el&&bad==0));
        free(dst); free(src); return 0;
    }
    if(!strcmp(argv[1],"cliff")){
        /* cliff <algohex> <pattern> <n> <cap> : encode, decode w/ dstcap, prefix check */
        if(argc<6) return 1;
        int algo=(int)strtol(argv[2],NULL,0); int pat=patid(argv[3]);
        size_t n=parse_sz(argv[4]), cap=parse_sz(argv[5]);
        uint8_t *src=(uint8_t*)malloc(n?n:1);
        if(!src){ printf("OOM-HOST stage=csrc len=%zu\n",n); return 2; }
        fill(src,n,pat);
        size_t ec=n+64; uint8_t *enc=(uint8_t*)malloc(ec);
        if(!enc){ printf("OOM-HOST stage=cenc\n"); free(src); return 2; }
        size_t e=f_enc(enc,ec,src,n,NULL,(compression_algorithm_t)algo);
        uint8_t *dst=(uint8_t*)malloc(cap?cap:1);
        if(!dst){ printf("OOM-HOST stage=cdst len=%zu\n",cap); free(enc); free(src); return 2; }
        memset(dst,0xA5,cap);
        uint64_t t0=now_ns();
        size_t r=f_dec(dst,cap,enc,e,NULL,(compression_algorithm_t)algo);
        uint64_t dt=now_ns()-t0;
        size_t cmp=(r<cap?r:cap); if(cmp>n)cmp=n;
        int pok=(cmp==0)?1:(memcmp(dst,src,cmp)==0);
        printf("CLIFF algo=0x%X pat=%s N=%zu enc=%zu cap=%zu ret=%zu ns=%llu prefix_ok=%d\n",
            algo,argv[3],n,e,cap,r,(unsigned long long)dt,pok);
        free(dst); free(enc); free(src); return 0;
    }
    if(!strcmp(argv[1],"census")){
        /* census <pattern> <n> : E05 vs E09 bytes + validity */
        if(argc<4) return 1;
        int pat=patid(argv[2]); size_t n=parse_sz(argv[3]);
        uint8_t *src=(uint8_t*)malloc(n?n:1);
        if(!src){ printf("OOM-HOST stage=ssrc len=%zu\n",n); return 2; }
        fill(src,n,pat);
        size_t ec=n+64; uint8_t *e5=(uint8_t*)malloc(ec), *e9=(uint8_t*)malloc(ec);
        uint8_t *dd=(uint8_t*)malloc(n?n:1);
        if(!e5||!e9||!dd){ printf("OOM-HOST stage=sbuf\n"); return 2; }
        uint64_t t0=now_ns(); size_t b5=f_enc(e5,ec,src,n,NULL,(compression_algorithm_t)0xE05);
        uint64_t n5=now_ns()-t0;
        t0=now_ns(); size_t b9=f_enc(e9,ec,src,n,NULL,(compression_algorithm_t)0xE09);
        uint64_t n9=now_ns()-t0;
        size_t d5=f_dec(dd,n,e5,b5,NULL,(compression_algorithm_t)0xE05);
        int ok5=(d5==n&&memcmp(dd,src,n)==0);
        size_t d9=f_dec(dd,n,e9,b9,NULL,(compression_algorithm_t)0xE05);
        int ok9=(d9==n&&memcmp(dd,src,n)==0);
        /* + E00/E01 bonus widths */
        uint8_t *ex=(uint8_t*)malloc(ec);
        t0=now_ns(); size_t b0=f_enc(ex,ec,src,n,NULL,(compression_algorithm_t)0xE00);
        uint64_t n0=now_ns()-t0;
        t0=now_ns(); size_t b1=f_enc(ex,ec,src,n,NULL,(compression_algorithm_t)0xE01);
        uint64_t n1=now_ns()-t0;
        printf("CENSUS pat=%s N=%zu E00=%zu/%lluns E01=%zu/%lluns E05=%zu/%lluns E09=%zu/%lluns E09-E05=%lld E05ok=%d E09ok=%d\n",
            argv[2],n,b0,(unsigned long long)n0,b1,(unsigned long long)n1,
            b5,(unsigned long long)n5,b9,(unsigned long long)n9,
            (long long)b9-(long long)b5,ok5,ok9);
        free(ex); free(dd); free(e9); free(e5); free(src); return 0;
    }
    fprintf(stderr,"unknown op %s\n",argv[1]); return 1;
}
