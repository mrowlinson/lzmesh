/* xmulti.c — multi-block cross-codec + forged (own harness) */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define ALG5 ((compression_algorithm)0xE05)
#define ALG_Z ((compression_algorithm)0x205)
#define ALG_F ((compression_algorithm)0x801)
#define ALG_4 ((compression_algorithm)0x100)
#define ALG_M ((compression_algorithm)0x306)
static uint64_t fnv(const uint8_t*p,size_t n){uint64_t h=14695981039346656037ULL;for(size_t i=0;i<n;i++){h^=p[i];h*=1099511628211ULL;}return h;}
static uint32_t xs(uint32_t*s){uint32_t x=*s;x^=x<<13;x^=x>>17;x^=x<<5;*s=x;return x;}
static uint16_t r16(const uint8_t*p){return p[0]|(p[1]<<8);}
static uint32_t r32(const uint8_t*p){return p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);}
static void w32(uint8_t*p,uint32_t v){p[0]=v&0xff;p[1]=(v>>8)&0xff;p[2]=(v>>16)&0xff;p[3]=(v>>24)&0xff;}
typedef struct{int nb;int tags[512];uint32_t ds[512];size_t off[512];size_t len[512];size_t endpos;uint64_t sum;int valid;} walk_t;
static int bwalk(const uint8_t*s,size_t n,walk_t*w){
    memset(w,0,sizeof(*w));size_t pos=0;uint64_t sum=0;int nb=0;
    while(1){
        if(pos>=n)return 1;
        uint8_t t=s[pos];
        if(t==0xFF){w->nb=nb;w->sum=sum;w->endpos=pos;w->valid=(pos==n-1);return (pos==n-1)?0:3;}
        if(t==0x00){if(pos+5>n)return 2;uint32_t ds=r32(s+pos+1);if(nb<512){w->tags[nb]=t;w->ds[nb]=ds;w->off[nb]=pos;w->len[nb]=5+(size_t)ds;}nb++;sum+=ds;pos+=5+(size_t)ds;}
        else if(t==0x01){if(pos+9>n)return 3;uint32_t ds=r32(s+pos+1);uint16_t fo=r16(s+pos+7);if(nb<512){w->tags[nb]=t;w->ds[nb]=ds;w->off[nb]=pos;w->len[nb]=(size_t)fo+10;}nb++;sum+=ds;pos+=(size_t)fo+10;}
        else return 4;
        if(nb>500)return 5;if(pos>n)return 6;
    }
}
static void gen_alpha(uint8_t*d,size_t n,int alpha,uint32_t seed){uint32_t st=seed;for(size_t i=0;i<n;i++){uint32_t v=xs(&st);d[i]=(alpha>=256)?(uint8_t)(v>>9):(uint8_t)((v>>7)%alpha);}}
static void gen_f1(uint8_t*d,size_t n){gen_alpha(d,64*1024,256,0x1111u);gen_alpha(d+64*1024,n-64*1024,16,0x2222u);}
static void gen_mixed(uint8_t*d,size_t n){static const char*st_="The quick brown fox jumps over the lazy dog. Pack my box! ";size_t sl=strlen(st_);uint32_t s2=0x9e3779b9u;for(size_t i=0;i<n;i++){size_t seg=(i/32768)%2;if(seg==0)d[i]=(uint8_t)st_[i%sl];else d[i]=(uint8_t)(xs(&s2)>>9);}}
static void hx(const uint8_t*p,size_t n){size_t m=n<32?n:32;for(size_t i=0;i<m;i++)printf("%02x%s",p[i],(i+1==m)?"":" ");}
static const char*an(compression_algorithm a){switch((unsigned)a){case 0x205:return "ZLIB";case 0x801:return "LZFSE";case 0x100:return "LZ4";case 0x306:return "LZMA";case 0xE05:return "LZMESH";default:return "?";}}

static void xmatrix_multi(void){
    printf("# XMULTI-A: multi-block LZMESH -> ZLIB/LZFSE/LZ4/LZMA\n");
    struct{const char*name;int kind;int alpha;size_t sn;} cases[]={
        {"ALPHA8-256K",0,8,262144},{"ALPHA16-256K",0,16,262144},{"ALPHA32-256K",0,32,262144},
        {"ALPHA64-256K",0,64,262144},{"F1-RAW-FIRST-320K",1,0,327680},{"MIXED-256K",2,0,262144},
    };
    compression_algorithm others[]={ALG_Z,ALG_F,ALG_4,ALG_M};
    const size_t DCAP=4*1024*1024;
    uint8_t*dec=malloc(DCAP);
    for(size_t ci=0;ci<sizeof(cases)/sizeof(cases[0]);ci++){
        size_t sn=cases[ci].sn;uint8_t*src=malloc(sn);uint8_t*enc=malloc(sn+300000);
        if(cases[ci].kind==0)gen_alpha(src,sn,cases[ci].alpha,0x12345678u);
        else if(cases[ci].kind==1)gen_f1(src,sn);
        else gen_mixed(src,sn);
        size_t en=compression_encode_buffer(enc,sn+300000,src,sn,NULL,ALG5);
        if(!en){printf("XM-A\t%s\tENCFAIL\n",cases[ci].name);free(src);free(enc);continue;}
        walk_t w;bwalk(enc,en,&w);
        uint8_t*selfd=malloc(sn+64);size_t selfr=compression_decode_buffer(selfd,sn+64,enc,en,NULL,ALG5);
        int selfok=(selfr==sn&&!memcmp(selfd,src,sn));free(selfd);
        printf("XM-A-SELF\t%s\tsn=%zu en=%zu nb=%d sum=%llu tag0=%02x ds0=%u self=%zu ok=%d\n",
            cases[ci].name,sn,en,w.nb,(unsigned long long)w.sum,w.nb?w.tags[0]:0xEE,w.nb?w.ds[0]:0,selfr,selfok);
        for(size_t oi=0;oi<4;oi++){
            memset(dec,0xEE,DCAP);
            size_t dr=compression_decode_buffer(dec,DCAP,enc,en,NULL,others[oi]);
            uint64_t h=(dr>0&&dr<=DCAP)?fnv(dec,dr<4096?dr:4096):0;
            int match=0;size_t pre=0;
            if(dr>0&&dr<=DCAP){if(dr==sn&&!memcmp(dec,src,sn))match=1;else{size_t cm=dr<sn?dr:sn;while(pre<cm&&dec[pre]==src[pre])pre++;}}
            printf("XM-A\t%s\t%s\tret=%zu h=%016llx match=%d prefix=%zu trunc=%d first32=",
                cases[ci].name,an(others[oi]),dr,(unsigned long long)h,match,pre,(dr==DCAP));
            if(dr>0&&dr<=DCAP)hx(dec,dr);else printf("(none)");printf("\n");
        }
        free(src);free(enc);
    }
    printf("# XMULTI-B: multi-shaped ZLIB/LZFSE/LZ4/LZMA(256K alpha16) -> LZMESH\n");
    {
        /* Use alpha16 256K (compressible, multi for LZMESH) encoded with foreign codecs */
        size_t sn=262144;uint8_t*src=malloc(sn);uint8_t*enc=malloc(sn+300000);
        gen_alpha(src,sn,16,0x12345678u);
        compression_algorithm salgs[]={ALG_Z,ALG_F,ALG_4,ALG_M};
        for(size_t ai=0;ai<4;ai++){
            size_t en=compression_encode_buffer(enc,sn+300000,src,sn,NULL,salgs[ai]);
            if(!en){printf("XM-B\t%s\tENCFAIL\n",an(salgs[ai]));continue;}
            memset(dec,0xEE,DCAP);
            size_t dr=compression_decode_buffer(dec,DCAP,enc,en,NULL,ALG5);
            uint64_t h=(dr>0&&dr<=DCAP)?fnv(dec,dr<4096?dr:4096):0;
            size_t pre=0;int match=0;
            if(dr>0&&dr<=DCAP){if(dr==sn&&!memcmp(dec,src,sn))match=1;else{size_t cm=dr<sn?dr:sn;while(pre<cm&&dec[pre]==src[pre])pre++;}}
            printf("XM-B\tALPHA16-256K-via-%s\ten=%zu\tLZMESH_ret=%zu h=%016llx match=%d prefix=%zu first32=",
                an(salgs[ai]),en,dr,(unsigned long long)h,match,pre);
            if(dr>0&&dr<=DCAP)hx(dec,dr);else printf("(none)");printf("\n");
        }
        /* Also F1 shape via ZLIB/LZFSE -> LZMESH */
        size_t sn2=327680;uint8_t*src2=malloc(sn2);uint8_t*enc2=malloc(sn2+300000);
        gen_f1(src2,sn2);
        compression_algorithm s2[]={ALG_Z,ALG_F};
        for(size_t ai=0;ai<2;ai++){
            size_t en=compression_encode_buffer(enc2,sn2+300000,src2,sn2,NULL,s2[ai]);
            if(!en){printf("XM-B\tF1-via-%s\tENCFAIL\n",an(s2[ai]));continue;}
            memset(dec,0xEE,DCAP);
            size_t dr=compression_decode_buffer(dec,DCAP,enc2,en,NULL,ALG5);
            printf("XM-B\tF1-320K-via-%s\ten=%zu\tLZMESH_ret=%zu\n",an(s2[ai]),en,dr);
        }
        free(src);free(enc);free(src2);free(enc2);
    }
    free(dec);
}

static void forge_case(const char*label,uint8_t*src,size_t sn,uint8_t*enc,size_t en,uint32_t forged,int dstmode){
    /* dstmode 0 = large (2x+64K capped 8M), 1 = exact true size */
    uint8_t*mut=malloc(en);memcpy(mut,enc,en);
    uint32_t true_ds=r32(mut+1);uint8_t tag0=mut[0];
    w32(mut+1,forged);
    walk_t w0,w1;bwalk(enc,en,&w0);int wr=bwalk(mut,en,&w1);
    size_t dec_cap;
    if(dstmode==0){dec_cap=sn*2+65536;if(dec_cap<1024*1024)dec_cap=1024*1024;if(dec_cap>8*1024*1024)dec_cap=8*1024*1024;}
    else dec_cap=sn; /* exact */
    uint8_t*dec=malloc(dec_cap+64);memset(dec,0xEE,dec_cap+64);
    size_t dr=compression_decode_buffer(dec,dec_cap,mut,en,NULL,ALG5);
    size_t ncorr=0;
    if(dr>0&&dr<=dec_cap){size_t cm=dr<sn?dr:sn;while(ncorr<cm&&dec[ncorr]==src[ncorr])ncorr++;}
    /* also check tail correctness beyond first block? compare full vs expected truncated/joined */
    printf("FM\t%s\ttag0=%02x true=%u forged=%u delta=%lld dst=%s cap=%zu nb0=%d nb1=%d w1valid=%d wr=%d ret=%zu trunc=%d ncorr=%zu/%zu first32=",
        label,tag0,true_ds,forged,(long long)((int64_t)forged-(int64_t)true_ds),
        dstmode==0?"LARGE":"EXACT",dec_cap,w0.nb,w1.nb,w1.valid,wr,dr,(dr==dec_cap),ncorr,sn);
    if(dr>0&&dr<=dec_cap)hx(dec,dr);else printf("(none)");printf("\n");
    /* For multi minus cases with ret>0: check whether output equals src[0..ret) (prefix) or src with hole */
    if(dr>0&&dr<=dec_cap&&w0.nb>1){
        /* Is output exactly src prefix of length dr? */
        int is_prefix=(ncorr== (dr<sn?dr:sn));
        /* If forged < true, expected total if rest Shifted = sn - (true-forged)? Compare dr to that */
        long exp_total=(long)sn-((long)true_ds-(long)forged);
        printf("FM-X\t%s\tis_prefix=%d dr=%zu exp_total_if_first_trunc=%ld sn=%zu\n",label,is_prefix,dr,exp_total,sn);
        /* dump bytes around first-block boundary in output vs src */
        if(forged<true_ds&&dr>forged){
            size_t at=forged;
            printf("FM-BOUND\t%s\tout[%zu..%zu]=" ,label,at>8?at-8:0,at+8<dr?at+8:dr);
            for(size_t i=(at>8?at-8:0);i<(at+8<dr?at+8:dr);i++)printf("%02x%s",dec[i],(i+1==(at+8<dr?at+8:dr))?"":" ");
            printf(" src[%zu..%zu]=",at>8?at-8:0,at+8<sn?at+8:sn);
            for(size_t i=(at>8?at-8:0);i<(at+8<sn?at+8:sn);i++)printf("%02x%s",src[i],(i+1==(at+8<sn?at+8:sn))?"":" ");
            printf("\n");
        }
    }
    free(dec);free(mut);
}

static void forge_multi(void){
    printf("# FORGED-MULTI: first-block decoded_size on true multi-block streams\n");
    struct{const char*label;int kind;int alpha;size_t sn;} cases[]={
        {"M-COMP-ALPHA16-256K",0,16,262144},
        {"M-COMP-ALPHA32-256K",0,32,262144},
        {"M-COMP-ALPHA8-256K",0,8,262144},
        {"M-RAW-FIRST-F1-320K",1,0,327680},
        {"M-MIXED-256K",2,0,262144},
    };
    for(size_t ci=0;ci<sizeof(cases)/sizeof(cases[0]);ci++){
        size_t sn=cases[ci].sn;uint8_t*src=malloc(sn);uint8_t*enc=malloc(sn+300000);
        if(cases[ci].kind==0)gen_alpha(src,sn,cases[ci].alpha,0x12345678u);
        else if(cases[ci].kind==1)gen_f1(src,sn);
        else gen_mixed(src,sn);
        size_t en=compression_encode_buffer(enc,sn+300000,src,sn,NULL,ALG5);
        if(!en){printf("FM-SETUP\t%s\tENCFAIL\n",cases[ci].label);free(src);free(enc);continue;}
        walk_t w;bwalk(enc,en,&w);
        uint8_t*selfd=malloc(sn+64);size_t selfr=compression_decode_buffer(selfd,sn+64,enc,en,NULL,ALG5);
        int selfok=(selfr==sn&&!memcmp(selfd,src,sn));free(selfd);
        printf("FM-SETUP\t%s\tsn=%zu en=%zu nb=%d sum=%llu tag0=%02x ds0=%u self=%zu ok=%d\n",
            cases[ci].label,sn,en,w.nb,(unsigned long long)w.sum,w.nb?w.tags[0]:0xEE,w.nb?w.ds[0]:0,selfr,selfok);
        for(int b=0;b<w.nb&&b<14;b++)printf("FM-WALK\t%s\tblk%d tag=%02x ds=%u off=%zu len=%zu\n",cases[ci].label,b,w.tags[b],w.ds[b],w.off[b],w.len[b]);
        if(en<5||(enc[0]!=0&&enc[0]!=1)){free(src);free(enc);continue;}
        uint32_t t=r32(enc+1);
        uint32_t vals[]={t-2,t-1,t+1,t+2,t*2,0,0xFFFFFFFFu,0x7FFFFFFFu,0x80000000u};
        const char*vns[]={"minus2","minus1","plus1","plus2","x2","zero","max_u32","MAXSIZE","BIT31"};
        for(int i=0;i<9;i++){
            char lab[160];snprintf(lab,sizeof(lab),"%s-%s",cases[ci].label,vns[i]);
            forge_case(lab,src,sn,enc,en,vals[i],0); /* LARGE dst */
        }
        /* EXACT dst subset for boundary behavior: minus1,plus1 */
        {char lab[160];snprintf(lab,sizeof(lab),"%s-minus1-EXACTDST",cases[ci].label);forge_case(lab,src,sn,enc,en,t-1,1);}
        {char lab[160];snprintf(lab,sizeof(lab),"%s-plus1-EXACTDST",cases[ci].label);forge_case(lab,src,sn,enc,en,t+1,1);}
        free(src);free(enc);
    }
}

int main(int argc,char**argv){
    if(argc<2){fprintf(stderr,"usage: %s {xmulti|forgemulti}\n",argv[0]);return 2;}
    if(!strcmp(argv[1],"xmulti"))xmatrix_multi();
    else if(!strcmp(argv[1],"forgemulti"))forge_multi();
    else return 2;
    return 0;
}
