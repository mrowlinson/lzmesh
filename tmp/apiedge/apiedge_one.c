/* apiedge_one.c — single-case API edge probe for COMPRESSION_LZMESH family.
 * One process = one compression_* call (fork-per-case isolation by driver).
 * Prints text k=v lines to stdout. Optional outfile receives dst bytes.
 * Build: cc -O2 -o apiedge_one apiedge_one.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define ALG_E00 ((compression_algorithm)0xE00)
#define ALG_E01 ((compression_algorithm)0xE01)
#define ALG_E05 ((compression_algorithm)0xE05)
#define ALG_E09 ((compression_algorithm)0xE09)

static compression_algorithm parse_alg(const char *s) {
    if (!s) return ALG_E05;
    if (strcmp(s,"e00")==0||strcmp(s,"0xE00")==0||strcmp(s,"0xe00")==0) return ALG_E00;
    if (strcmp(s,"e01")==0||strcmp(s,"0xE01")==0||strcmp(s,"0xe01")==0) return ALG_E01;
    if (strcmp(s,"e05")==0||strcmp(s,"0xE05")==0||strcmp(s,"0xe05")==0) return ALG_E05;
    if (strcmp(s,"e09")==0||strcmp(s,"0xE09")==0||strcmp(s,"0xe09")==0) return ALG_E09;
    return ALG_E05;
}

/* deterministic input patterns */
static void fill_input_A(uint8_t *p, size_t n) { /* highly compressible run */
    memset(p, 'A', n);
}
static void fill_input_B(uint8_t *p, size_t n) { /* text-ish repeating */
    static const char *t = "The quick brown fox jumps over the lazy dog. ";
    size_t tl = strlen(t);
    for (size_t i=0;i<n;i++) p[i]=(uint8_t)t[i%tl];
}
static uint64_t xorshift64(uint64_t *s) {
    uint64_t x=*s;
    x^=x>>12; x^=x<<25; x^=x>>27;
    *s=x;
    return x*0x2545F4914F6CDD1DULL;
}
static void fill_input_R(uint8_t *p, size_t n, uint64_t seed) { /* deterministic pseudo-random */
    uint64_t s = seed ? seed : 0x243F6A8885A308D3ULL;
    for (size_t i=0;i<n;i++) { if((i%8)==0) xorshift64(&s); p[i]=(uint8_t)(s>>(8*(i%8))); }
}
static void fill_garbage(uint8_t *p, size_t n, uint64_t seed) {
    uint64_t s = seed ^ 0x9E3779B97F4A7C15ULL;
    if (s==0) s=0x12345;
    for (size_t i=0;i<n;i++) { if((i%8)==0) xorshift64(&s); p[i]=(uint8_t)(s>>(8*(i%8))); }
}

static uint64_t fnv1a(const uint8_t *p, size_t n) {
    uint64_t h=0xcbf29ce484222325ULL;
    for (size_t i=0;i<n;i++){ h^=p[i]; h*=0x100000001b3ULL; }
    return h;
}

/* read whole file */
static uint8_t *read_file(const char *path, size_t *out_n) {
    FILE *f=fopen(path,"rb");
    if(!f) return NULL;
    fseek(f,0,SEEK_END); long sz=ftell(f); fseek(f,0,SEEK_SET);
    if(sz<0){fclose(f);return NULL;}
    uint8_t *b=(uint8_t*)malloc(sz?sz:1);
    if(sz>0 && fread(b,1,sz,f)!=(size_t)sz){fclose(f);free(b);return NULL;}
    fclose(f); *out_n=(size_t)sz; return b;
}
static int write_file(const char *path, const uint8_t *p, size_t n) {
    FILE *f=fopen(path,"wb");
    if(!f) return -1;
    if(n>0 && fwrite(p,1,n,f)!=n){fclose(f);return -1;}
    fclose(f); return 0;
}

/* check dirty: any byte != 0xAA in [0,n) */
static int check_dirty(const uint8_t *p, size_t n, size_t *first_off) {
    for(size_t i=0;i<n;i++) if(p[i]!=(uint8_t)0xAA){ if(first_off)*first_off=i; return 1; }
    return 0;
}

static void print_hex_prefix(const uint8_t *p, size_t n, size_t maxb) {
    size_t m = n<maxb?n:maxb;
    for(size_t i=0;i<m;i++) printf("%02x%s",p[i],(i+1<m)?" ":"");
}

int main(int argc, char **argv) {
    if(argc<2){ fprintf(stderr,"usage: %s <case> [args...]\n",argv[0]); return 2; }
    const char *cs = argv[1];

    /* ---- scratch size queries (no crash risk) ---- */
    if(strcmp(cs,"scratch_sizes")==0){
        printf("CASE=scratch_sizes\n");
        printf("enc_e00=%zu\n",(size_t)compression_encode_scratch_buffer_size(ALG_E00));
        printf("enc_e01=%zu\n",(size_t)compression_encode_scratch_buffer_size(ALG_E01));
        printf("enc_e05=%zu\n",(size_t)compression_encode_scratch_buffer_size(ALG_E05));
        printf("enc_e09=%zu\n",(size_t)compression_encode_scratch_buffer_size(ALG_E09));
        printf("dec_e00=%zu\n",(size_t)compression_decode_scratch_buffer_size(ALG_E00));
        printf("dec_e01=%zu\n",(size_t)compression_decode_scratch_buffer_size(ALG_E01));
        printf("dec_e05=%zu\n",(size_t)compression_decode_scratch_buffer_size(ALG_E05));
        printf("dec_e09=%zu\n",(size_t)compression_decode_scratch_buffer_size(ALG_E09));
        return 0;
    }

    /* ---- encode baseline: INPUT_A 4096 x 'A' into 64K, NULL scratch ---- */
    if(strcmp(cs,"enc_baseline")==0){
        /* args: [pattern A|B|R] [srclen] [outfile] */
        const char *pat = argc>2?argv[2]:"A";
        size_t srclen = argc>3?(size_t)strtoul(argv[3],0,10):4096;
        const char *out = argc>4?argv[4]:NULL;
        uint8_t *src=(uint8_t*)malloc(srclen?srclen:1);
        size_t dstcap = 65536 + 1024;
        if(srclen>65536) dstcap = srclen + 1024;
        uint8_t *dst=(uint8_t*)malloc(dstcap);
        if(pat[0]=='B') fill_input_B(src,srclen);
        else if(pat[0]=='R') fill_input_R(src,srclen,0x1234);
        else fill_input_A(src,srclen);
        memset(dst,0xAA,dstcap);
        size_t r = compression_encode_buffer(dst,dstcap,src,srclen,NULL,ALG_E05);
        printf("CASE=enc_baseline pat=%s srclen=%zu\n",pat,srclen);
        printf("RET=%zu\n",r);
        if(r>0 && r<=dstcap){
            printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r));
            printf("HEX16="); print_hex_prefix(dst,r,16); printf("\n");
            if(out) { if(write_file(out,dst,r)!=0){printf("WRITE_ERR=1\n"); return 1;} printf("WROTE=%s\n",out); }
        } else {
            printf("HASH=0\n");
        }
        return 0;
    }

    /* ---- generic single encode with explicit dstsize, NULL scratch ---- */
    if(strcmp(cs,"enc_dstsize")==0){
        /* args: <dstsize> <pat> <srclen> [outfile] */
        if(argc<5){fprintf(stderr,"need dstsize pat srclen\n");return 2;}
        size_t dstsize=(size_t)strtoul(argv[2],0,10);
        const char *pat=argv[3];
        size_t srclen=(size_t)strtoul(argv[4],0,10);
        const char *out=argc>5?argv[5]:NULL;
        uint8_t *src=(uint8_t*)malloc(srclen?srclen:1);
        uint8_t *dst=(uint8_t*)malloc(dstsize?dstsize:1);
        if(pat[0]=='B') fill_input_B(src,srclen);
        else if(pat[0]=='R') fill_input_R(src,srclen,0x1234);
        else fill_input_A(src,srclen);
        if(dstsize) memset(dst,0xAA,dstsize);
        size_t r = compression_encode_buffer(dst,dstsize,src,srclen,NULL,ALG_E05);
        printf("CASE=enc_dstsize dstsize=%zu pat=%s srclen=%zu\n",dstsize,pat,srclen);
        printf("RET=%zu\n",r);
        if(dstsize>0 && r==0){
            size_t fo=0; int d=check_dirty(dst,dstsize,&fo);
            printf("DIRTY=%d\n",d);
            if(d) printf("DIRTY_OFF=%zu\n",fo);
        } else if(r>0){
            printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r));
            if(out) write_file(out,dst,r);
        } else {
            printf("DIRTY=0\n");
        }
        return 0;
    }

    if(strcmp(cs,"enc_dst_null")==0){
        /* args: <dstsize> <srclen> */
        size_t dstsize=argc>2?(size_t)strtoul(argv[2],0,10):65536;
        size_t srclen=argc>3?(size_t)strtoul(argv[3],0,10):4096;
        uint8_t *src=(uint8_t*)malloc(srclen?srclen:1);
        fill_input_A(src,srclen);
        size_t r = compression_encode_buffer(NULL,dstsize,src,srclen,NULL,ALG_E05);
        printf("CASE=enc_dst_null dstsize=%zu srclen=%zu\n",dstsize,srclen);
        printf("RET=%zu\n",r);
        return 0;
    }
    if(strcmp(cs,"enc_src_null")==0){
        /* args: <srclen> <dstsize> */
        size_t srclen=argc>2?(size_t)strtoul(argv[2],0,10):4096;
        size_t dstsize=argc>3?(size_t)strtoul(argv[3],0,10):65536;
        uint8_t *dst=(uint8_t*)malloc(dstsize?dstsize:1);
        if(dstsize) memset(dst,0xAA,dstsize);
        size_t r = compression_encode_buffer(dst,dstsize,NULL,srclen,NULL,ALG_E05);
        printf("CASE=enc_src_null srclen=%zu dstsize=%zu\n",srclen,dstsize);
        printf("RET=%zu\n",r);
        if(dstsize>0){
            size_t fo=0; int d=check_dirty(dst,dstsize,&fo);
            printf("DIRTY=%d\n",d);
            if(d) printf("DIRTY_OFF=%zu\n",fo);
        }
        return 0;
    }
    if(strcmp(cs,"enc_srcsize0")==0){
        /* args: <alg e00|e01|e05|e09> <srcmode null|valid> <dstsize> [outfile] */
        if(argc<4){fprintf(stderr,"need alg srcmode\n");return 2;}
        compression_algorithm a=parse_alg(argv[2]);
        const char *sm=argv[3];
        size_t dstsize=argc>4?(size_t)strtoul(argv[4],0,10):65536;
        const char *out=argc>5?argv[5]:NULL;
        uint8_t *dst=(uint8_t*)malloc(dstsize?dstsize:1);
        if(dstsize) memset(dst,0xAA,dstsize);
        uint8_t one=0x5A;
        const uint8_t *src = (strcmp(sm,"null")==0)?NULL:&one;
        size_t r = compression_encode_buffer(dst,dstsize,src,0,NULL,a);
        printf("CASE=enc_srcsize0 alg=%s srcmode=%s dstsize=%zu\n",argv[2],sm,dstsize);
        printf("RET=%zu\n",r);
        if(r>0){
            printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r));
            printf("HEX="); print_hex_prefix(dst,r,r<32?r:32); printf("\n");
            if(out) write_file(out,dst,r);
            if(dstsize>r){
                size_t fo=0; /* check tail untouched? */
                int taildirty=0;
                for(size_t i=r;i<dstsize;i++) if(dst[i]!=0xAA){taildirty=1;fo=i;break;}
                printf("TAILDIRTY=%d\n",taildirty);
                if(taildirty) printf("TAILDIRTY_OFF=%zu\n",fo);
            }
        } else if(dstsize>0){
            size_t fo=0; int d=check_dirty(dst,dstsize,&fo);
            printf("DIRTY=%d\n",d);
            if(d) printf("DIRTY_OFF=%zu\n",fo);
        }
        return 0;
    }
    if(strcmp(cs,"enc_dstsize0")==0){
        /* args: <dstmode null|valid> <srclen> */
        const char *dm=argc>2?argv[2]:"valid";
        size_t srclen=argc>3?(size_t)strtoul(argv[3],0,10):4096;
        uint8_t *src=(uint8_t*)malloc(srclen?srclen:1);
        fill_input_A(src,srclen);
        uint8_t one=0xAA;
        uint8_t *dst = (strcmp(dm,"null")==0)?NULL:&one;
        size_t r = compression_encode_buffer(dst,0,src,srclen,NULL,ALG_E05);
        printf("CASE=enc_dstsize0 dstmode=%s srclen=%zu\n",dm,srclen);
        printf("RET=%zu\n",r);
        return 0;
    }
    if(strcmp(cs,"enc_scratch")==0){
        /* args: <mode null|explicit> <pat> <srclen> [outfile] */
        if(argc<4){fprintf(stderr,"need mode pat srclen\n");return 2;}
        const char *m=argv[2]; const char *pat=argv[3];
        size_t srclen=argc>4?(size_t)strtoul(argv[4],0,10):4096;
        const char *out=argc>5?argv[5]:NULL;
        uint8_t *src=(uint8_t*)malloc(srclen?srclen:1);
        size_t dstcap=65536+1024; if(srclen>65536) dstcap=srclen+1024;
        uint8_t *dst=(uint8_t*)malloc(dstcap);
        if(pat[0]=='B') fill_input_B(src,srclen);
        else if(pat[0]=='R') fill_input_R(src,srclen,0x1234);
        else fill_input_A(src,srclen);
        memset(dst,0xAA,dstcap);
        void *scr=NULL;
        size_t scsz=0;
        if(strcmp(m,"explicit")==0){ scsz=compression_encode_scratch_buffer_size(ALG_E05); scr=malloc(scsz?scsz:1); memset(scr,0xCC,scsz); }
        size_t r = compression_encode_buffer(dst,dstcap,src,srclen,scr,ALG_E05);
        printf("CASE=enc_scratch mode=%s pat=%s srclen=%zu scsz=%zu\n",m,pat,srclen,scsz);
        printf("RET=%zu\n",r);
        if(r>0){ printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r)); if(out) write_file(out,dst,r); }
        return 0;
    }
    if(strcmp(cs,"enc_overlap")==0){
        /* args: <kind same|dst_plus1024|dst_plus1> <srclen> */
        const char *k=argc>2?argv[2]:"same";
        size_t srclen=argc>3?(size_t)strtoul(argv[3],0,10):4096;
        size_t bufsz = 131072 + srclen;
        uint8_t *buf=(uint8_t*)malloc(bufsz);
        memset(buf,0xAA,bufsz);
        fill_input_A(buf,srclen); /* src at buf[0..] */
        uint8_t *src=buf;
        uint8_t *dst=NULL; size_t dstsize=0;
        if(strcmp(k,"same")==0){ dst=buf; dstsize=bufsz; }
        else if(strcmp(k,"dst_plus1024")==0){ dst=buf+1024; dstsize=bufsz-1024; }
        else if(strcmp(k,"dst_plus1")==0){ dst=buf+1; dstsize=bufsz-1; }
        else if(strcmp(k,"src_plus1024")==0){ /* src offset, dst at 0 */ memmove(buf+1024,buf,srclen); memset(buf,0xAA,1024); src=buf+1024; dst=buf; dstsize=bufsz; }
        else { fprintf(stderr,"bad kind\n"); return 2; }
        /* snapshot src hash pre-call */
        uint64_t preh=fnv1a(src,srclen);
        size_t r = compression_encode_buffer(dst,dstsize,src,srclen,NULL,ALG_E05);
        printf("CASE=enc_overlap kind=%s srclen=%zu\n",k,srclen);
        printf("RET=%zu\n",r);
        printf("PREHASH=%016llx\n",(unsigned long long)preh);
        if(r>0 && r<=dstsize) printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r));
        return 0;
    }
    if(strcmp(cs,"enc_unaligned")==0){
        /* args: <kind src1|dst1|both1|src3dst7> <pat> <srclen> [outfile] */
        const char *k=argc>2?argv[2]:"both1";
        const char *pat=argc>3?argv[3]:"A";
        size_t srclen=argc>4?(size_t)strtoul(argv[4],0,10):4096;
        const char *out=argc>5?argv[5]:NULL;
        size_t pad=16;
        uint8_t *sbase=(uint8_t*)malloc(srclen+pad);
        size_t dstcap=65536+1024+pad; if(srclen>65536) dstcap=srclen+1024+pad;
        uint8_t *dbase=(uint8_t*)malloc(dstcap);
        uint8_t *src=sbase, *dst=dbase;
        if(strcmp(k,"src1")==0) src=sbase+1;
        else if(strcmp(k,"dst1")==0) dst=dbase+1;
        else if(strcmp(k,"both1")==0){src=sbase+1;dst=dbase+1;}
        else if(strcmp(k,"src3dst7")==0){src=sbase+3;dst=dbase+7;}
        else {fprintf(stderr,"bad kind\n");return 2;}
        if(pat[0]=='B') fill_input_B(src,srclen);
        else if(pat[0]=='R') fill_input_R(src,srclen,0x1234);
        else fill_input_A(src,srclen);
        memset(dst,0xAA,dstcap-(dst-dbase));
        size_t dstsize = dstcap-(dst-dbase);
        printf("CASE=enc_unaligned kind=%s srcmod16=%d dstmod16=%d\n",k,(int)((uintptr_t)src%16),(int)((uintptr_t)dst%16));
        size_t r = compression_encode_buffer(dst,dstsize,src,srclen,NULL,ALG_E05);
        printf("RET=%zu\n",r);
        if(r>0){ printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r)); if(out) write_file(out,dst,r); }
        return 0;
    }

    /* ---- decode cases: need blob file ---- */
    if(strcmp(cs,"dec_baseline")==0){
        /* args: <blobfile> <dstcap> [outfile] */
        if(argc<4){fprintf(stderr,"need blob dstcap\n");return 2;}
        size_t blen=0; uint8_t *blob=read_file(argv[2],&blen);
        if(!blob){printf("READ_ERR=1\n");return 1;}
        size_t dstcap=(size_t)strtoul(argv[3],0,10);
        const char *out=argc>4?argv[4]:NULL;
        uint8_t *dst=(uint8_t*)malloc(dstcap?dstcap:1);
        if(dstcap) memset(dst,0xAA,dstcap);
        size_t r = compression_decode_buffer(dst,dstcap,blob,blen,NULL,ALG_E05);
        printf("CASE=dec_baseline blob=%s blen=%zu dstcap=%zu\n",argv[2],blen,dstcap);
        printf("RET=%zu\n",r);
        if(r>0 && r<=dstcap){
            printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r));
            if(out) write_file(out,dst,r);
            if(r<dstcap){
                int td=0; size_t fo=0;
                for(size_t i=r;i<dstcap;i++) if(dst[i]!=0xAA){td=1;fo=i;break;}
                printf("TAILDIRTY=%d\n",td); if(td) printf("TAILDIRTY_OFF=%zu\n",fo);
            }
        } else if(dstcap>0 && r==0){
            size_t fo=0; int d=check_dirty(dst,dstcap,&fo);
            printf("DIRTY=%d\n",d); if(d) printf("DIRTY_OFF=%zu\n",fo);
        }
        return 0;
    }
    if(strcmp(cs,"dec_dstsize")==0){
        /* args: <blobfile> <dstsize> [outfile] */
        if(argc<4){fprintf(stderr,"need blob dstsize\n");return 2;}
        size_t blen=0; uint8_t *blob=read_file(argv[2],&blen);
        if(!blob){printf("READ_ERR=1\n");return 1;}
        size_t dstsize=(size_t)strtoul(argv[3],0,10);
        const char *out=argc>4?argv[4]:NULL;
        uint8_t *dst=(uint8_t*)malloc(dstsize?dstsize:1);
        if(dstsize) memset(dst,0xAA,dstsize);
        size_t r = compression_decode_buffer(dst,dstsize,blob,blen,NULL,ALG_E05);
        printf("CASE=dec_dstsize blen=%zu dstsize=%zu\n",blen,dstsize);
        printf("RET=%zu\n",r);
        if(r>0){
            printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r));
            if(out) write_file(out,dst,r);
            if(r<dstsize){
                int td=0; size_t fo=0;
                for(size_t i=r;i<dstsize;i++) if(dst[i]!=0xAA){td=1;fo=i;break;}
                printf("TAILDIRTY=%d\n",td); if(td) printf("TAILDIRTY_OFF=%zu\n",fo);
            }
            /* prefix check vs full decode? driver compares files */
        } else if(dstsize>0){
            size_t fo=0; int d=check_dirty(dst,dstsize,&fo);
            printf("DIRTY=%d\n",d); if(d) printf("DIRTY_OFF=%zu\n",fo);
        }
        return 0;
    }
    if(strcmp(cs,"dec_dst_null")==0){
        /* args: <blobfile> <dstsize> */
        if(argc<4){fprintf(stderr,"need blob dstsize\n");return 2;}
        size_t blen=0; uint8_t *blob=read_file(argv[2],&blen);
        if(!blob){printf("READ_ERR=1\n");return 1;}
        size_t dstsize=(size_t)strtoul(argv[3],0,10);
        size_t r = compression_decode_buffer(NULL,dstsize,blob,blen,NULL,ALG_E05);
        printf("CASE=dec_dst_null blen=%zu dstsize=%zu\n",blen,dstsize);
        printf("RET=%zu\n",r);
        return 0;
    }
    if(strcmp(cs,"dec_src_null")==0){
        /* args: <fake_srclen> <dstsize> */
        size_t fsrclen=argc>2?(size_t)strtoul(argv[2],0,10):100;
        size_t dstsize=argc>3?(size_t)strtoul(argv[3],0,10):65536;
        uint8_t *dst=(uint8_t*)malloc(dstsize?dstsize:1);
        if(dstsize) memset(dst,0xAA,dstsize);
        size_t r = compression_decode_buffer(dst,dstsize,NULL,fsrclen,NULL,ALG_E05);
        printf("CASE=dec_src_null fsrclen=%zu dstsize=%zu\n",fsrclen,dstsize);
        printf("RET=%zu\n",r);
        if(dstsize>0){
            size_t fo=0; int d=check_dirty(dst,dstsize,&fo);
            printf("DIRTY=%d\n",d); if(d) printf("DIRTY_OFF=%zu\n",fo);
        }
        return 0;
    }
    if(strcmp(cs,"dec_srcsize0")==0){
        /* args: <alg> <srcmode null|valid> <dstsize> */
        if(argc<4){fprintf(stderr,"need alg srcmode\n");return 2;}
        compression_algorithm a=parse_alg(argv[2]);
        const char *sm=argv[3];
        size_t dstsize=argc>4?(size_t)strtoul(argv[4],0,10):65536;
        uint8_t *dst=(uint8_t*)malloc(dstsize?dstsize:1);
        if(dstsize) memset(dst,0xAA,dstsize);
        uint8_t one=0xFF; /* note: 0xFF is END marker; with len 0 should not be read */
        const uint8_t *src=(strcmp(sm,"null")==0)?NULL:&one;
        size_t r = compression_decode_buffer(dst,dstsize,src,0,NULL,a);
        printf("CASE=dec_srcsize0 alg=%s srcmode=%s dstsize=%zu\n",argv[2],sm,dstsize);
        printf("RET=%zu\n",r);
        if(dstsize>0){
            size_t fo=0; int d=check_dirty(dst,dstsize,&fo);
            printf("DIRTY=%d\n",d); if(d) printf("DIRTY_OFF=%zu\n",fo);
        }
        return 0;
    }
    if(strcmp(cs,"dec_dstsize0")==0){
        /* args: <blobfile> <dstmode null|valid> */
        if(argc<4){fprintf(stderr,"need blob dstmode\n");return 2;}
        size_t blen=0; uint8_t *blob=read_file(argv[2],&blen);
        if(!blob){printf("READ_ERR=1\n");return 1;}
        const char *dm=argv[3];
        uint8_t one=0xAA;
        uint8_t *dst=(strcmp(dm,"null")==0)?NULL:&one;
        size_t r = compression_decode_buffer(dst,0,blob,blen,NULL,ALG_E05);
        printf("CASE=dec_dstsize0 dstmode=%s blen=%zu\n",dm,blen);
        printf("RET=%zu\n",r);
        return 0;
    }
    if(strcmp(cs,"dec_scratch")==0){
        /* args: <blobfile> <mode null|explicit> <dstcap> [outfile] */
        if(argc<5){fprintf(stderr,"need blob mode dstcap\n");return 2;}
        size_t blen=0; uint8_t *blob=read_file(argv[2],&blen);
        if(!blob){printf("READ_ERR=1\n");return 1;}
        const char *m=argv[3];
        size_t dstcap=(size_t)strtoul(argv[4],0,10);
        const char *out=argc>5?argv[5]:NULL;
        uint8_t *dst=(uint8_t*)malloc(dstcap?dstcap:1);
        if(dstcap) memset(dst,0xAA,dstcap);
        void *scr=NULL; size_t scsz=0;
        if(strcmp(m,"explicit")==0){ scsz=compression_decode_scratch_buffer_size(ALG_E05); scr=malloc(scsz?scsz:1); memset(scr,0xCC,scsz); }
        size_t r = compression_decode_buffer(dst,dstcap,blob,blen,scr,ALG_E05);
        printf("CASE=dec_scratch mode=%s blen=%zu dstcap=%zu scsz=%zu\n",m,blen,dstcap,scsz);
        printf("RET=%zu\n",r);
        if(r>0){ printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r)); if(out) write_file(out,dst,r); }
        return 0;
    }
    if(strcmp(cs,"dec_overlap")==0){
        /* args: <blobfile> <kind same|dst_plus1> */
        if(argc<4){fprintf(stderr,"need blob kind\n");return 2;}
        size_t blen=0; uint8_t *blob=read_file(argv[2],&blen);
        if(!blob){printf("READ_ERR=1\n");return 1;}
        const char *k=argv[3];
        size_t bufsz=131072+blen;
        uint8_t *buf=(uint8_t*)malloc(bufsz);
        memset(buf,0xAA,bufsz);
        memcpy(buf,blob,blen);
        free(blob);
        uint8_t *src=buf; uint8_t *dst=NULL; size_t dstsize=0;
        if(strcmp(k,"same")==0){ dst=buf; dstsize=bufsz; }
        else if(strcmp(k,"dst_plus1")==0){ dst=buf+1; dstsize=bufsz-1; }
        else {fprintf(stderr,"bad kind\n");return 2;}
        size_t r = compression_decode_buffer(dst,dstsize,src,blen,NULL,ALG_E05);
        printf("CASE=dec_overlap kind=%s blen=%zu\n",k,blen);
        printf("RET=%zu\n",r);
        if(r>0 && r<=dstsize) printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r));
        return 0;
    }
    if(strcmp(cs,"dec_unaligned")==0){
        /* args: <blobfile> <kind src1|dst1|both1> <dstcap> [outfile] */
        if(argc<5){fprintf(stderr,"need blob kind dstcap\n");return 2;}
        size_t blen=0; uint8_t *blob0=read_file(argv[2],&blen);
        if(!blob0){printf("READ_ERR=1\n");return 1;}
        const char *k=argv[3];
        size_t dstcap=(size_t)strtoul(argv[4],0,10);
        const char *out=argc>5?argv[5]:NULL;
        size_t pad=16;
        uint8_t *sbase=(uint8_t*)malloc(blen+pad);
        uint8_t *dbase=(uint8_t*)malloc(dstcap+pad);
        uint8_t *src=sbase, *dst=dbase;
        if(strcmp(k,"src1")==0) src=sbase+1;
        else if(strcmp(k,"dst1")==0) dst=dbase+1;
        else if(strcmp(k,"both1")==0){src=sbase+1;dst=dbase+1;}
        else {fprintf(stderr,"bad kind\n");return 2;}
        memcpy(src,blob0,blen); free(blob0);
        memset(dst,0xAA,dstcap);
        /* adjust dstcap for offset? keep same logical cap */
        printf("CASE=dec_unaligned kind=%s srcmod16=%d dstmod16=%d\n",k,(int)((uintptr_t)src%16),(int)((uintptr_t)dst%16));
        size_t r = compression_decode_buffer(dst,dstcap,src,blen,NULL,ALG_E05);
        printf("RET=%zu\n",r);
        if(r>0){ printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r)); if(out) write_file(out,dst,r); }
        return 0;
    }
    if(strcmp(cs,"dec_garbage")==0){
        /* args: <index> <dstcap> */
        if(argc<4){fprintf(stderr,"need idx dstcap\n");return 2;}
        long idx=strtol(argv[2],0,10);
        size_t dstcap=(size_t)strtoul(argv[3],0,10);
        /* deterministic size 1..512 + a few edge sizes */
        uint64_t s=(uint64_t)(idx+1)*0x9E3779B97F4A7C15ULL;
        size_t blen;
        if(idx<90){ xorshift64(&s); blen=(size_t)(s%512)+1; }
        else { /* last 10: edge sizes */ static const size_t es[10]={0,1,2,5,9,10,64,1024,4096,65536}; blen=es[idx-90]; }
        uint8_t *blob=(uint8_t*)malloc(blen?blen:1);
        fill_garbage(blob,blen,(uint64_t)idx*0xD1B54A32D192ED03ULL+0xABCDEF);
        /* sprinkle valid-looking tags into some blobs to exercise parser */
        if(blen>0 && (idx%7==0)) blob[0]=0x00;
        if(blen>0 && (idx%7==1)) blob[0]=0x01;
        if(blen>0 && (idx%7==2)) blob[0]=0xFF;
        uint8_t *dst=(uint8_t*)malloc(dstcap?dstcap:1);
        if(dstcap) memset(dst,0xAA,dstcap);
        uint64_t bh=blen?fnv1a(blob,blen):0;
        size_t r = compression_decode_buffer(dst,dstcap,blen?blob:NULL,blen,NULL,ALG_E05);
        printf("CASE=dec_garbage idx=%ld blen=%zu dstcap=%zu\n",idx,blen,dstcap);
        printf("BLOBHASH=%016llx\n",(unsigned long long)bh);
        printf("RET=%zu\n",r);
        if(r>0 && r<=dstcap) printf("OUTHASH=%016llx\n",(unsigned long long)fnv1a(dst,r));
        else if(dstcap>0){
            size_t fo=0; int d=check_dirty(dst,dstcap,&fo);
            printf("DIRTY=%d\n",d); if(d) printf("DIRTY_OFF=%zu\n",fo);
        }
        return 0;
    }
    if(strcmp(cs,"dec_selector")==0){
        /* args: <blobfile> <alg> <dstcap> — does decode selector matter? */
        if(argc<5){fprintf(stderr,"need blob alg dstcap\n");return 2;}
        size_t blen=0; uint8_t *blob=read_file(argv[2],&blen);
        if(!blob){printf("READ_ERR=1\n");return 1;}
        compression_algorithm a=parse_alg(argv[3]);
        size_t dstcap=(size_t)strtoul(argv[4],0,10);
        uint8_t *dst=(uint8_t*)malloc(dstcap?dstcap:1);
        if(dstcap) memset(dst,0xAA,dstcap);
        size_t r = compression_decode_buffer(dst,dstcap,blob,blen,NULL,a);
        printf("CASE=dec_selector alg=%s blen=%zu dstcap=%zu\n",argv[3],blen,dstcap);
        printf("RET=%zu\n",r);
        if(r>0) printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r));
        return 0;
    }
    if(strcmp(cs,"enc_selector")==0){
        /* args: <alg> <pat> <srclen> [outfile] — ratio ordering check helper */
        if(argc<4){fprintf(stderr,"need alg pat srclen\n");return 2;}
        compression_algorithm a=parse_alg(argv[2]);
        const char *pat=argv[3];
        size_t srclen=argc>4?(size_t)strtoul(argv[4],0,10):4096;
        const char *out=argc>5?argv[5]:NULL;
        uint8_t *src=(uint8_t*)malloc(srclen?srclen:1);
        size_t dstcap=65536+1024; if(srclen>65536) dstcap=srclen+1024;
        uint8_t *dst=(uint8_t*)malloc(dstcap);
        if(pat[0]=='B') fill_input_B(src,srclen);
        else if(pat[0]=='R') fill_input_R(src,srclen,0x1234);
        else fill_input_A(src,srclen);
        memset(dst,0xAA,dstcap);
        size_t r = compression_encode_buffer(dst,dstcap,src,srclen,NULL,a);
        printf("CASE=enc_selector alg=%s pat=%s srclen=%zu\n",argv[2],pat,srclen);
        printf("RET=%zu\n",r);
        if(r>0){ printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r)); if(out) write_file(out,dst,r); }
        return 0;
    }

    fprintf(stderr,"unknown case %s\n",cs);
    return 2;
}
