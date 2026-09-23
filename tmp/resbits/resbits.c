/* resbits.c — reserved-bits + validity probing, clean-room, own harness.
 * Build: xcrun clang -g -O0 -o resbits resbits.c -lcompression
 * Run: ./resbits > task-all.log 2>&1
 * No project headers, no forbidden reads. Only <compression.h> + libc.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint16_t rd16(const uint8_t *p){ return (uint16_t)(p[0]|(p[1]<<8)); }
static uint32_t rd32(const uint8_t *p){ return (uint32_t)(p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24)); }
static void wr16(uint8_t *p, uint16_t v){ p[0]=v&0xff; p[1]=(v>>8)&0xff; }
static void wr32(uint8_t *p, uint32_t v){ p[0]=v&0xff; p[1]=(v>>8)&0xff; p[2]=(v>>16)&0xff; p[3]=(v>>24)&0xff; }

static void hexdump(const uint8_t *b, size_t n, size_t maxshow){
    size_t m = n < maxshow ? n : maxshow;
    for(size_t i=0;i<m;i++){ printf("%02x%s", b[i], (i+1)%16==0?"\n":((i+1)%16==0?"":" ")); }
    if(m%16) printf("\n");
    if(n>maxshow) printf("... (%zu total)\n", n);
}

/* Walk blocks. Returns 0 on PASS, nonzero on FAIL. Prints details.
 * On success with a compressed block, optionally returns first compressed blk off + fields. */
typedef struct { int found; size_t blk_off; uint32_t dec_sz; uint16_t f1,f2; } cblk_t;
static int walk(const char *iname, const uint8_t *enc, size_t enclen, size_t orig_len, cblk_t *out){
    size_t pos=0; int bi=0; uint64_t sum=0;
    if(out){ out->found=0; }
    printf("WALK %s: enclen=%zu orig=%zu\n", iname, enclen, orig_len);
    while(pos<enclen){
        uint8_t tag=enc[pos];
        if(tag==0xFF){
            printf("  blk%d@%zu: TAG FF END\n", bi, pos);
            int ok = (pos==enclen-1) && (sum==(uint64_t)orig_len);
            printf("  WALK-%s sum=%llu expect=%zu term_pos=%zu enclen-1=%zu\n",
                ok?"PASS":"FAIL", (unsigned long long)sum, orig_len, pos, enclen-1);
            return ok?0:1;
        } else if(tag==0x00){
            if(pos+5>enclen){ printf("  blk%d@%zu: RAW truncated header -> WALK-FAIL\n",bi,pos); return 2; }
            uint32_t rs=rd32(enc+pos+1);
            printf("  blk%d@%zu: TAG 00 RAW raw_size=%u blklen=%u\n", bi,pos,rs,5+rs);
            if(pos+5+rs>enclen){ printf("  RAW overruns buffer -> WALK-FAIL\n"); return 3; }
            sum+=rs; pos+=5+rs; bi++;
        } else if(tag==0x01){
            if(pos+9>enclen){ printf("  blk%d@%zu: COMP truncated header -> WALK-FAIL\n",bi,pos); return 4; }
            uint32_t ds=rd32(enc+pos+1); uint16_t f1=rd16(enc+pos+5); uint16_t f2=rd16(enc+pos+7);
            size_t blen=(size_t)f2+10;
            printf("  blk%d@%zu: TAG 01 COMP dec=%u f1=%u f2=%u blklen=%zu\n", bi,pos,ds,f1,f2,blen);
            if(pos+f2+10>enclen){ printf("  COMP footer overruns (pos+f2+10=%zu > %zu) -> WALK-FAIL\n",pos+f2+10,enclen); return 5; }
            /* dump footer raw */
            const uint8_t *fp=enc+pos+f2;
            printf("    footer@%zu: %02x %02x %02x %02x %02x %02x %02x %02x %02x %02x | flags=%04x c0=%u c1=%u c2=%u c3=%u\n",
                pos+f2, fp[0],fp[1],fp[2],fp[3],fp[4],fp[5],fp[6],fp[7],fp[8],fp[9],
                rd16(fp), rd16(fp+2), rd16(fp+4), rd16(fp+6), rd16(fp+8));
            printf("    flags bits: mlit=%u mtok=%u mlen=%u mdst=%u hi=%u (0x%x)\n",
                rd16(fp)&7, (rd16(fp)>>3)&7, (rd16(fp)>>6)&7, (rd16(fp)>>9)&7, (rd16(fp)>>12)&0xF, rd16(fp));
            if(out && !out->found){ out->found=1; out->blk_off=pos; out->dec_sz=ds; out->f1=f1; out->f2=f2; }
            sum+=ds; pos+=blen; bi++;
            if(bi>1000){ printf("  too many blocks -> FAIL\n"); return 6; }
        } else {
            printf("  blk%d@%zu: TAG %02x INVALID -> WALK-FAIL\n", bi,pos,tag);
            return 7;
        }
    }
    printf("  no terminator -> WALK-FAIL sum=%llu\n",(unsigned long long)sum);
    return 8;
}

static uint8_t *g_dec=NULL; static size_t g_deccap=0;
static void ensure_dec(size_t cap){
    if(cap>g_deccap){ free(g_dec); g_dec=malloc(cap); g_deccap=cap; }
}

/* returns decode ret; sets *match (1 if ret==orig_len && memcmp==0), *firstdiff */
static size_t try_decode(const uint8_t *src, size_t srclen, size_t dstcap,
                         const uint8_t *orig, size_t orig_len, int *match, long *firstdiff){
    ensure_dec(dstcap?dstcap:1);
    memset(g_dec, 0xCC, dstcap?dstcap:1);
    size_t r = compression_decode_buffer(g_dec, dstcap, src, srclen, NULL, COMPRESSION_LZMESH);
    *match=0; *firstdiff=-1;
    if(r==orig_len && orig_len<=dstcap && memcmp(g_dec,orig,orig_len)==0) *match=1;
    else if(r>0){
        size_t m = r<orig_len?r:orig_len; if(m>dstcap) m=dstcap;
        for(size_t i=0;i<m;i++) if(g_dec[i]!=orig[i]){ *firstdiff=(long)i; break; }
    }
    return r;
}

static void verdict_line(const char *iname, const char *mid, size_t srclen, size_t dstcap,
                         size_t ret, int match, long fd, const char *extra){
    const char *v;
    if(ret==0) v="REJECT";
    else if(match) v="ACCEPT-EXACT";
    else v="ACCEPT-OTHER";
    printf("VERDICT %s %s srclen=%zu dstcap=%zu ret=%zu match=%d firstdiff=%ld %s %s\n",
        iname, mid, srclen, dstcap, ret, match, fd, v, extra?extra:"");
}

/* helper: copy enc to mutable buf */
static uint8_t *dupbuf(const uint8_t *s,size_t n){ uint8_t *d=malloc(n); memcpy(d,s,n); return d; }

static void run_task1(const char *iname, const uint8_t *enc, size_t enclen,
                      const uint8_t *orig, size_t orig_len, cblk_t cb){
    printf("=== TASK1 %s blk_off=%zu f2=%u flags@%zu ===\n", iname, cb.blk_off, cb.f2, cb.blk_off+cb.f2);
    uint16_t base_flags = rd16(enc+cb.blk_off+cb.f2);
    printf("BASE flags=%04x mlit=%u mtok=%u mlen=%u mdst=%u hi=%x\n", base_flags,
        base_flags&7,(base_flags>>3)&7,(base_flags>>6)&7,(base_flags>>9)&7,(base_flags>>12)&0xF);
    /* baseline */
    { int m; long fd; size_t r=try_decode(enc,enclen,orig_len,orig,orig_len,&m,&fd);
      verdict_line(iname,"B0",enclen,orig_len,r,m,fd,"baseline"); }
    struct { const char *id; uint16_t xorv; uint16_t orv; int use_or; } himods[]={
        {"M-F12",0x1000,0,0},{"M-F13",0x2000,0,0},{"M-F14",0x4000,0,0},{"M-F15",0x8000,0,0},
        {"M-FALL-OR",0,0xF000,1},{"M-FALL-XOR",0xF000,0,0},
    };
    for(size_t i=0;i<sizeof(himods)/sizeof(himods[0]);i++){
        uint8_t *b=dupbuf(enc,enclen);
        uint8_t *fp=b+cb.blk_off+cb.f2;
        uint16_t f=rd16(fp);
        uint16_t nf = himods[i].use_or ? (f|himods[i].orv) : (f^himods[i].xorv);
        wr16(fp,nf);
        char ex[64]; snprintf(ex,sizeof ex,"flags %04x->%04x",f,nf);
        int m; long fd; size_t r=try_decode(b,enclen,orig_len,orig,orig_len,&m,&fd);
        verdict_line(iname,himods[i].id,enclen,orig_len,r,m,fd,ex);
        free(b);
    }
    struct { const char *name; int shift; } fields[]={
        {"M-MLIT",0},{"M-MTOK",3},{"M-MLEN",6},{"M-MDST",9},
    };
    for(size_t fi=0;fi<4;fi++) for(int v=3;v<=7;v++){
        uint8_t *b=dupbuf(enc,enclen);
        uint8_t *fp=b+cb.blk_off+cb.f2;
        uint16_t f=rd16(fp);
        uint16_t nf=(f & ~(0x7u<<fields[fi].shift)) | ((uint16_t)(v<<fields[fi].shift));
        wr16(fp,nf);
        char id[32]; snprintf(id,sizeof id,"%s-%d",fields[fi].name,v);
        char ex[64]; snprintf(ex,sizeof ex,"flags %04x->%04x",f,nf);
        int m; long fd; size_t r=try_decode(b,enclen,orig_len,orig,orig_len,&m,&fd);
        verdict_line(iname,id,enclen,orig_len,r,m,fd,ex);
        free(b);
    }
}

static void run_task2(const char *iname, const uint8_t *enc, size_t enclen,
                      const uint8_t *orig, size_t orig_len, cblk_t cb){
    printf("=== TASK2 %s blk_off=%zu dec=%u f1=%u f2=%u ===\n", iname, cb.blk_off, cb.dec_sz, cb.f1, cb.f2);
    size_t remaining = enclen - cb.blk_off;
    printf("remaining=%zu f2+10=%u\n", remaining, cb.f2+10);
    /* helper macro */
#define DOMUT(id_, srclen_, dstcap_, setup_) do{ \
        uint8_t *b=dupbuf(enc,enclen); size_t sl=srclen_; \
        { setup_; } \
        int m; long fd; size_t r=try_decode(b,sl,dstcap_,orig,orig_len,&m,&fd); \
        verdict_line(iname,id_,sl,dstcap_,r,m,fd,""); \
        free(b); }while(0)
    /* decoded_size muts */
    DOMUT("C-DEC0",enclen,orig_len, wr32(b+cb.blk_off+1,0););
    DOMUT("C-DEC-P1",enclen,orig_len, wr32(b+cb.blk_off+1,cb.dec_sz+1););
    DOMUT("C-DEC-P1K",enclen,orig_len, wr32(b+cb.blk_off+1,cb.dec_sz+1000););
    DOMUT("C-DEC-MAX",enclen,orig_len, wr32(b+cb.blk_off+1,0x7fffffff););
    /* F1 muts */
    DOMUT("C-BO-0",enclen,orig_len, wr16(b+cb.blk_off+5,0););
    DOMUT("C-BO-1",enclen,orig_len, wr16(b+cb.blk_off+5,1););
    DOMUT("C-BO-8",enclen,orig_len, wr16(b+cb.blk_off+5,8););
    DOMUT("C-BO-EQ9",enclen,orig_len, wr16(b+cb.blk_off+5,9););
    DOMUT("C-BO-GT1",enclen,orig_len, wr16(b+cb.blk_off+5,cb.f2+1););
    DOMUT("C-BO-GT10",enclen,orig_len, wr16(b+cb.blk_off+5,cb.f2+10););
    DOMUT("C-BO-FFFF",enclen,orig_len, wr16(b+cb.blk_off+5,0xFFFF););
    /* footer fit / truncations */
    { size_t cut = cb.blk_off+cb.f2+10;
      if(cut<=enclen){ DOMUT("C-FO-EXACT",cut,orig_len, ((void)0);); } else printf("SKIP C-FO-EXACT cut>len\n"); }
    { size_t cut = cb.blk_off+cb.f2+9;
      if(cut<=enclen){ DOMUT("C-FO-TR1",cut,orig_len, ((void)0);); } }
    { size_t cut = cb.blk_off+cb.f2+5;
      DOMUT("C-FO-TR5",cut,orig_len, ((void)0);); }
    { size_t cut = cb.blk_off+cb.f2;
      DOMUT("C-FO-TR0",cut,orig_len, ((void)0);); }
    { uint16_t newf2 = (remaining>=5)? (uint16_t)(remaining-5) : (uint16_t)(remaining+100);
      DOMUT("C-FO-BIG",enclen,orig_len, wr16(b+cb.blk_off+7,newf2);); }
    /* token count */
    DOMUT("C-TOK0",enclen,orig_len, wr16(b+cb.blk_off+cb.f2+2,0););
    DOMUT("C-TOK1",enclen,orig_len, wr16(b+cb.blk_off+cb.f2+2,1););
    /* full truncation sweep k=0..10 */
    for(int k=0;k<=10;k++){
        size_t cut=cb.blk_off+cb.f2+k;
        if(cut>enclen) continue;
        char id[32]; snprintf(id,sizeof id,"C-TR-F%d",k);
        uint8_t *b=dupbuf(enc,enclen);
        int m; long fd; size_t r=try_decode(b,cut,orig_len,orig,orig_len,&m,&fd);
        verdict_line(iname,id,cut,orig_len,r,m,fd,"trunc-sweep");
        free(b);
    }
#undef DOMUT
}

static void run_task3_comp(const char *iname, const uint8_t *enc, size_t enclen,
                           const uint8_t *orig, size_t orig_len, cblk_t cb){
    printf("=== TASK3-COMP %s blk_off=%zu dec=%u ===\n", iname, cb.blk_off, cb.dec_sz);
    struct { const char *id; uint32_t val; } cases[]={
        {"R31-OR-C", 0}, // filled below
        {"R31-VAL1-C", 0x80000001},
        {"R31-ZERO-C", 0x80000000},
    };
    uint32_t orv = cb.dec_sz | 0x80000000u;
    for(size_t i=0;i<3;i++){
        uint32_t v = (i==0)? orv : cases[i].val;
        for(int di=0;di<2;di++){
            size_t dstcap = di==0? orig_len : (orig_len+1024);
            // also try huge dst for bit31 cases? cap 1M if orig small
            uint8_t *b=dupbuf(enc,enclen);
            wr32(b+cb.blk_off+1, v);
            char ex[64]; snprintf(ex,sizeof ex,"dec %u->0x%08x",cb.dec_sz,v);
            int m; long fd; size_t r=try_decode(b,enclen,dstcap,orig,orig_len,&m,&fd);
            char id[48]; snprintf(id,sizeof id,"%s-dst%zu",cases[i].id,dstcap);
            verdict_line(iname,id,enclen,dstcap,r,m,fd,ex);
            free(b);
        }
    }
    /* extra: huge dst 1M for OR case to see if decoder tries giant alloc/write */
    {
        uint8_t *b=dupbuf(enc,enclen); wr32(b+cb.blk_off+1, orv);
        int m; long fd; size_t r=try_decode(b,enclen,1<<20,orig,orig_len,&m,&fd);
        verdict_line(iname,"R31-OR-C-dst1M",enclen,1<<20,r,m,fd,"huge-dst");
        free(b);
    }
}

static void run_task3_raw(const char *iname, const uint8_t *enc, size_t enclen,
                          const uint8_t *orig, size_t orig_len){
    printf("=== TASK3-RAW %s ===\n", iname);
    // find first raw block
    size_t pos=0; int found=0; size_t boff=0; uint32_t rs=0;
    while(pos<enclen){
        uint8_t t=enc[pos];
        if(t==0xFF) break;
        if(t==0x00){ boff=pos; rs=rd32(enc+pos+1); found=1; break; }
        else if(t==0x01){ uint16_t f2=rd16(enc+pos+7); pos+=f2+10; }
        else break;
    }
    if(!found){ printf("no raw block in %s, skip\n", iname); return; }
    printf("raw blk@%zu raw_size=%u\n", boff, rs);
    uint32_t orv = rs | 0x80000000u;
    uint32_t vals[]={orv, 0x80000001, 0x80000000};
    const char *ids[]={"R31-OR-R","R31-VAL1-R","R31-ZERO-R"};
    for(int i=0;i<3;i++){
        for(int di=0;di<2;di++){
            size_t dstcap = di==0? orig_len : (orig_len+1024);
            uint8_t *b=dupbuf(enc,enclen);
            wr32(b+boff+1, vals[i]);
            char ex[64]; snprintf(ex,sizeof ex,"raw %u->0x%08x",rs,vals[i]);
            int m; long fd; size_t r=try_decode(b,enclen,dstcap,orig,orig_len,&m,&fd);
            char id[48]; snprintf(id,sizeof id,"%s-dst%zu",ids[i],dstcap);
            verdict_line(iname,id,enclen,dstcap,r,m,fd,ex);
            free(b);
        }
    }
}

/* input generators */
static void gen_xorshift(uint8_t *b,size_t n,uint32_t seed){
    uint32_t x=seed;
    for(size_t i=0;i<n;i++){ x^=x<<13; x^=x>>17; x^=x<<5; b[i]=(uint8_t)(x&0xFF); }
}

int main(void){
    printf("HOST dec_scratch=%zu enc_scratch=%zu\n",
        compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
        compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    struct { const char *name; size_t len; int kind; } inputs[]={
        {"I1-64A",64,1},{"I2-1000A",1000,1},{"I3-1000AB",1000,2},{"I4-4096seq",4096,3},{"I5-512rand",512,4},
        {"I0-1A",1,1},{"I6-21A",21,1},{"I7-22A",22,1},
    };
    for(size_t ii=0;ii<sizeof(inputs)/sizeof(inputs[0]);ii++){
        const char *nm=inputs[ii].name; size_t L=inputs[ii].len;
        uint8_t *in=malloc(L);
        if(inputs[ii].kind==1) memset(in,'A',L);
        else if(inputs[ii].kind==2) for(size_t i=0;i<L;i++) in[i]=(i%2)?'B':'A';
        else if(inputs[ii].kind==3) for(size_t i=0;i<L;i++) in[i]=(uint8_t)(i&0xFF);
        else gen_xorshift(in,L,1);
        size_t cap = L+4096; if(cap<65536) cap=65536;
        uint8_t *enc=malloc(cap);
        size_t elen=compression_encode_buffer(enc,cap,in,L,NULL,COMPRESSION_LZMESH);
        printf("\n===== ENCODE %s inlen=%zu enclen=%zu ratio=%.3f =====\n", nm,L,elen, L?((double)elen/L):0);
        if(elen==0){ printf("encode failed\n"); free(in); free(enc); continue; }
        hexdump(enc,elen,128);
        cblk_t cb; int w=walk(nm,enc,elen,L,&cb);
        printf("WALK-RESULT %s %s\n", nm, w==0?"PASS":"FAIL");
        // baseline decode control
        { int m; long fd; size_t r=try_decode(enc,elen,L,in,L,&m,&fd);
          verdict_line(nm,"B0-CHECK",elen,L,r,m,fd,"control"); }
        // negative control: bad tag
        { uint8_t *b=dupbuf(enc,elen); b[0]=0x02;
          int m; long fd; size_t r=try_decode(b,elen,L,in,L,&m,&fd);
          verdict_line(nm,"NEG-TAG02",elen,L,r,m,fd,"neg-control"); free(b); }
        if(cb.found){
            run_task1(nm,enc,elen,in,L,cb);
            run_task2(nm,enc,elen,in,L,cb);
            run_task3_comp(nm,enc,elen,in,L,cb);
        }
        run_task3_raw(nm,enc,elen,in,L);
        // save enc to file for audit
        { char fn[128]; snprintf(fn,sizeof fn,"encode-%s.bin",nm);
          FILE *f=fopen(fn,"wb"); if(f){ fwrite(enc,1,elen,f); fclose(f); printf("saved %s\n",fn);} }
        free(in); free(enc);
    }
    free(g_dec);
    return 0;
}
