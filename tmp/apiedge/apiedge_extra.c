/* apiedge_extra.c — supplementary probes (one process = one API call where it matters).
 * For prefix comparisons we read golden files from disk (no extra API call).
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
static compression_algorithm parse_alg(const char *s){
    if(strcmp(s,"e00")==0) return ALG_E00;
    if(strcmp(s,"e01")==0) return ALG_E01;
    if(strcmp(s,"e05")==0) return ALG_E05;
    if(strcmp(s,"e09")==0) return ALG_E09;
    return ALG_E05;
}
static uint64_t fnv1a(const uint8_t*p,size_t n){uint64_t h=0xcbf29ce484222325ULL;for(size_t i=0;i<n;i++){h^=p[i];h*=0x100000001b3ULL;}return h;}
static uint8_t* read_file(const char*path,size_t*out_n){
    FILE*f=fopen(path,"rb"); if(!f) return NULL;
    fseek(f,0,SEEK_END); long sz=ftell(f); fseek(f,0,SEEK_SET);
    if(sz<0){fclose(f);return NULL;}
    uint8_t*b=malloc(sz?sz:1);
    if(sz>0&&fread(b,1,sz,f)!=(size_t)sz){fclose(f);free(b);return NULL;}
    fclose(f);*out_n=sz;return b;
}
static int write_file(const char*path,const uint8_t*p,size_t n){
    FILE*f=fopen(path,"wb"); if(!f) return -1;
    if(n>0&&fwrite(p,1,n,f)!=n){fclose(f);return -1;}
    fclose(f);return 0;
}
int main(int argc,char**argv){
    if(argc<2){fprintf(stderr,"usage\n");return 2;}
    const char*cs=argv[1];
    if(strcmp(cs,"enc_partial")==0){
        /* args: <dstsize> <golden_enc_file> [dumpfile] ; src = 'A'*4096 */
        if(argc<4){fprintf(stderr,"need dstsize golden\n");return 2;}
        size_t dstsize=(size_t)strtoul(argv[2],0,10);
        size_t glen=0; uint8_t*gold=read_file(argv[3],&glen);
        if(!gold){printf("GOLD_READ_ERR=1\n");return 1;}
        const char*dump=argc>4?argv[4]:NULL;
        size_t srclen=4096;
        uint8_t*src=malloc(srclen); memset(src,'A',srclen);
        uint8_t*dst=malloc(dstsize?dstsize:1);
        if(dstsize) memset(dst,0xAA,dstsize);
        size_t r=compression_encode_buffer(dst,dstsize,src,srclen,NULL,ALG_E05);
        printf("CASE=enc_partial dstsize=%zu golden=%zu\n",dstsize,glen);
        printf("RET=%zu\n",r);
        if(dstsize>0){
            size_t fo=0; int dirty=0;
            for(size_t i=0;i<dstsize;i++) if(dst[i]!=0xAA){dirty=1;fo=i;break;}
            printf("DIRTY=%d\n",dirty);
            if(dirty) printf("DIRTY_OFF=%zu DIRTY_BYTE=%02x\n",fo,dst[fo]);
            /* prefix check: is dst[0..dstsize) == gold[0..dstsize)? */
            if(dstsize<=glen){
                int ispre=(memcmp(dst,gold,dstsize)==0);
                printf("IS_PREFIX_OF_GOLDEN=%d\n",ispre);
                if(!ispre && dirty){
                    /* find first mismatch vs golden */
                    for(size_t i=0;i<dstsize;i++) if(dst[i]!=gold[i]){printf("FIRST_MISMATCH_OFF=%zu got=%02x want=%02x\n",i,dst[i],gold[i]);break;}
                }
            } else {
                printf("IS_PREFIX_OF_GOLDEN=NA_dst_gt_gold\n");
            }
            /* count non-AA bytes */
            size_t ndirty=0; for(size_t i=0;i<dstsize;i++) if(dst[i]!=0xAA) ndirty++;
            printf("NDIRTY=%zu\n",ndirty);
            if(dump) write_file(dump,dst,dstsize);
            printf("DUMP_HASH=%016llx\n",(unsigned long long)fnv1a(dst,dstsize));
        }
        return 0;
    }
    if(strcmp(cs,"enc_tail")==0){
        /* args: <dstsize> ; src A 4096 ; check tail beyond RET untouched */
        if(argc<3){fprintf(stderr,"need dstsize\n");return 2;}
        size_t dstsize=(size_t)strtoul(argv[2],0,10);
        size_t srclen=4096;
        uint8_t*src=malloc(srclen); memset(src,'A',srclen);
        uint8_t*dst=malloc(dstsize); memset(dst,0xAA,dstsize);
        size_t r=compression_encode_buffer(dst,dstsize,src,srclen,NULL,ALG_E05);
        printf("CASE=enc_tail dstsize=%zu\n",dstsize);
        printf("RET=%zu\n",r);
        if(r>0 && r<=dstsize){
            printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r));
            int td=0; size_t fo=0;
            for(size_t i=r;i<dstsize;i++) if(dst[i]!=0xAA){td=1;fo=i;break;}
            printf("TAILDIRTY=%d\n",td); if(td) printf("TAILDIRTY_OFF=%zu\n",fo);
        }
        return 0;
    }
    if(strcmp(cs,"enc_overlap_file")==0){
        /* args: <kind> <outfile> */
        const char*k=argc>2?argv[2]:"same";
        const char*out=argc>3?argv[3]:NULL;
        size_t srclen=4096; size_t bufsz=131072+srclen;
        uint8_t*buf=malloc(bufsz); memset(buf,0xAA,bufsz);
        memset(buf,'A',srclen);
        uint8_t*src=buf,*dst=NULL; size_t dstsize=0;
        if(strcmp(k,"same")==0){dst=buf;dstsize=bufsz;}
        else if(strcmp(k,"dst_plus1024")==0){dst=buf+1024;dstsize=bufsz-1024;}
        else if(strcmp(k,"dst_plus1")==0){dst=buf+1;dstsize=bufsz-1;}
        else return 2;
        size_t r=compression_encode_buffer(dst,dstsize,src,srclen,NULL,ALG_E05);
        printf("CASE=enc_overlap_file kind=%s\n",k);
        printf("RET=%zu\n",r);
        if(r>0){printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r)); if(out) write_file(out,dst,r);}
        return 0;
    }
    if(strcmp(cs,"dec_prefix")==0){
        /* args: <blob> <full_dec_file> <dstsize> */
        if(argc<5){fprintf(stderr,"need blob full dstsize\n");return 2;}
        size_t blen=0; uint8_t*blob=read_file(argv[2],&blen); if(!blob){printf("READ_ERR=1\n");return 1;}
        size_t flen=0; uint8_t*full=read_file(argv[3],&flen); if(!full){printf("FULL_READ_ERR=1\n");return 1;}
        size_t dstsize=(size_t)strtoul(argv[4],0,10);
        uint8_t*dst=malloc(dstsize?dstsize:1); if(dstsize) memset(dst,0xAA,dstsize);
        size_t r=compression_decode_buffer(dst,dstsize,blob,blen,NULL,ALG_E05);
        printf("CASE=dec_prefix dstsize=%zu blen=%zu flen=%zu\n",dstsize,blen,flen);
        printf("RET=%zu\n",r);
        if(r>0){
            printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r));
            size_t cmpn=r<flen?r:flen;
            int ispre=(r<=flen && memcmp(dst,full,r)==0);
            printf("IS_PREFIX=%d\n",ispre);
            if(!ispre){for(size_t i=0;i<cmpn;i++) if(dst[i]!=full[i]){printf("FIRST_MISMATCH=%zu got=%02x want=%02x\n",i,dst[i],full[i]);break;}}
        }
        return 0;
    }
    if(strcmp(cs,"enc_sel_big")==0){
        /* args: <alg> <pat> <srclen> */
        if(argc<5){fprintf(stderr,"need alg pat srclen\n");return 2;}
        compression_algorithm a=parse_alg(argv[2]);
        const char*pat=argv[3]; size_t srclen=(size_t)strtoul(argv[4],0,10);
        uint8_t*src=malloc(srclen);
        if(pat[0]=='B'){static const char*t="The quick brown fox jumps over the lazy dog. ";size_t tl=strlen(t);for(size_t i=0;i<srclen;i++)src[i]=t[i%tl];}
        else if(pat[0]=='R'){uint64_t s=0x1234;for(size_t i=0;i<srclen;i++){if(i%8==0){uint64_t x=s;x^=x>>12;x^=x<<25;x^=x>>27;s=x;x*=0x2545F4914F6CDD1DULL;s=x;}src[i]=(s>>(8*(i%8)));}}
        else memset(src,'A',srclen);
        size_t dstcap=srclen+1024+65536;
        uint8_t*dst=malloc(dstcap); memset(dst,0xAA,dstcap);
        size_t r=compression_encode_buffer(dst,dstcap,src,srclen,NULL,a);
        printf("CASE=enc_sel_big alg=%s pat=%s srclen=%zu\n",argv[2],pat,srclen);
        printf("RET=%zu\n",r);
        if(r>0) printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r));
        return 0;
    }
    if(strcmp(cs,"dec_garbage_smalldst")==0){
        /* args: <idx> <dstcap> — same generator as apiedge_one dec_garbage */
        if(argc<4){fprintf(stderr,"need idx dstcap\n");return 2;}
        long idx=strtol(argv[2],0,10);
        size_t dstcap=(size_t)strtoul(argv[3],0,10);
        uint64_t s=(uint64_t)(idx+1)*0x9E3779B97F4A7C15ULL;
        /* xorshift once for size — must match apiedge_one exactly: s=x (pre-multiply) */
        {uint64_t x=s;x^=x>>12;x^=x<<25;x^=x>>27;s=x;}
        size_t blen=(size_t)(s%512)+1;
        uint8_t*blob=malloc(blen);
        uint64_t g=((uint64_t)idx*0xD1B54A32D192ED03ULL+0xABCDEF) ^ 0x9E3779B97F4A7C15ULL;
        if(g==0)g=0x12345;
        for(size_t i=0;i<blen;i++){if(i%8==0){uint64_t x=g;x^=x>>12;x^=x<<25;x^=x>>27;g=x;}blob[i]=(uint8_t)(g>>(8*(i%8)));}
        if(blen>0&&(idx%7==0))blob[0]=0x00;
        if(blen>0&&(idx%7==1))blob[0]=0x01;
        if(blen>0&&(idx%7==2))blob[0]=0xFF;
        uint8_t*dst=malloc(dstcap?dstcap:1); if(dstcap)memset(dst,0xAA,dstcap);
        size_t r=compression_decode_buffer(dst,dstcap,blob,blen,NULL,ALG_E05);
        printf("CASE=dec_garbage_smalldst idx=%ld blen=%zu dstcap=%zu\n",idx,blen,dstcap);
        printf("RET=%zu\n",r);
        if(dstcap>0&&r==0){size_t fo=0;int d=0;for(size_t i=0;i<dstcap;i++)if(dst[i]!=0xAA){d=1;fo=i;break;}printf("DIRTY=%d\n",d);if(d)printf("DIRTY_OFF=%zu\n",fo);}
        if(r>0)printf("HASH=%016llx\n",(unsigned long long)fnv1a(dst,r));
        return 0;
    }
    fprintf(stderr,"unknown %s\n",cs); return 2;
}
