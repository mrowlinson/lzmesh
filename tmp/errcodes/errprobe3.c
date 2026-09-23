/* errprobe3 — trailing+oversize, enc tiny sweep full dumps.
 * Build: xcrun clang -g -O0 -o errprobe3 errprobe3.c -lcompression
 */
#include <compression.h>
#include <errno.h>
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint64_t fnv1a64(const uint8_t*b,size_t n){uint64_t h=14695981039346656037ULL;for(size_t i=0;i<n;i++){h^=b[i];h*=1099511628211ULL;}return h;}
static size_t chg(const uint8_t*b,size_t n,uint8_t p){size_t c=0;for(size_t i=0;i<n;i++)if(b[i]!=p)c++;return c;}
static void dump(const uint8_t*b,size_t n){for(size_t i=0;i<n;i++)printf("%02x%s",b[i],i+1<n?" ":"");}
int main(void){
    size_t nB=10000; uint8_t *inB=malloc(nB); memset(inB,'A',nB);
    uint8_t *encB=malloc(nB+1024); size_t eB=compression_encode_buffer(encB,nB+1024,inB,nB,NULL,COMPRESSION_LZMESH);
    printf("VALID-B eB=%zu: ",eB); dump(encB,eB); printf("\n");
    /* trailing with oversize dst */
    printf("--- TRAIL-OVERSIZE dst=20000 ---\n");
    {
        uint8_t *s=malloc(eB+1); memcpy(s,encB,eB); s[eB]=0x00;
        uint8_t *d=malloc(20000); memset(d,0xAA,20000);
        errno=0; size_t r=compression_decode_buffer(d,20000,s,eB+1,NULL,COMPRESSION_LZMESH);
        printf("T-OVER1 valid+00 len%zu ret=%zu errno=%d chg=%zu match10000=%d\n",eB+1,r,errno,chg(d,20000,0xAA),r==10000&&memcmp(d,inB,10000)==0);
        free(s); free(d);
        uint8_t *s2=malloc(eB); memcpy(s2,encB,eB-1); s2[eB-1]=0x00;
        uint8_t *d2=malloc(20000); memset(d2,0xAA,20000);
        errno=0; size_t r2=compression_decode_buffer(d2,20000,s2,eB,NULL,COMPRESSION_LZMESH);
        printf("T-OVER2 END->00 len%zu ret=%zu errno=%d chg=%zu\n",eB,r2,errno,chg(d2,20000,0xAA));
        free(s2); free(d2);
        /* END->FE with oversize */
        uint8_t *s3=malloc(eB); memcpy(s3,encB,eB-1); s3[eB-1]=0xfe;
        uint8_t *d3=malloc(20000); memset(d3,0xAA,20000);
        errno=0; size_t r3=compression_decode_buffer(d3,20000,s3,eB,NULL,COMPRESSION_LZMESH);
        printf("T-OVER3 END->FE len%zu ret=%zu errno=%d chg=%zu\n",eB,r3,errno,chg(d3,20000,0xAA));
        free(s3); free(d3);
        /* valid + ff (extra END) oversize */
        uint8_t *s4=malloc(eB+1); memcpy(s4,encB,eB); s4[eB]=0xff;
        uint8_t *d4=malloc(20000); memset(d4,0xAA,20000);
        errno=0; size_t r4=compression_decode_buffer(d4,20000,s4,eB+1,NULL,COMPRESSION_LZMESH);
        printf("T-OVER4 valid+ff len%zu ret=%zu errno=%d chg=%zu\n",eB+1,r4,errno,chg(d4,20000,0xAA));
        free(s4); free(d4);
    }
    /* enc tiny sweep 0..27 full dumps */
    printf("--- ENC-SWEEP inB=10000 want=%zu ---\n",eB);
    for(size_t c=0;c<=eB+1;c++){
        uint8_t *d=NULL; if(c){d=malloc(c); memset(d,0xBB,c);}
        errno=0; size_t r=compression_encode_buffer(d,c,inB,nB,NULL,COMPRESSION_LZMESH); int er=errno;
        size_t cc=c?chg(d,c,0xBB):0;
        int pre=0; if(c<=eB&&c>0) pre=(memcmp(d,encB,c)==0);
        /* also compare to raw prefix? raw would be 00 10 27 00 00 41... */
        printf("ENC-CAP%zu ret=%zu errno=%d chg=%zu is_valid_prefix=%d full:",c,r,er,cc,pre);
        if(c){dump(d,c);} else printf("(null)");
        printf("\n");
        free(d);
    }
    /* raw trunc partial vs compressed untouched confirm */
    printf("--- RAW-TRUNC-PARTIAL ---\n");
    {
        /* VALID-1: 00 01 00 00 00 41 ff (7B). Trunc to 6 (missing END): raw complete but no END. */
        uint8_t v1[7]={0x00,0x01,0x00,0x00,0x00,0x41,0xff};
        uint8_t *d=malloc(16); memset(d,0xAA,16);
        errno=0; size_t r=compression_decode_buffer(d,16,v1,6,NULL,COMPRESSION_LZMESH);
        printf("RAW-NOEND len6 ret=%zu errno=%d chg=%zu b0=%02x\n",r,errno,chg(d,16,0xAA),d[0]);
        free(d);
        /* raw trunc mid-data: len5 (header only, no data) */
        uint8_t *d2=malloc(16); memset(d2,0xAA,16);
        errno=0; size_t r2=compression_decode_buffer(d2,16,v1,5,NULL,COMPRESSION_LZMESH);
        printf("RAW-NODATA len5 ret=%zu errno=%d chg=%zu\n",r2,errno,chg(d2,16,0xAA));
        free(d2);
    }
    printf("DONE3\n");
    return 0;
}
