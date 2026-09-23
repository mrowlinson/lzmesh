#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#include <errno.h>
#include <time.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static double now_s(void){
    struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t);
    return t.tv_sec + t.tv_nsec*1e-9;
}

int main(int argc, char **argv){
    if(argc<2){ fprintf(stderr,"usage: %s <bytes> [pattern 0=zeros 1=A]\n",argv[0]); return 2; }
    size_t n = strtoull(argv[1],NULL,0);
    int pat = argc>2?atoi(argv[2]):1;
    printf("encode_big n=%zu (%.3f GiB) pat=%d\n",n,(double)n/1073741824.0,pat);
    printf("enc_scratch=%zu dec_scratch=%zu\n",
        compression_encode_scratch_buffer_size(COMPRESSION_LZMESH),
        compression_decode_scratch_buffer_size(COMPRESSION_LZMESH));
    /* mmap input anonymous */
    uint8_t *in = mmap(NULL,n,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANON,-1,0);
    if(in==MAP_FAILED){ printf("input mmap FAIL errno=%d %s\n",errno,strerror(errno)); return 3; }
    printf("input mmap ok %p\n",in);
    double t0=now_s();
    if(pat==0) memset(in,0,n);
    else memset(in,'A',n);
    double t1=now_s();
    printf("fill done %.2fs\n",t1-t0);
    /* dst: worst case n+6 per spec for raw fallback, but cap to n+1024 */
    size_t dst_cap = n+1024;
    /* guard: don't mmap absurd if n near SIZE_MAX */
    if(dst_cap < n){ printf("dst cap overflow\n"); munmap(in,n); return 4; }
    uint8_t *dst = mmap(NULL,dst_cap,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANON,-1,0);
    if(dst==MAP_FAILED){ printf("dst mmap FAIL errno=%d %s (cap %zu)\n",errno,strerror(errno),dst_cap); munmap(in,n); return 5; }
    printf("dst mmap ok cap=%zu (%.3f GiB)\n",dst_cap,(double)dst_cap/1073741824.0);
    double te0=now_s();
    size_t e = compression_encode_buffer(dst,dst_cap,in,n,NULL,COMPRESSION_LZMESH);
    double te1=now_s();
    printf("ENCODE n=%zu -> %zu (ratio %.4f) time %.2fs %s\n",n,e,
        n? (double)e/(double)n:0, te1-te0, e?"OK":"ZERO");
    if(e>0){
        printf("first bytes: %02x %02x %02x %02x %02x | last: %02x\n",
            dst[0],e>1?dst[1]:0,e>2?dst[2]:0,e>3?dst[3]:0,e>4?dst[4]:0,dst[e-1]);
        /* walk first block header only, no full walk over GB stream here */
        if(dst[0]==0x00||dst[0]==0x01){
            uint32_t ds=((uint32_t)dst[1])|((uint32_t)dst[2]<<8)|((uint32_t)dst[3]<<16)|((uint32_t)dst[4]<<24);
            printf("block0 tag=%02x ds=%u\n",dst[0],ds);
        }
    }
    munmap(dst,dst_cap);
    munmap(in,n);
    return 0;
}
