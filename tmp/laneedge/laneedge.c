/* laneedge.c — lane-index extremes probe (own harness, live host codec)
 * location: LZMESH-cleanroom/tmp/laneedge/ ONLY
 * provenance: clean-room black-box vs Apple libcompression; framing per
 *   02-format-spec S2 (allowed lines 1-1001) + S3.3 hypotheses under test.
 * build: clang -g -O2 -o laneedge laneedge.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint64_t rng_state = 0x123456789abcdefULL;
static uint64_t xrand64(void) {
    uint64_t x = rng_state;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    rng_state = x;
    return x * 0x2545F4914F6CDD1DULL;
}
static void rng_seed(uint64_t s){ rng_state = s ? s : 0x123456789abcdefULL; }

static inline uint16_t rd16(const uint8_t *p){ return (uint16_t)(p[0] | (p[1]<<8)); }
static inline uint32_t rd32(const uint8_t *p){ return (uint32_t)(p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24)); }

/* floor(log2(v)) for v>=1 */
static int floor_log2_u32(uint32_t v){
    int r=0; while(v>>=1) r++; return r;
}

/* generate input. kind:
 * 0=zeros 1=runA 2=period:P 3=alpha:A 4=textword 5=match:L:D 6=altern2
 * params in gen_a, gen_b. returns malloc'd buf (caller frees), len=n
 */
static uint8_t *gen_input(int kind, size_t n, int gen_a, int gen_b, uint64_t seed){
    uint8_t *b = (uint8_t*)malloc(n?n:1);
    if(!b) return NULL;
    rng_seed(seed);
    size_t i;
    switch(kind){
    case 0: memset(b,0,n); break;
    case 1: memset(b,'A',n); break;
    case 2: { int p = gen_a>0?gen_a:16; for(i=0;i<n;i++) b[i]=(uint8_t)('A'+(i%(size_t)p)); break; }
    case 3: { int a = gen_a>0?gen_a:256; if(a>256)a=256;
        for(i=0;i<n;i++) b[i]=(uint8_t)(xrand64()% (uint64_t)a); break; }
    case 4: { /* pseudo-english: word list repeated with variation */
        const char *words[]={"the ","quick ","brown ","fox ","jumps ","over ","lazy ","dog ","lorem ","ipsum ","dolor ","sit ","amet ","pack ","my ","box ","with ","five ","dozen ","liquor ","jugs ",""};
        int nw=sizeof(words)/sizeof(words[0]);
        size_t o=0; while(o<n){ const char *w=words[xrand64()% (uint64_t)nw];
            while(*w && o<n) b[o++]=(uint8_t)*w++; }
        break; }
    case 5: { /* base random alpha + planted matches of len gen_a at dist gen_b */
        int L = gen_a>0?gen_a:64, D = gen_b>0?gen_b:1024;
        for(i=0;i<n;i++) b[i]=(uint8_t)(xrand64()%256);
        for(i=(size_t)D;i+ (size_t)L<=n;i+= (size_t)L+7) memcpy(b+i,b+i-(size_t)D,(size_t)L);
        break; }
    case 6: for(i=0;i<n;i++) b[i]=(uint8_t)((i&1)?'B':'A'); break;
    case 7: { /* low-entropy: 90% 'A', 10% random */
        for(i=0;i<n;i++) b[i]=(xrand64()%10==0)?(uint8_t)(xrand64()%256):(uint8_t)'A'; break; }
    case 8: { /* ascending bytes mod 256 */
        for(i=0;i<n;i++) b[i]=(uint8_t)(i&0xFF); break; }
    default: memset(b,0x5A,n); break;
    }
    return b;
}

/* Walk result per block */
typedef struct {
    int idx; int tag;
    uint32_t decoded;
    uint16_t b_off, f_off;
    size_t blk_len;
    /* footer */
    uint16_t flags, tc, lc, litc, dc;
    int m_lit, m_tok, m_len, m_dist;
    /* bitstream */
    size_t region, index_size, payload;
    int index_bits; /* -1 if empty region */
    uint32_t lane_len[7];
    uint32_t lane_start[8];
    uint32_t lane7_len, max_lane;
    int exp_ib; /* S3.3.e expected */
} BlkInfo;

/* bit-extract 7 fields LSB-first from index bytes at idx_base (index_size bytes).
 * returns 0 ok. Uses 64-bit accumulator to avoid overread. */
static void extract_lanes(const uint8_t *idx_base, size_t index_size, int ib,
                          uint32_t out[7]){
    for(int i=0;i<7;i++){
        uint64_t bit = (uint64_t)i*(uint64_t)ib;
        size_t byte = (size_t)(bit/8);
        int shift = (int)(bit%8);
        uint64_t acc=0;
        /* load up to 5 bytes safely (ib<=31, shift<8 => need <=5 bytes) */
        for(int k=0;k<5;k++){
            uint64_t v=0;
            if(byte+k < index_size) v = idx_base[byte+k];
            acc |= v << (8*k);
        }
        acc >>= shift;
        uint64_t mask = (ib>=64)?~0ULL:((ib==0)?0:(((1ULL<<ib)-1)));
        /* ib up to 31 fits */
        if(ib==32) mask=0xFFFFFFFFULL;
        out[i]=(uint32_t)(acc & mask);
    }
}

/* walk stream. fills infos (malloc), returns block count or -1 on walk fail.
 * sets *sum_dec, *term_ok.
 */
static int walk_stream(const uint8_t *enc, size_t enc_len, BlkInfo **out_infos,
                       uint64_t *sum_dec, int *term_ok, size_t *term_pos){
    size_t cap=16, nb=0;
    BlkInfo *infos=(BlkInfo*)malloc(cap*sizeof(BlkInfo));
    if(!infos) return -1;
    size_t pos=0; uint64_t sum=0; int tok=0; size_t tpos=0;
    int bi=0;
    while(1){
        if(pos>=enc_len) break; /* truncated: no terminator */
        uint8_t tag=enc[pos];
        if(tag==0xFF){ tok=1; tpos=pos; pos+=1; break; }
        else if(tag==0x00){
            if(pos+5>enc_len) { free(infos); return -1; }
            uint32_t ds=rd32(enc+pos+1);
            if(nb>=cap){cap*=2; infos=realloc(infos,cap*sizeof(BlkInfo));}
            BlkInfo *b=&infos[nb++]; memset(b,0,sizeof(*b));
            b->idx=bi++; b->tag=0; b->decoded=ds; b->blk_len=5+(size_t)ds;
            sum+=ds; pos+=5+(size_t)ds;
            /* raw has no further fields */
            b->index_bits=-2; /* n/a */
        } else if(tag==0x01){
            if(pos+9>enc_len){ free(infos); return -1; }
            uint32_t ds=rd32(enc+pos+1);
            uint16_t bo=rd16(enc+pos+5), fo=rd16(enc+pos+7);
            size_t bl=(size_t)fo+10;
            if(nb>=cap){cap*=2; infos=realloc(infos,cap*sizeof(BlkInfo));}
            BlkInfo *b=&infos[nb++]; memset(b,0,sizeof(*b));
            b->idx=bi++; b->tag=1; b->decoded=ds; b->b_off=bo; b->f_off=fo; b->blk_len=bl;
            sum+=ds;
            /* footer if present */
            if(pos+fo+10<=enc_len){
                const uint8_t *f=enc+pos+fo;
                b->flags=rd16(f); b->tc=rd16(f+2); b->lc=rd16(f+4);
                b->litc=rd16(f+6); b->dc=rd16(f+8);
                b->m_lit=b->flags&7; b->m_tok=(b->flags>>3)&7;
                b->m_len=(b->flags>>6)&7; b->m_dist=(b->flags>>9)&7;
            }
            /* bitstream */
            if(fo>=bo){
                b->region=(size_t)fo-(size_t)bo;
                if(b->region==0){ b->index_bits=-1; }
                else {
                    uint8_t last=enc[pos+fo-1];
                    int ib=last>>3;
                    b->index_bits=ib;
                    size_t isz=(size_t)((7*(size_t)ib+12)/8);
                    if(isz<4) isz=4;
                    b->index_size=isz;
                    if(b->region>isz){
                        b->payload=b->region-isz;
                        const uint8_t *idx=enc+pos+bo+b->payload;
                        if(ib>=0&&ib<=31) extract_lanes(idx,isz,ib,b->lane_len);
                        b->lane_start[0]=0;
                        for(int i=0;i<7;i++) b->lane_start[i+1]=b->lane_start[i]+b->lane_len[i];
                        /* lane7 len = payload - start7 (may underflow if starts>payload) */
                        uint32_t s7=b->lane_start[7];
                        b->lane7_len = (s7<=b->payload)?(uint32_t)(b->payload-s7):0;
                        uint32_t mx=b->lane7_len;
                        for(int i=0;i<7;i++) if(b->lane_len[i]>mx) mx=b->lane_len[i];
                        b->max_lane=mx;
                        b->exp_ib = (mx==0)?-1:(floor_log2_u32(mx)+1);
                    } else {
                        b->payload=0; b->exp_ib=-1;
                    }
                }
            }
            pos+=bl;
        } else { free(infos); return -1; }
    }
    *out_infos=infos; *sum_dec=sum; *term_ok=tok; *term_pos=tpos;
    /* check terminator lands on final byte */
    return (int)nb;
}

static void print_blk(const BlkInfo *b){
    if(b->tag==0){ printf("  blk%d RAW dec=%u len=%zu\n",b->idx,b->decoded,b->blk_len); return; }
    printf("  blk%d COMP dec=%u boff=%u foff=%u blen=%zu flags=%04x modes=%d%d%d%d counts t=%u l=%u lit=%u d=%u\n",
        b->idx,b->decoded,b->b_off,b->f_off,b->blk_len,b->flags,
        b->m_lit,b->m_tok,b->m_len,b->m_dist,b->tc,b->lc,b->litc,b->dc);
    if(b->region==0){ printf("    region=0 EMPTY\n"); return; }
    printf("    region=%zu ib=%d isz=%zu pay=%zu lanes=[%u,%u,%u,%u,%u,%u,%u] lane7=%u max=%u exp_ib=%d starts=[%u,%u,%u,%u,%u,%u,%u,%u]\n",
        b->region,b->index_bits,b->index_size,b->payload,
        b->lane_len[0],b->lane_len[1],b->lane_len[2],b->lane_len[3],
        b->lane_len[4],b->lane_len[5],b->lane_len[6],b->lane7_len,b->max_lane,b->exp_ib,
        b->lane_start[0],b->lane_start[1],b->lane_start[2],b->lane_start[3],
        b->lane_start[4],b->lane_start[5],b->lane_start[6],b->lane_start[7]);
    /* u32le load fit check: for each i, offset=(i*ib)/8, need offset+4<=? vs index_size and vs region+footer */
    for(int i=0;i<7;i++){
        size_t off=(size_t)(((uint64_t)i*(uint64_t)(b->index_bits>=0?b->index_bits:0))/8);
        int fit_idx = (off+4<=b->index_size);
        printf("      i%d off=%zu fit_idx=%d",i,off,fit_idx);
        if(i==6) printf("\n"); else printf(" |");
    }
}

static void usage(const char *a){
    fprintf(stderr,"usage:\n");
    fprintf(stderr,"  %s walk <kind> <n> <gen_a> <gen_b> <seed> [level]\n",a);
    fprintf(stderr,"  kinds: 0=zeros 1=runA 2=period 3=alpha 4=text 5=match 6=AB 7=lowent 8=asc\n");
    fprintf(stderr,"  %s sweep  (built-in range hunt)\n",a);
    fprintf(stderr,"  %s forge_ib <kind> <n> <gen_a> <gen_b> <seed>  (mutate top5 of final index byte 0..31)\n",a);
    fprintf(stderr,"  %s forge_lane <kind> <n> <gen_a> <gen_b> <seed> <mode> (0:zero07 1:allbutone 2:bigstart)\n",a);
    fprintf(stderr,"  %s shortidx (u32le edge analysis on sweep corpus)\n",a);
}

static size_t do_encode(const uint8_t *in, size_t n, uint8_t *enc, size_t enc_cap, int level){
    compression_algorithm alg = (compression_algorithm)(0xE00 | (level & 0xF));
    return compression_encode_buffer(enc, enc_cap, in, n, NULL, alg);
}
static size_t do_decode(uint8_t *dec, size_t dec_cap, const uint8_t *enc, size_t enc_len){
    return compression_decode_buffer(dec, dec_cap, enc, enc_len, NULL, COMPRESSION_LZMESH);
}

static int run_walk(int kind,size_t n,int ga,int gb,uint64_t seed,int level,int verbose){
    uint8_t *in=gen_input(kind,n,ga,gb,seed);
    if(!in){printf("OOM gen\n");return 1;}
    size_t enc_cap = n + 65536 + 1024;
    if(enc_cap < 65536) enc_cap=65536;
    uint8_t *enc=malloc(enc_cap);
    uint8_t *dec=malloc(n?n:1);
    if(!enc||!dec){printf("OOM buf\n");free(in);return 1;}
    size_t e=do_encode(in,n,enc,enc_cap,level);
    size_t d=0; int match=-1;
    if(e>0 && n>0) { d=do_decode(dec,n,enc,e); match=(d==n && memcmp(in,dec,n)==0); }
    else if(e>0 && n==0){ d=0; match=1; }
    BlkInfo *infos=NULL; uint64_t sum=0; int tok=0; size_t tpos=0;
    int nb=-1;
    if(e>0) nb=walk_stream(enc,e,&infos,&sum,&tok,&tpos);
    int walk_ok = (nb>=0 && tok && tpos==e-1 && sum==n);
    printf("WALK kind=%d n=%zu ga=%d gb=%d seed=%llu lvl=%d enc=%zu dec=%zu match=%d blocks=%d sum=%llu term=%d@%zu walk_ok=%d\n",
        kind,n,ga,gb,(unsigned long long)seed,level,e,d,match,nb,(unsigned long long)sum,tok,tpos,walk_ok);
    if(verbose && infos && nb>0){ for(int i=0;i<nb;i++) print_blk(&infos[i]); }
    /* terse per-block index line for sweep parsing */
    if(!verbose && infos && nb>0){
        for(int i=0;i<nb;i++){ BlkInfo *b=&infos[i];
            if(b->tag==1){
                printf("B blk=%d dec=%u region=%zu ib=%d isz=%zu pay=%zu max=%u exp=%d zero07=%d%d%d%d%d%d%d s7=%u modes=%d%d%d%d\n",
                    b->idx,b->decoded,b->region,b->index_bits,b->index_size,b->payload,b->max_lane,b->exp_ib,
                    b->lane_len[0]==0,b->lane_len[1]==0,b->lane_len[2]==0,b->lane_len[3]==0,
                    b->lane_len[4]==0,b->lane_len[5]==0,b->lane_len[6]==0,b->lane_start[7],
                    b->m_lit,b->m_tok,b->m_len,b->m_dist);
            }
        }
    }
    free(infos); free(in); free(enc); free(dec);
    return walk_ok?0:2;
}

int main(int argc,char**argv){
    if(argc<2){usage(argv[0]);return 1;}
    if(!strcmp(argv[1],"walk")){
        if(argc<7){usage(argv[0]);return 1;}
        int kind=atoi(argv[2]); size_t n=(size_t)atoll(argv[3]);
        int ga=atoi(argv[4]),gb=atoi(argv[5]); uint64_t seed=(uint64_t)strtoull(argv[6],0,10);
        int lvl=argc>7?atoi(argv[7]):5;
        return run_walk(kind,n,ga,gb,seed,lvl,1);
    } else if(!strcmp(argv[1],"sweep")){
        /* built-in range hunt: tiny -> huge, many contents. verbose=0 terse lines */
        printf("SWEEP start dec_scratch=%zu enc_scratch=%zu\n",
            compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
            compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
        /* tiny: n=22..400 step, alpha 2,4,16,256 + text + period */
        size_t tinys[]={22,24,28,32,40,48,64,80,96,128,160,200,256,320,400};
        for(size_t ti=0;ti<sizeof(tinys)/sizeof(tinys[0]);ti++){
            size_t n=tinys[ti];
            run_walk(3,n,2,0,1000+n,5,0);
            run_walk(3,n,4,0,2000+n,5,0);
            run_walk(3,n,16,0,3000+n,5,0);
            run_walk(4,n,0,0,4000+n,5,0);
            run_walk(2,n,3,0,5000+n,5,0);
            run_walk(1,n,0,0,6000+n,5,0);
        }
        /* small-medium */
        size_t mids[]={512,1024,2048,4096,8192,16384,32768,53248,65536,100000};
        for(size_t ti=0;ti<sizeof(mids)/sizeof(mids[0]);ti++){
            size_t n=mids[ti];
            run_walk(4,n,0,0,111+n,5,0);
            run_walk(3,n,4,0,222+n,5,0);
            run_walk(3,n,64,0,333+n,5,0);
            run_walk(8,n,0,0,444+n,5,0);
            run_walk(7,n,0,0,555+n,5,0);
            run_walk(5,n,64,1024,666+n,5,0);
        }
        /* large multi-block */
        size_t bigs[]={262144,1048576,4194304};
        for(size_t ti=0;ti<sizeof(bigs)/sizeof(bigs[0]);ti++){
            size_t n=bigs[ti];
            run_walk(4,n,0,0,777+n,5,0);
            run_walk(3,n,16,0,888+n,5,0);
            run_walk(5,n,256,8192,999+n,5,0);
        }
        /* levels on one text size */
        run_walk(4,50000,0,0,4242,0,0);
        run_walk(4,50000,0,0,4242,1,0);
        run_walk(4,50000,0,0,4242,9,0);
        printf("SWEEP done\n");
        return 0;
    } else if(!strcmp(argv[1],"forge_ib")){
        if(argc<7){usage(argv[0]);return 1;}
        int kind=atoi(argv[2]); size_t n=(size_t)atoll(argv[3]);
        int ga=atoi(argv[4]),gb=atoi(argv[5]); uint64_t seed=(uint64_t)strtoull(argv[6],0,10);
        uint8_t *in=gen_input(kind,n,ga,gb,seed);
        size_t enc_cap=n+65536+1024; uint8_t *enc=malloc(enc_cap);
        uint8_t *dec=malloc(n?n:1);
        size_t e=do_encode(in,n,enc,enc_cap,5);
        if(e==0){printf("encode failed\n");return 1;}
        BlkInfo *infos=NULL; uint64_t sum=0;int tok=0;size_t tpos=0;
        int nb=walk_stream(enc,e,&infos,&sum,&tok,&tpos);
        printf("FORGE_IB base kind=%d n=%zu enc=%zu blocks=%d\n",kind,n,e,nb);
        /* find first COMP block with non-empty region */
        int target=-1; size_t bpos=0, pos=0;
        for(int i=0;i<nb;i++){ /* recompute block file offsets */
            uint8_t tag=enc[pos];
            if(tag==0x01 && infos[i].tag==1 && infos[i].region>0 && target<0){ target=i; bpos=pos; }
            if(tag==0x00) pos+=5+rd32(enc+pos+1);
            else if(tag==0x01) pos+=rd16(enc+pos+7)+10;
            else break;
        }
        if(target<0){printf("no COMP+region target\n");return 1;}
        BlkInfo *b=&infos[target];
        printf("target blk%d bpos=%zu boff=%u foff=%u region=%zu ib0=%d isz=%zu pay=%zu\n",
            target,bpos,b->b_off,b->f_off,b->region,b->index_bits,b->index_size,b->payload);
        size_t last_off=bpos+b->f_off-1;
        uint8_t orig_last=enc[last_off];
        printf("orig_last=%02x low3=%d top5=%d\n",orig_last,orig_last&7,orig_last>>3);
        uint8_t *mut=malloc(e); 
        for(int fib=0;fib<32;fib++){
            memcpy(mut,enc,e);
            mut[last_off]=(uint8_t)((orig_last&0x07)|(fib<<3));
            size_t d=do_decode(dec,n,mut,e);
            int ok=(d==n&&memcmp(in,dec,n)==0);
            /* also walk mutated to show derived isz/pay */
            size_t isz2=(size_t)((7*(size_t)fib+12)/8); if(isz2<4)isz2=4;
            long pay2=(long)b->region-(long)isz2;
            printf("FIB fib=%2d isz=%2zu pay=%6ld dec_ret=%6zu %s\n",fib,isz2,pay2,d,ok?"MATCH":(d==0?"REJECT": "DIFFLEN"));
        }
        /* also mutate low3 bits only (keep ib, change index payload bits) */
        for(int lo=0;lo<8;lo++){
            memcpy(mut,enc,e);
            mut[last_off]=(uint8_t)((b->index_bits<<3)|lo);
            size_t d=do_decode(dec,n,mut,e);
            int ok=(d==n&&memcmp(in,dec,n)==0);
            printf("FIB_LO low3=%d dec_ret=%zu %s\n",lo,d,ok?"MATCH":(d==0?"REJECT":"DIFFLEN"));
        }
        free(mut);free(infos);free(in);free(enc);free(dec);
        return 0;
    } else if(!strcmp(argv[1],"forge_lane")){
        if(argc<8){usage(argv[0]);return 1;}
        int kind=atoi(argv[2]); size_t n=(size_t)atoll(argv[3]);
        int ga=atoi(argv[4]),gb=atoi(argv[5]); uint64_t seed=(uint64_t)strtoull(argv[6],0,10);
        int mode=atoi(argv[7]);
        uint8_t *in=gen_input(kind,n,ga,gb,seed);
        size_t enc_cap=n+65536+1024; uint8_t *enc=malloc(enc_cap);
        uint8_t *dec=malloc(n?n:1);
        size_t e=do_encode(in,n,enc,enc_cap,5);
        if(e==0){printf("encode failed\n");return 1;}
        BlkInfo *infos=NULL; uint64_t sum=0;int tok=0;size_t tpos=0;
        int nb=walk_stream(enc,e,&infos,&sum,&tok,&tpos);
        int target=-1; size_t bpos=0,pos=0;
        for(int i=0;i<nb;i++){ uint8_t tag=enc[pos];
            if(tag==0x01&&infos[i].tag==1&&infos[i].region>0&&target<0){target=i;bpos=pos;}
            if(tag==0x00)pos+=5+rd32(enc+pos+1); else if(tag==0x01)pos+=rd16(enc+pos+7)+10; else break; }
        if(target<0){printf("no target\n");return 1;}
        BlkInfo *b=&infos[target];
        printf("FORGE_LANE base kind=%d n=%zu enc=%zu target=%d bpos=%zu ib=%d isz=%zu pay=%zu lanes=[%u,%u,%u,%u,%u,%u,%u] s7=%u\n",
            kind,n,e,target,bpos,b->index_bits,b->index_size,b->payload,
            b->lane_len[0],b->lane_len[1],b->lane_len[2],b->lane_len[3],b->lane_len[4],b->lane_len[5],b->lane_len[6],b->lane_start[7]);
        size_t idx_off=bpos+b->b_off+b->payload;
        int ib=b->index_bits;
        uint8_t *mut=malloc(e);
        /* helper to pack fields: we mutate by rewriting index bytes LSB-first, preserving top5 ib */
        /* read current index bytes */
        /* modes:
         * 0: zero each lane 0..6 one at a time
         * 1: all zero 0..6 (all-but-one: all payload in lane7)
         * 2: big starts: set each field to max ((1<<ib)-1) one at a time + all-max
         * 3: set field0=1, rest 0? tiny lanes
         */
        /* pack function inline via bit ops */
        uint8_t *idx0=malloc(b->index_size); memcpy(idx0,enc+idx_off,b->index_size);
        for(int trial=0;trial<16;trial++){
            uint32_t nf[7]; for(int i=0;i<7;i++) nf[i]=b->lane_len[i];
            const char *tname="???"; int do_trial=0;
            if(mode==0 && trial<7){ for(int i=0;i<7;i++) nf[i]=b->lane_len[i]; nf[trial]=0; tname="zero-one"; do_trial=1; }
            else if(mode==1 && trial==0){ for(int i=0;i<7;i++) nf[i]=0; tname="all-zero-07"; do_trial=1; }
            else if(mode==2 && trial<7){ uint32_t mx=(ib>=32)?0xFFFFFFFFu:((ib==0)?0:((1u<<ib)-1)); for(int i=0;i<7;i++) nf[i]=b->lane_len[i]; nf[trial]=mx; tname="one-max"; do_trial=1; }
            else if(mode==2 && trial==7){ uint32_t mx=(ib>=32)?0xFFFFFFFFu:((ib==0)?0:((1u<<ib)-1)); for(int i=0;i<7;i++) nf[i]=mx; tname="all-max"; do_trial=1; }
            else if(mode==3 && trial==0){ for(int i=0;i<7;i++) nf[i]=0; nf[0]=1; tname="f0=1-rest0"; do_trial=1; }
            else break;
            if(!do_trial) break;
            /* pack nf into fresh index buf */
            uint8_t *nidx=calloc(1,b->index_size);
            for(int i=0;i<7;i++){
                uint64_t bit=(uint64_t)i*(uint64_t)ib;
                uint64_t v=nf[i];
                for(int k=0;k<ib;k++){
                    if(v&1ULL){ size_t by=(size_t)((bit+k)/8); int sh=(int)((bit+k)%8); nidx[by]|=(uint8_t)(1u<<sh); }
                    v>>=1;
                }
            }
            /* preserve top5 ib in final byte */
            nidx[b->index_size-1]=(uint8_t)((nidx[b->index_size-1]&0x07)|((uint8_t)ib<<3));
            memcpy(mut,enc,e); memcpy(mut+idx_off,nidx,b->index_size);
            size_t d=do_decode(dec,n,mut,e);
            int ok=(d==n&&memcmp(in,dec,n)==0);
            uint32_t s=0; for(int i=0;i<7;i++) s+=nf[i];
            printf("FLANE mode=%d trial=%d %s fields=[%u,%u,%u,%u,%u,%u,%u] s7=%u pay=%zu s7_gt_pay=%d dec_ret=%zu %s\n",
                mode,trial,tname,nf[0],nf[1],nf[2],nf[3],nf[4],nf[5],nf[6],s,b->payload,s>b->payload,d,ok?"MATCH":(d==0?"REJECT":"DIFFLEN"));
            free(nidx);
            if(mode==1||mode==3) break;
        }
        free(idx0);free(mut);free(infos);free(in);free(enc);free(dec);
        return 0;
    } else if(!strcmp(argv[1],"shortidx")){
        /* analyze u32le 4-byte fit across sweep corpus + forged truncations */
        /* part 1: report fit_idx for each ib 1..31 theory */
        printf("SHORTIDX theory: ib isz maxoff(floor(6ib/8)) need(off+4) fit_idx spare_bits(isz*8-7ib)\n");
        for(int ib=0;ib<=31;ib++){
            size_t isz=(size_t)((7*(size_t)ib+12)/8); if(isz<4)isz=4;
            size_t off=(size_t)(((uint64_t)6*(uint64_t)ib)/8);
            printf("T ib=%2d isz=%2zu off=%2zu need=%2zu fit=%d spare=%zd\n",ib,isz,off,off+4,(off+4<=isz),(ssize_t)(isz*8-7*(size_t)ib));
        }
        /* part 2: live: take one valid block, truncate buffer at various points to test 4-byte/8-byte lookahead */
        int kind=4; size_t n=50000; uint8_t *in=gen_input(kind,n,0,0,4242);
        size_t enc_cap=n+65536+1024; uint8_t *enc=malloc(enc_cap); uint8_t *dec=malloc(n);
        size_t e=do_encode(in,n,enc,enc_cap,5);
        printf("SHORTIDX live base enc=%zu\n",e);
        /* find first COMP block end */
        BlkInfo *infos=NULL;uint64_t sum=0;int tok=0;size_t tpos=0;
        int nb=walk_stream(enc,e,&infos,&sum,&tok,&tpos);
        size_t bpos=0; /* first block at 0 */
        /* try truncating the whole stream at each cut near first block end + footer */
        /* first block len */
        size_t b0len=0; { uint8_t tag=enc[0]; if(tag==0x01) b0len=rd16(enc+7)+10; else if(tag==0x00) b0len=5+rd32(enc+1); }
        printf("b0len=%zu e=%zu nb=%d\n",b0len,e,nb);
        for(long cut=(long)b0len-2; cut<=(long)b0len+12 && cut<(long)e; cut++){
            if(cut<=0) continue;
            size_t d=do_decode(dec,n,enc,(size_t)cut);
            printf("TRUNC cut=%ld dec_ret=%zu %s\n",cut,d,d==0?"REJECT":"NONZERO");
        }
        /* part 3: forge region tiny: move bitstream_offset toward footer_offset */
        /* take first COMP block with region>0, set boff = foff - k for k=0..8, try decode */
        int target=-1; size_t tpos2=0,pos=0;
        for(int i=0;i<nb;i++){uint8_t tag=enc[pos];
            if(tag==0x01&&infos[i].tag==1&&infos[i].region>10&&target<0){target=i;tpos2=pos;}
            if(tag==0x00)pos+=5+rd32(enc+pos+1); else if(tag==0x01)pos+=rd16(enc+pos+7)+10; else break;}
        if(target>=0){
            BlkInfo *b=&infos[target];
            printf("TINYREG target=%d bpos=%zu boff=%u foff=%u region=%zu\n",target,tpos2,b->b_off,b->f_off,b->region);
            uint8_t *mut=malloc(e);
            for(int k=0;k<=8;k++){
                memcpy(mut,enc,e);
                uint16_t nbo=(uint16_t)(b->f_off-k);
                mut[tpos2+5]=(uint8_t)(nbo&0xFF); mut[tpos2+6]=(uint8_t)(nbo>>8);
                size_t d=do_decode(dec,n,mut,e);
                printf("TINYREG k=%d nbo=%u region=%d dec_ret=%zu %s\n",k,nbo,k,d,d==0?"REJECT":(d==n?"MATCH?":"DIFFLEN"));
            }
            free(mut);
        }
        free(infos);free(in);free(enc);free(dec);
        return 0;
    }
    usage(argv[0]); return 1;
}
