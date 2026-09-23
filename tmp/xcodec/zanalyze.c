/* zanalyze.c — dissect ZLIB false-accept: LZMESH header bits vs deflate stored block */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define ALG5 ((compression_algorithm)0xE05)
#define ALG_Z ((compression_algorithm)0x205)
static uint32_t xs(uint32_t*s){uint32_t x=*s;x^=x<<13;x^=x>>17;x^=x<<5;*s=x;return x;}
static uint32_t r32(const uint8_t*p){return p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);}
static void gen_alpha(uint8_t*d,size_t n,int alpha,uint32_t seed){uint32_t st=seed;for(size_t i=0;i<n;i++){uint32_t v=xs(&st);d[i]=(alpha>=256)?(uint8_t)(v>>9):(uint8_t)((v>>7)%alpha);}}
static void gen_text(uint8_t*d,size_t n){static const char*s="The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs! ";size_t sl=strlen(s);for(size_t i=0;i<n;i++)d[i]=s[i%sl];}
static void gen_run(uint8_t*d,size_t n){memset(d,'A',n);}
/* Parse first 5 bytes as deflate stored block (LSB-first bits):
 * bit0 BFINAL, bits1-2 BTYPE, then align to byte (skip bits3-7), then LEN16 LE, NLEN16 LE.
 * Actually stored: after 3-bit header, skip to byte boundary, then LEN, NLEN.
 * Returns predicted LEN if BTYPE==00 and NLEN==~LEN, else -1.
 */
static long stored_predict(const uint8_t*e,size_t en){
    if(en<5)return -2;
    int bfinal=e[0]&1, btype=(e[0]>>1)&3;
    if(btype!=0)return -1;
    /* skip to byte boundary: header consumed 3 bits, skip 5 bits */
    /* LEN at bytes 1-2, NLEN at bytes 3-4 */
    uint16_t len=e[1]|(e[2]<<8), nlen=e[3]|(e[4]<<8);
    int ok=(uint16_t)(len^nlen)==0xFFFF;
    printf("    stored-parse: BFINAL=%d BTYPE=%d LEN=%u(0x%04x) NLEN=%u(0x%04x) xor=%04x %s\n",
        bfinal,btype,len,len,nlen,nlen,len^nlen,ok?"VALID":"INVALID");
    if(ok)return len;
    return -1;
}
static void one(const char*label,uint8_t*src,size_t sn){
    size_t cap=sn+300000;uint8_t*enc=malloc(cap);
    size_t en=compression_encode_buffer(enc,cap,src,sn,NULL,ALG5);
    if(!en){printf("Z %s ENCFAIL\n",label);free(enc);return;}
    uint32_t ds0=r32(enc+1);
    printf("Z %s sn=%zu en=%zu tag=%02x ds0=%u\n",label,sn,en,enc[0],ds0);
    printf("  LZMESH first16:");for(size_t i=0;i<16&&i<en;i++)printf(" %02x",enc[i]);printf("\n");
    long pred=stored_predict(enc,en);
    /* actual ZLIB decode */
    size_t dcap=4*1024*1024;uint8_t*dec=malloc(dcap);memset(dec,0xEE,dcap);
    size_t dr=compression_decode_buffer(dec,dcap,enc,en,NULL,ALG_Z);
    printf("  ZLIB ret=%zu pred_LEN=%ld en-5=%zu ds0=%u\n",dr,pred,en>=5?en-5:0,ds0);
    if(dr>0&&dr<=dcap){
        printf("  ZLIB out first32:");for(size_t i=0;i<32&&i<dr;i++)printf(" %02x",dec[i]);printf("\n");
        /* compare ZLIB out to LZMESH bytes at offset 5? */
        size_t cm=dr<(en>=5?en-5:0)?dr:(en>=5?en-5:0);
        size_t eq5=0;while(eq5<cm&&dec[eq5]==enc[5+eq5])eq5++;
        printf("  ZLIB out vs LZMESH[5..]: first %zu bytes, match-run=%zu\n",cm,eq5);
        /* compare to LZMESH[0..]? */
        /* check if ZLIB out equals LZMESH payload shifted? */
    }
    free(dec);free(enc);
}
int main(void){
    {size_t n=4096;uint8_t*s=malloc(n);gen_run(s,n);one("RUN-4K",s,n);free(s);}
    {size_t n=262144;uint8_t*s=malloc(n);gen_run(s,n);one("RUN-256K",s,n);free(s);}
    {size_t n=4096;uint8_t*s=malloc(n);gen_text(s,n);one("TEXT-4K",s,n);free(s);}
    {size_t n=262144;uint8_t*s=malloc(n);gen_text(s,n);one("TEXT-256K",s,n);free(s);}
    {size_t n=262144;uint8_t*s=malloc(n);gen_alpha(s,n,16,0x12345678u);one("ALPHA16-256K",s,n);free(s);}
    {size_t n=262144;uint8_t*s=malloc(n);gen_alpha(s,n,8,0x12345678u);one("ALPHA8-256K",s,n);free(s);}
    return 0;
}
