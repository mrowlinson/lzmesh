/* errprobe2 — depth round: cut points, trailing, errno-preset, encode edges.
 * Build: xcrun clang -g -O0 -o errprobe2 errprobe2.c -lcompression
 */
#include <compression.h>
#include <dlfcn.h>
#include <errno.h>
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
typedef size_t (*enc_fn_t)(uint8_t*, size_t, const uint8_t*, size_t, const uint8_t*, compression_algorithm);
typedef size_t (*dec_fn_t)(uint8_t*, size_t, const uint8_t*, size_t, const uint8_t*, compression_algorithm);
static enc_fn_t p_enc; static dec_fn_t p_dec;
static uint64_t fnv1a64(const uint8_t *b, size_t n){uint64_t h=14695981039346656037ULL;for(size_t i=0;i<n;i++){h^=b[i];h*=1099511628211ULL;}return h;}
static size_t count_changed(const uint8_t *b,size_t n,uint8_t pat){size_t c=0;for(size_t i=0;i<n;i++)if(b[i]!=pat)c++;return c;}
static void hexdump(const uint8_t *b,size_t n){for(size_t i=0;i<n;i++)printf("%02x%s",b[i],i+1<n?" ":"");}
int main(void){
    void *h=dlopen(NULL,RTLD_NOW);
    p_enc=dlsym(h,"compression_encode_buffer"); p_dec=dlsym(h,"compression_decode_buffer");
    /* valid streams */
    size_t nB=10000; uint8_t *inB=malloc(nB); memset(inB,'A',nB);
    size_t capE=nB+1024; uint8_t *encB=malloc(capE);
    size_t eB=p_enc(encB,capE,inB,nB,NULL,COMPRESSION_LZMESH);
    printf("VALID-B eB=%zu full: ",eB); hexdump(encB,eB); printf("\n");
    const char *sent="The quick brown fox jumps over the lazy dog. ";
    size_t sl=strlen(sent); size_t nT=50000; uint8_t *inT=malloc(nT);
    for(size_t i=0;i<nT;i++)inT[i]=sent[i%sl];
    uint8_t *encT=malloc(nT+1024); size_t eT=p_enc(encT,nT+1024,inT,nT,NULL,COMPRESSION_LZMESH);
    printf("VALID-T eT=%zu full: ",eT); hexdump(encT,eT); printf("\n");
    /* small valid: 1 byte 'A' -> raw */
    uint8_t in1[1]={0x41}; uint8_t enc1[32]; size_t e1=p_enc(enc1,sizeof enc1,in1,1,NULL,COMPRESSION_LZMESH);
    printf("VALID-1 e1=%zu full: ",e1); hexdump(enc1,e1); printf("\n");
    fflush(stdout);

    /* cut points x8 on VALID-B */
    printf("--- CUT-B eB=%zu dst=10000 ---\n",eB);
    size_t cutsB[8]={1,5,9,10,13,16,22,26};
    for(int i=0;i<8;i++){
        size_t cl=cutsB[i]; if(cl>=eB) {printf("CUT-B%d len%zu SKIP >=eB\n",i,cl);continue;}
        uint8_t *dst=malloc(nB); memset(dst,0xAA,nB);
        errno=0; size_t r=p_dec(dst,nB,encB,cl,NULL,COMPRESSION_LZMESH); int er=errno;
        size_t ch=count_changed(dst,nB,0xAA); uint64_t hh=fnv1a64(dst,nB);
        printf("CUT-B%d len%zu/%zu ret=%zu errno=%d chg=%zu hash=%016"PRIx64" b0=%02x\n",i,cl,eB,r,er,ch,hh,dst[0]);
        free(dst);
    }
    /* cut points x8 on VALID-T */
    printf("--- CUT-T eT=%zu dst=50000 ---\n",eT);
    for(int i=0;i<8;i++){
        size_t cl=(eT*(i+1))/9; if(cl==0)cl=1; if(cl>=eT)cl=eT-1;
        uint8_t *dst=malloc(nT); memset(dst,0xAA,nT);
        errno=0; size_t r=p_dec(dst,nT,encT,cl,NULL,COMPRESSION_LZMESH); int er=errno;
        size_t ch=count_changed(dst,nT,0xAA); uint64_t hh=fnv1a64(dst,nT);
        printf("CUT-T%d len%zu/%zu ret=%zu errno=%d chg=%zu hash=%016"PRIx64" b0=%02x\n",i,cl,eT,r,er,ch,hh,dst[0]);
        free(dst);
    }
    /* trunc-noEND with dst==ds and dst>ds */
    printf("--- TRUNC-NOEND vs dstsize ---\n");
    {
        size_t cl=eB-1;
        size_t dss[]={10000,20000,4096};
        for(int i=0;i<3;i++){
            size_t ds=dss[i]; uint8_t *dst=malloc(ds); memset(dst,0xAA,ds);
            errno=0; size_t r=p_dec(dst,ds,encB,cl,NULL,COMPRESSION_LZMESH); int er=errno;
            size_t ch=count_changed(dst,ds,0xAA);
            printf("NOEND-B dst%zu srclen%zu ret=%zu errno=%d chg=%zu b0=%02x\n",ds,cl,r,er,ch,dst[0]);
            free(dst);
        }
    }
    /* trailing bytes after END */
    printf("--- TRAILING ---\n");
    {
        uint8_t *s=malloc(eB+2); memcpy(s,encB,eB); s[eB]=0x00; /* valid + 00 */
        uint8_t *dst=malloc(nB); memset(dst,0xAA,nB);
        errno=0; size_t r=p_dec(dst,nB,s,eB+1,NULL,COMPRESSION_LZMESH); int er=errno;
        size_t ch=count_changed(dst,nB,0xAA); int ok=(r==nB&&memcmp(dst,inB,nB)==0);
        printf("TRAIL1 validB+00 len%zu ret=%zu errno=%d chg=%zu match=%d\n",eB+1,r,er,ch,ok);
        free(s); free(dst);
        uint8_t *s2=malloc(eB+1); memcpy(s2,encB,eB-1); s2[eB-1]=0x00; /* replace END with 00 */
        uint8_t *d2=malloc(nB); memset(d2,0xAA,nB);
        errno=0; size_t r2=p_dec(d2,nB,s2,eB,NULL,COMPRESSION_LZMESH); int er2=errno;
        printf("TRAIL2 END->00 len%zu ret=%zu errno=%d chg=%zu\n",eB,r2,er2,count_changed(d2,nB,0xAA));
        free(s2); free(d2);
        /* ff + ff (double END) */
        uint8_t dbl[2]={0xff,0xff}; uint8_t *d3=malloc(16); memset(d3,0xAA,16);
        errno=0; size_t r3=p_dec(d3,16,dbl,2,NULL,COMPRESSION_LZMESH);
        printf("TRAIL3 ff-ff len2 ret=%zu errno=%d chg=%zu\n",r3,errno,count_changed(d3,16,0xAA));
        free(d3);
        /* ff + 00 */
        uint8_t ff00[2]={0xff,0x00}; uint8_t *d4=malloc(16); memset(d4,0xAA,16);
        errno=0; size_t r4=p_dec(d4,16,ff00,2,NULL,COMPRESSION_LZMESH);
        printf("TRAIL4 ff-00 len2 ret=%zu errno=%d chg=%zu\n",r4,errno,count_changed(d4,16,0xAA));
        free(d4);
    }
    /* header edge variants */
    printf("--- HEADER-EDGES ---\n");
    {
        struct {const char *id; uint8_t b[8]; size_t n;} v[]={
            {"H1-tag00-len1",{0x00},1},
            {"H2-tag00-len5-nodata",{0x00,0x01,0x00,0x00,0x00},5},
            {"H3-raw-ds0",{0x00,0x00,0x00,0x00,0x00,0xff},6},
            {"H4-tagFE",{0xfe},1},
            {"H5-tag01-len1",{0x01},1},
            {"H6-tag01-len9-min",{0x01,0x01,0x00,0x00,0x00,0x09,0x00,0x09},8},
        };
        for(int i=0;i<6;i++){
            uint8_t *dst=malloc(4096); memset(dst,0xAA,4096);
            errno=0; size_t r=p_dec(dst,4096,v[i].b,v[i].n,NULL,COMPRESSION_LZMESH); int er=errno;
            printf("%s len%zu ret=%zu errno=%d chg=%zu\n",v[i].id,v[i].n,r,er,count_changed(dst,4096,0xAA));
            free(dst);
        }
    }
    /* bit-flip sweep on VALID-T: flip 1 bit per byte, classify reject vs silent-corrupt */
    printf("--- FLIP-T eT=%zu (flip LSB each byte) ---\n",eT);
    {
        int n_reject=0,n_ok=0,n_silent=0;
        for(size_t i=0;i<eT;i++){
            uint8_t *s=malloc(eT); memcpy(s,encT,eT); s[i]^=0x01;
            uint8_t *dst=malloc(nT); memset(dst,0xAA,nT);
            errno=0; size_t r=p_dec(dst,nT,s,eT,NULL,COMPRESSION_LZMESH);
            if(r==0) n_reject++;
            else if(r==nT && memcmp(dst,inT,nT)==0) n_ok++;
            else n_silent++;
            /* print first 10 + last + summary per byte? print all for evidence */
            int match=(r==nT&&memcmp(dst,inT,nT)==0);
            size_t ch=count_changed(dst,nT,0xAA);
            printf("FLIP-T%zu ret=%zu match=%d chg=%zu\n",i,r,match,ch);
            free(s); free(dst);
        }
        printf("FLIP-T-SUMMARY reject=%d ok=%d silent=%d total=%zu\n",n_reject,n_ok,n_silent,eT);
    }
    /* errno preset */
    printf("--- ERRNO-PRESET ---\n");
    {
        uint8_t *dst=malloc(4096); memset(dst,0xAA,4096);
        static const uint8_t bad[]={0x02};
        errno=9999; size_t r=p_dec(dst,4096,bad,1,NULL,COMPRESSION_LZMESH); int er=errno;
        printf("ERRNO-DEC-REJECT preset9999 ret=%zu after=%d\n",r,er);
        errno=9999; uint8_t *d2=malloc(nB); memset(d2,0xAA,nB);
        size_t r2=p_dec(d2,nB,encB,eB,NULL,COMPRESSION_LZMESH); int er2=errno;
        printf("ERRNO-DEC-OK preset9999 ret=%zu after=%d\n",r2,er2);
        free(d2);
        uint8_t *e=malloc(capE); memset(e,0xBB,capE);
        errno=9999; size_t r3=p_enc(e,capE,inB,nB,NULL,COMPRESSION_LZMESH); int er3=errno;
        printf("ERRNO-ENC-OK preset9999 ret=%zu after=%d\n",r3,er3);
        free(e); free(dst);
    }
    /* encode prefix check + tiny dst */
    printf("--- ENC-PREFIX/TINY ---\n");
    {
        /* want-1 full compare */
        uint8_t *d=malloc(eB-1); memset(d,0xBB,eB-1);
        size_t r=p_enc(d,eB-1,inB,nB,NULL,COMPRESSION_LZMESH);
        int is_prefix=(memcmp(d,encB,eB-1)==0);
        printf("ENC-PREFIX want-1 ret=%zu is_prefix_of_valid=%d\n",r,is_prefix);
        free(d);
        size_t tinys[]={1,5,10};
        for(int i=0;i<3;i++){
            size_t c=tinys[i]; uint8_t *dd=malloc(c); memset(dd,0xBB,c);
            errno=0; size_t rr=p_enc(dd,c,inB,nB,NULL,COMPRESSION_LZMESH);
            size_t ch=count_changed(dd,c,0xBB);
            int pre=(c<=eB)&&(memcmp(dd,encB,rr==0?ch:c)==0); /* rough */
            printf("ENC-TINY cap%zu ret=%zu errno=%d chg=%zu head:",c,rr,errno,ch);
            hexdump(dd,c<8?c:8); printf("\n");
            free(dd);
        }
        /* encode empty with cap0, cap1 */
        {
            static const uint8_t dum=0;
            errno=0; size_t r0=p_enc(NULL,0,&dum,0,NULL,COMPRESSION_LZMESH);
            printf("ENC-EMPTY-cap0-nulldst ret=%zu errno=%d\n",r0,errno);
            uint8_t dd[1]; memset(dd,0xBB,1);
            errno=0; size_t r1=p_enc(dd,1,&dum,0,NULL,COMPRESSION_LZMESH);
            printf("ENC-EMPTY-cap1 ret=%zu byte=%02x errno=%d\n",r1,dd[0],errno);
        }
        /* NULL dst size0 src valid (forked inline? safe per round1, do inline with fork) */
        pid_t pid=fork();
        if(pid==0){ errno=0; size_t rr=p_enc(NULL,0,inB,nB,NULL,COMPRESSION_LZMESH); printf("CHILD enc-nulldst-0 ret=%zu errno=%d\n",rr,errno); fflush(stdout); _exit(0);}
        else {int st; waitpid(pid,&st,0); printf("ENC-NULLDST-0 parent status exit=%d sig=%d\n",WIFEXITED(st)?WEXITSTATUS(st):-1,WIFSIGNALED(st)?WTERMSIG(st):0);}
        pid=fork();
        if(pid==0){ uint8_t dd[16]; memset(dd,0xAA,16); errno=0; size_t rr=p_dec(dd,16,NULL,0,NULL,COMPRESSION_LZMESH); printf("CHILD dec-nullsrc-0-inline ret=%zu errno=%d chg=%zu\n",rr,errno,count_changed(dd,16,0xAA)); fflush(stdout); _exit(0);}
        else {int st; waitpid(pid,&st,0); printf("DEC-NULLSRC-0 parent exit=%d\n",WIFEXITED(st)?WEXITSTATUS(st):-1);}
        pid=fork();
        if(pid==0){ errno=0; size_t rr=p_dec(NULL,0,NULL,0,NULL,COMPRESSION_LZMESH); printf("CHILD dec-nullboth-0 ret=%zu errno=%d\n",rr,errno); fflush(stdout); _exit(0);}
        else {int st; waitpid(pid,&st,0); printf("DEC-NULLBOTH-0 parent exit=%d\n",WIFEXITED(st)?WEXITSTATUS(st):-1);}
    }
    printf("DONE2\n");
    return 0;
}
