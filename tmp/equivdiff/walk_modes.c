/* walk_modes.c — own container walk + footer tally, from 02 S2/S3 prose (allowed lines).
 * Build with probe or standalone. No Apple code.
 * Usage: reads encoded blobs from probe? Standalone: encode corpus, walk, tally modes.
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
static uint32_t rd32(const uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }

/* Walk stream per 02 S2.8. Returns 0 ok, fills counts. */
static int walk(const uint8_t *s, size_t n, size_t *out_raw, size_t *out_comp,
                uint64_t *out_sum, int *out_term_ok, int mode_hist[3][3][3][3]) {
    size_t pos=0; size_t nraw=0,ncomp=0; uint64_t sum=0;
    while (1) {
        if (pos>=n) return -1;
        uint8_t tag=s[pos];
        if (tag==0xFF) { *out_term_ok=(pos==n-1); break; }
        else if (tag==0x00) {
            if (pos+5>n) return -2;
            uint32_t ds=rd32(s+pos+1);
            if (ds==0) return -3;
            sum+=ds; nraw++; pos+=5+ds;
        } else if (tag==0x01) {
            if (pos+9>n) return -4;
            uint32_t ds=rd32(s+pos+1);
            uint16_t bso=rd16(s+pos+5), fto=rd16(s+pos+7);
            if (ds==0) return -5;
            if (bso<9||bso>fto) return -6;
            if (fto+10> n-pos) {} /* may span, check below */
            if (pos+fto+10>n) return -7;
            const uint8_t *f=s+pos+fto;
            uint16_t flags=rd16(f);
            int m0=flags&7, m1=(flags>>3)&7, m2=(flags>>6)&7, m3=(flags>>9)&7;
            if (m0<3&&m1<3&&m2<3&&m3<3) mode_hist[m0][m1][m2][m3]++;
            else mode_hist[0][0][0][0]+=0; /* reserved combo: count separately? ignore */
            sum+=ds; ncomp++; pos+=fto+10;
        } else return -8;
    }
    *out_raw=nraw; *out_comp=ncomp; *out_sum=sum;
    return 0;
}

int main(void) {
    const size_t CAP=2<<20;
    uint8_t *in=malloc(CAP), *enc=malloc(CAP+65536);
    int mode_hist[3][3][3][3]; memset(mode_hist,0,sizeof mode_hist);
    size_t tot_raw=0, tot_comp=0, streams=0, walk_fail=0, sum_mismatch=0;
    int reserved_seen=0;
#define ENC(label, buf, len) do { \
    size_t e=compression_encode_buffer(enc,CAP+65536,(buf),(len),NULL,COMPRESSION_LZMESH); \
    size_t nr=0,nc=0; uint64_t sum=0; int term=0; \
    int rc = e? walk(enc,e,&nr,&nc,&sum,&term,mode_hist) : -99; \
    streams++; tot_raw+=nr; tot_comp+=nc; \
    if (rc!=0||!term) { walk_fail++; printf("WALK-FAIL %s len=%zu e=%zu rc=%d term=%d\n",label,(size_t)(len),e,rc,term);} \
    if (rc==0 && sum!=(len)) { sum_mismatch++; printf("SUM-FAIL %s len=%zu sum=%llu\n",label,(size_t)(len),(unsigned long long)sum);} \
} while(0)
    /* degenerate + thresholds */
    { static uint8_t z[1]={0}; ENC("empty",z,0); }
    for (size_t n=1;n<=40;n++){ memset(in,'A',n); char l[24]; snprintf(l,sizeof l,"run%zu",n); ENC(l,in,n); }
    /* periods */
    for (int p=2;p<=64;p*=2){ for(size_t n=100;n<=50000;n*=5){ for(size_t i=0;i<n;i++)in[i]='a'+(i%p); char l[24]; snprintf(l,sizeof l,"per%d-%zu",p,n); ENC(l,in,n);} }
    /* overlap grid (sparse for walk speed) */
    for(size_t d=1;d<=32;d++)for(size_t l=2;l<=128;l+=7){ size_t n=d+l; for(size_t i=0;i<d;i++)in[i]=0xC0+(i&0x3F); for(size_t i=0;i<l;i++)in[d+i]=in[i]; char lb[32]; snprintf(lb,sizeof lb,"ov%zu-%zu",d,l); ENC(lb,in,n); }
    /* random alphabets */
    srand(0xE05);
    int alphas[]={2,4,16,256};
    for(int a=0;a<4;a++)for(size_t n=1000;n<=500000;n*=10){ for(size_t i=0;i<n;i++)in[i]=rand()%alphas[a]; char l[32]; snprintf(l,sizeof l,"rnd%d-%zu",alphas[a],n); ENC(l,in,n); }
    /* text-like */
    { const char *t="The quick brown fox jumps over the lazy dog. "; size_t tl=strlen(t);
      for(size_t n=100;n<=200000;n*=4){ for(size_t i=0;i<n;i++)in[i]=t[i%tl]; char l[32]; snprintf(l,sizeof l,"text%zu",n); ENC(l,in,n);} }
    /* incompressible */
    { for(size_t i=0;i<100000;i++)in[i]=(uint8_t)((i*2654435761u>>16)&0xFF); ENC("incomp100k",in,100000); }
    printf("STREAMS=%zu RAW_BLOCKS=%zu COMP_BLOCKS=%zu WALK_FAIL=%zu SUM_MISMATCH=%zu\n",
        streams,tot_raw,tot_comp,walk_fail,sum_mismatch);
    printf("MODE-HISTOGRAM (lit,tok,len,dist) count for modes 0=RAW,1=REPEAT,2=HUFFMAN:\n");
    for(int a=0;a<3;a++)for(int b=0;b<3;b++)for(int c=0;c<3;c++)for(int d=0;d<3;d++)
        if(mode_hist[a][b][c][d]) printf("  modes %d%d%d%d : %d\n",a,b,c,d,mode_hist[a][b][c][d]);
    /* truncation: cut points must return 0; undersized dst returns capacity */
    { memset(in,'A',4096); for(size_t i=0;i<4096;i+=3)in[i]='x'+(i%7);
      size_t e=compression_encode_buffer(enc,CAP+65536,in,4096,NULL,COMPRESSION_LZMESH);
      uint8_t *dec=malloc(8192);
      int trunc_zero=0, trunc_tot=0;
      size_t cuts[]={1,5,10,100,500,1000,1500,2000};
      for(int i=0;i<8;i++){ if(cuts[i]>=e)continue; trunc_tot++;
        size_t dd=compression_decode_buffer(dec,4096,enc,cuts[i],NULL,COMPRESSION_LZMESH);
        if(dd==0)trunc_zero++; else printf("TRUNC-NONZERO cut=%zu d=%zu\n",cuts[i],dd); }
      printf("TRUNC %d/%d returned 0\n",trunc_zero,trunc_tot);
      /* undersized */
      size_t dd=compression_decode_buffer(dec,100,enc,e,NULL,COMPRESSION_LZMESH);
      printf("UNDERSIZED cap=100 d=%zu prefix_ok=%d (expect 100,1)\n",dd,dd==100?memcmp(dec,in,100)==0:-1);
      /* corrupt: flip bits, expect 0 or len-with-corrupt (no crash) */
      int cz=0, clen=0;
      for(int t=0;t<20;t++){ uint8_t *mut=malloc(e); memcpy(mut,enc,e); mut[(t*97+3)%e]^=(1<<(t%8));
        size_t d2=compression_decode_buffer(dec,4096,mut,e,NULL,COMPRESSION_LZMESH);
        if(d2==0)cz++; else if(d2==4096)clen++; else printf("CORRUPT-ODD t=%d d=%zu\n",t,d2);
        free(mut); }
      printf("CORRUPT zero=%d len4096=%d /20\n",cz,clen);
      free(dec); }
    free(in); free(enc);
    return 0;
}
