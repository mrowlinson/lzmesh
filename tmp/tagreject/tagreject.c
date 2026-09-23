/* tagreject.c — clean-room tag-reject probe (own harness, black-box only)
 * Build: xcrun clang -g -O0 -o tagreject tagreject.c -lcompression
 * Scratch: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/tagreject/
 */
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

/* framing walk per S2.8 (own implementation). Returns 0 ok, else error code.
 * out_* always set. */
static int walk(const uint8_t *src, size_t slen,
                int *out_nblocks, uint64_t *out_sum, long *out_termpos,
                int *out_trailing, int *out_errpos, int *out_errtag) {
    size_t pos = 0;
    int nb = 0;
    uint64_t sum = 0;
    *out_termpos = -1; *out_trailing = 0; *out_errpos = -1; *out_errtag = -1;
    if (slen == 0) return 1; /* empty: no terminator */
    for (;;) {
        if (pos >= slen) return 2; /* ran out, no terminator */
        uint8_t tag = src[pos];
        if (tag == 0xFF) {
            *out_termpos = (long)pos;
            *out_trailing = (int)(slen - pos - 1);
            break;
        } else if (tag == 0x00) {
            if (pos + 5 > slen) { *out_errpos=(int)pos; *out_errtag=tag; return 3; }
            uint32_t ds = rd32le(src+pos+1);
            if (ds == 0) { *out_errpos=(int)pos; *out_errtag=tag; return 4; }
            if (pos + 5 + ds > slen) { *out_errpos=(int)pos; *out_errtag=tag; return 5; }
            pos += 5 + ds;
            sum += ds; nb++;
        } else if (tag == 0x01) {
            if (pos + 9 > slen) { *out_errpos=(int)pos; *out_errtag=tag; return 6; }
            uint32_t ds = rd32le(src+pos+1);
            uint16_t fo = rd16le(src+pos+7);
            if (ds == 0) { *out_errpos=(int)pos; *out_errtag=tag; return 7; }
            if (pos + (size_t)fo + 10 > slen) { *out_errpos=(int)pos; *out_errtag=tag; return 8; }
            pos += (size_t)fo + 10;
            sum += ds; nb++;
        } else {
            *out_errpos = (int)pos; *out_errtag = tag;
            return 9; /* invalid tag */
        }
    }
    *out_nblocks = nb; *out_sum = sum;
    return 0;
}

static void hex_prefix(const uint8_t *b, size_t n, size_t maxout) {
    size_t m = n < maxout ? n : maxout;
    for (size_t i=0;i<m;i++) printf("%02x%s", b[i], i+1<m?" ":"");
    if (n > maxout) printf(" ...(+%zu)", n-maxout);
}

static size_t do_encode(const uint8_t *in, size_t n, uint8_t *enc, size_t enc_cap) {
    return compression_encode_buffer(enc, enc_cap, in, n, NULL, COMPRESSION_LZMESH);
}
static size_t do_decode(uint8_t *dst, size_t dst_cap, const uint8_t *src, size_t slen) {
    return compression_decode_buffer(dst, dst_cap, src, slen, NULL, COMPRESSION_LZMESH);
}

int main(void) {
    size_t ds = compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
    size_t es = compression_encode_scratch_buffer_size(COMPRESSION_LZMESH);
    printf("HOST dec_scratch=%zu enc_scratch=%zu algo=0xE05\n", ds, es);

    /* ---- Stage W: verify own framing walk on live encoder output ---- */
    printf("--- WALK-VERIFY ---\n");
    struct { const char *name; size_t n; int fill; } corps[] = {
        {"empty",0,0},{"A1",1,'A'},{"AB2",2,-1},{"A21",21,'A'},{"A22",22,'A'},
        {"A100",100,'A'},{"AB500",1000,-2},{"period16-4K",4096,-3},{"alpha64-200K",200000,-4},
    };
    for (unsigned ci=0; ci<sizeof(corps)/sizeof(corps[0]); ci++) {
        size_t n = corps[ci].n;
        if (corps[ci].fill >= 0) memset(g_in, corps[ci].fill, n);
        else if (corps[ci].fill==-1) { g_in[0]='A'; g_in[1]='B'; }
        else if (corps[ci].fill==-2) { for(size_t i=0;i<n;i++) g_in[i]=(i&1)?'B':'A'; }
        else if (corps[ci].fill==-3) { for(size_t i=0;i<n;i++) g_in[i]='A'+(i%16); }
        else if (corps[ci].fill==-4) { for(size_t i=0;i<n;i++) g_in[i]='A'+(i%64); }
        memset(g_enc,0xAA,sizeof g_enc);
        size_t e = do_encode(g_in,n,g_enc,sizeof g_enc);
        int nb=-1,trail=-1,errpos=-1,errtag=-1; uint64_t sum=0; long term=-1;
        int w = walk(g_enc,e,&nb,&sum,&term,&trail,&errpos,&errtag);
        memset(g_dec,0xCC,sizeof g_dec);
        size_t d = e? do_decode(g_dec,sizeof g_dec,g_enc,e):0;
        int match = (d==n && (n==0 || memcmp(g_in,g_dec,n)==0));
        printf("WALK name=%s in=%zu enc=%zu walk_rc=%d nblocks=%d sum=%llu term=%ld trail=%d rt_dec=%zu rt_match=%d enc_head=", 
               corps[ci].name,n,e,w,nb,(unsigned long long)sum,term,trail,d,match);
        hex_prefix(g_enc,e,16);
        printf("\n");
        if (n>0 && e>0) {
            if (w!=0 || sum!=n || trail!=0) printf("WALK-FAIL name=%s w=%d sum=%llu n=%zu trail=%d\n",corps[ci].name,w,(unsigned long long)sum,n,trail);
        }
        if (n==0) {
            printf("WALK empty_expect enc=1 byte0=%02x\n", e>=1?g_enc[0]:0xEE);
        }
    }

    /* ---- Positive controls for tag tests ---- */
    printf("--- CONTROLS ---\n");
    {
        uint8_t raw1[]={0x00,0x01,0x00,0x00,0x00,0x41,0xFF}; /* raw 'A' + END */
        memset(g_dec,0xCC,sizeof g_dec);
        size_t r=do_decode(g_dec,64,raw1,sizeof raw1);
        printf("CTL raw-A ret=%zu d0=%02x d1=%02x\n",r,g_dec[0],g_dec[1]);
        uint8_t endonly[]={0xFF};
        memset(g_dec,0xCC,sizeof g_dec);
        r=do_decode(g_dec,64,endonly,sizeof endonly);
        printf("CTL end-only ret=%zu d0=%02x (empty-stream: 0 expected=success-ambiguous)\n",r,g_dec[0]);
        memset(g_dec,0xCC,sizeof g_dec);
        r=do_decode(g_dec,0,endonly,sizeof endonly);
        printf("CTL end-only-cap0 ret=%zu\n",r);
        /* real compressed block control */
        memset(g_in,'A',100);
        size_t e=do_encode(g_in,100,g_enc,sizeof g_enc);
        memset(g_dec,0xCC,sizeof g_dec);
        r=do_decode(g_dec,sizeof g_dec,g_enc,e);
        printf("CTL enc-A100 enclen=%zu tag0=%02x ret=%zu match=%d\n",e,e?g_enc[0]:0xEE,r,(r==100&&memcmp(g_in,g_dec,100)==0));
    }

    /* ---- Test 1: every tag 0x02..0xFE as first-block tag ---- */
    printf("--- SWEEP-FIRST-TAG 0x02..0xFE (body=raw1 'A' + END) ---\n");
    int n_accept=0;
    for (int t=0x02;t<=0xFE;t++) {
        uint8_t buf[7]={(uint8_t)t,0x01,0x00,0x00,0x00,0x41,0xFF};
        memset(g_dec,0xCC,64);
        size_t r=do_decode(g_dec,64,buf,sizeof buf);
        printf("TAG1 %02X ret=%zu d0=%02x d1=%02x d2=%02x\n",t,r,g_dec[0],g_dec[1],g_dec[2]);
        if (r!=0) { n_accept++; printf("TAG1-ACCEPT %02X ret=%zu bytes=",t,r); hex_prefix(g_dec,r,16); printf("\n"); }
    }
    printf("TAG1-SUMMARY tested=253 accepted=%d rejected=%d\n",n_accept,253-n_accept);

    /* ---- Test 1b: spot-check alternate body (raw16) for subset ---- */
    printf("--- SWEEP-FIRST-TAG-ALT-BODY raw16 (subset) ---\n");
    {
        int subset[]={0x02,0x03,0x10,0x7F,0x80,0xFE};
        for(unsigned i=0;i<sizeof(subset)/sizeof(subset[0]);i++){
            int t=subset[i];
            uint8_t buf[5+16+1]; buf[0]=(uint8_t)t; buf[1]=16; buf[2]=0; buf[3]=0; buf[4]=0;
            for(int k=0;k<16;k++) buf[5+k]=(uint8_t)('a'+k);
            buf[5+16]=0xFF;
            memset(g_dec,0xCC,64);
            size_t r=do_decode(g_dec,64,buf,sizeof buf);
            printf("TAG1B %02X raw16 ret=%zu d0=%02x d1=%02x\n",t,r,g_dec[0],g_dec[1]);
        }
        /* baseline raw16 valid */
        uint8_t vbuf[5+16+1]; vbuf[0]=0x00; vbuf[1]=16; vbuf[2]=0; vbuf[3]=0; vbuf[4]=0;
        for(int k=0;k<16;k++) vbuf[5+k]=(uint8_t)('a'+k);
        vbuf[5+16]=0xFF;
        memset(g_dec,0xCC,64);
        size_t r=do_decode(g_dec,64,vbuf,sizeof vbuf);
        printf("TAG1B-baseline raw16 ret=%zu match=%d\n",r,(r==16&&memcmp(g_dec,vbuf+5,16)==0));
    }

    /* ---- Test 2: invalid tag at 2nd/3rd block position ---- */
    printf("--- SECOND-POSITION invalid tag (prefix=rawA) ---\n");
    {
        int tags[]={0x02,0x03,0x04,0x7F,0x80,0xFE};
        uint8_t pfx[]={0x00,0x01,0x00,0x00,0x00,0x41}; /* raw 'A' */
        for(unsigned i=0;i<sizeof(tags)/sizeof(tags[0]);i++){
            uint8_t s[13]; memcpy(s,pfx,6);
            s[6]=(uint8_t)tags[i]; s[7]=0x01; s[8]=0; s[9]=0; s[10]=0; s[11]=0x42; s[12]=0xFF;
            memset(g_dec,0xCC,64);
            size_t r=do_decode(g_dec,64,s,sizeof s);
            printf("TAG2 pos2 %02X ret=%zu d0=%02x d1=%02x d2=%02x\n",tags[i],r,g_dec[0],g_dec[1],g_dec[2]);
        }
        /* baseline: valid second raw block 'B' */
        uint8_t vb[13]; memcpy(vb,pfx,6);
        vb[6]=0x00; vb[7]=0x01; vb[8]=0; vb[9]=0; vb[10]=0; vb[11]=0x42; vb[12]=0xFF;
        memset(g_dec,0xCC,64);
        size_t r=do_decode(g_dec,64,vb,sizeof vb);
        printf("TAG2-baseline pos2-valid ret=%zu bytes=%02x%02x (expect 2, 4142)\n",r,g_dec[0],g_dec[1]);
    }
    printf("--- THIRD-POSITION invalid tag (prefix=rawA+rawB) ---\n");
    {
        int tags[]={0x02,0x7F,0xFE};
        uint8_t pfx[12]={0x00,0x01,0x00,0x00,0x00,0x41,0x00,0x01,0x00,0x00,0x00,0x42};
        for(unsigned i=0;i<sizeof(tags)/sizeof(tags[0]);i++){
            uint8_t s[19]; memcpy(s,pfx,12);
            s[12]=(uint8_t)tags[i]; s[13]=0x01; s[14]=0; s[15]=0; s[16]=0; s[17]=0x43; s[18]=0xFF;
            memset(g_dec,0xCC,64);
            size_t r=do_decode(g_dec,64,s,sizeof s);
            printf("TAG2 pos3 %02X ret=%zu d0=%02x d1=%02x d2=%02x d3=%02x\n",tags[i],r,g_dec[0],g_dec[1],g_dec[2],g_dec[3]);
        }
        uint8_t vb[19]; memcpy(vb,pfx,12);
        vb[12]=0x00; vb[13]=0x01; vb[14]=0; vb[15]=0; vb[16]=0; vb[17]=0x43; vb[18]=0xFF;
        memset(g_dec,0xCC,64);
        size_t r=do_decode(g_dec,64,vb,sizeof vb);
        printf("TAG2-baseline pos3-valid ret=%zu bytes=%02x%02x%02x (expect 3, 414243)\n",r,g_dec[0],g_dec[1],g_dec[2]);
    }
    printf("--- SECOND-POSITION after COMPRESSED prefix ---\n");
    {
        memset(g_in,'A',100);
        size_t e=do_encode(g_in,100,g_enc,sizeof g_enc);
        /* strip terminal FF, append invalid raw-like block + FF */
        int tags[]={0x02,0x7F,0xFE};
        static uint8_t s[(1<<20)+32];
        for(unsigned i=0;i<sizeof(tags)/sizeof(tags[0]);i++){
            memcpy(s,g_enc,e-1);
            size_t p=e-1;
            s[p++]=(uint8_t)tags[i]; s[p++]=0x01; s[p++]=0; s[p++]=0; s[p++]=0; s[p++]=0x42; s[p++]=0xFF;
            memset(g_dec,0xCC,sizeof g_dec);
            size_t r=do_decode(g_dec,sizeof g_dec,s,p);
            printf("TAG2C after-compr %02X enclen=%zu tot=%zu ret=%zu d0=%02x d1=%02x d99=%02x d100=%02x\n",
                   tags[i],e,p,r,g_dec[0],g_dec[1],g_dec[99],g_dec[100]);
        }
        /* baseline: original decodes */
        memset(g_dec,0xCC,sizeof g_dec);
        size_t r=do_decode(g_dec,sizeof g_dec,g_enc,e);
        printf("TAG2C-baseline compr-only ret=%zu (expect 100)\n",r);
    }

    /* ---- Test 3: 0xFF mid-stream ---- */
    printf("--- FF-MIDSTREAM ---\n");
    {
        uint8_t rawA[]={0x00,0x01,0x00,0x00,0x00,0x41};
        uint8_t rawB[]={0x00,0x01,0x00,0x00,0x00,0x42};
        uint8_t rawC[]={0x00,0x01,0x00,0x00,0x00,0x43};
        static uint8_t s[128]; size_t p; size_t r;
        /* 3a baseline rawA+FF */
        memcpy(s,rawA,6); s[6]=0xFF; p=7;
        memset(g_dec,0xCC,64); r=do_decode(g_dec,64,s,p);
        printf("FF3a rawA+END ret=%zu d0=%02x (expect 1,41)\n",r,g_dec[0]);
        /* 3b rawA+FF+rawB+FF */
        memcpy(s,rawA,6); s[6]=0xFF; memcpy(s+7,rawB,6); s[13]=0xFF; p=14;
        memset(g_dec,0xCC,64); r=do_decode(g_dec,64,s,p);
        printf("FF3b rawA+END+rawB+END ret=%zu d0=%02x d1=%02x d2=%02x (trailing-valid)\n",r,g_dec[0],g_dec[1],g_dec[2]);
        /* 3c rawA+FF+garbage */
        memcpy(s,rawA,6); s[6]=0xFF; s[7]=0x02; s[8]=0x03; s[9]=0x04; s[10]=0x05; p=11;
        memset(g_dec,0xCC,64); r=do_decode(g_dec,64,s,p);
        printf("FF3c rawA+END+garbage02030405 ret=%zu d0=%02x d1=%02x\n",r,g_dec[0],g_dec[1]);
        /* 3d rawA+FF+FF */
        memcpy(s,rawA,6); s[6]=0xFF; s[7]=0xFF; p=8;
        memset(g_dec,0xCC,64); r=do_decode(g_dec,64,s,p);
        printf("FF3d rawA+END+END ret=%zu d0=%02x d1=%02x\n",r,g_dec[0],g_dec[1]);
        /* 3e rawA+rawB+FF+rawC+FF */
        memcpy(s,rawA,6); memcpy(s+6,rawB,6); s[12]=0xFF; memcpy(s+13,rawC,6); s[19]=0xFF; p=20;
        memset(g_dec,0xCC,64); r=do_decode(g_dec,64,s,p);
        printf("FF3e rawAB+END+rawC+END ret=%zu d0=%02x d1=%02x d2=%02x d3=%02x\n",r,g_dec[0],g_dec[1],g_dec[2],g_dec[3]);
        /* 3f END first + rawA+END */
        s[0]=0xFF; memcpy(s+1,rawA,6); s[7]=0xFF; p=8;
        memset(g_dec,0xCC,64); r=do_decode(g_dec,64,s,p);
        printf("FF3f END+rawA+END ret=%zu d0=%02x d1=%02x\n",r,g_dec[0],g_dec[1]);
        /* 3g real encoder output + trailing valid block */
        memset(g_in,'A',100);
        size_t e=do_encode(g_in,100,g_enc,sizeof g_enc);
        static uint8_t t[(1<<20)+32];
        memcpy(t,g_enc,e); memcpy(t+e,rawB,6); t[e+6]=0xFF;
        memset(g_dec,0xCC,sizeof g_dec); r=do_decode(g_dec,sizeof g_dec,t,e+7);
        printf("FF3g compr100+rawB+END enclen=%zu tot=%zu ret=%zu d0=%02x d99=%02x d100=%02x\n",e,e+7,r,g_dec[0],g_dec[99],g_dec[100]);
        /* 3h real encoder output + garbage */
        memcpy(t,g_enc,e); t[e]=0xDE; t[e+1]=0xAD; t[e+2]=0xBE; t[e+3]=0xEF;
        memset(g_dec,0xCC,64); r=do_decode(g_dec,sizeof g_dec,t,e+4);
        printf("FF3h compr100+DEADBEEF ret=%zu d0=%02x\n",r,g_dec[0]);
        /* 3i rawA+FF with exact capacity 1 */
        memcpy(s,rawA,6); s[6]=0xFF; p=7;
        memset(g_dec,0xCC,64); r=do_decode(g_dec,1,s,p);
        printf("FF3i rawA+END cap1 ret=%zu d0=%02x\n",r,g_dec[0]);
        /* 3j rawA+FF+rawB+FF with exact capacity 1 */
        memcpy(s,rawA,6); s[6]=0xFF; memcpy(s+7,rawB,6); s[13]=0xFF; p=14;
        memset(g_dec,0xCC,64); r=do_decode(g_dec,1,s,p);
        printf("FF3j rawA+END+rawB+END cap1 ret=%zu d0=%02x\n",r,g_dec[0]);
    }
    printf("DONE\n");
    return 0;
}
