#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#include <errno.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint32_t rd32le(const uint8_t *p){return p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24);}
static void wr32le(uint8_t *p,uint32_t v){p[0]=v;p[1]=v>>8;p[2]=v>>16;p[3]=v>>24;}
int main(int argc,char**argv){
    if(argc<2){fprintf(stderr,"usage: %s <n>\n",argv[0]);return 2;}
    size_t n=strtoull(argv[1],NULL,0);
    printf("biground n=%zu (0x%zX)\n",n,n);
    uint8_t *in=mmap(NULL,n,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANON,-1,0);
    if(in==MAP_FAILED){printf("in mmap fail %d\n",errno);return 3;}
    memset(in,'A',n);
    size_t dc=n+1024;
    uint8_t *enc=mmap(NULL,dc,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANON,-1,0);
    if(enc==MAP_FAILED){printf("enc mmap fail\n");munmap(in,n);return 4;}
    size_t e=compression_encode_buffer(enc,dc,in,n,NULL,COMPRESSION_LZMESH);
    printf("enc %zu -> %zu\n",n,e);
    if(e==0){munmap(in,n);munmap(enc,dc);return 0;}
    printf("enc hex (%zu):",e);
    for(size_t i=0;i<e&&i<64;i++) printf(" %02x",enc[i]);
    printf("\n");
    if(e>9) printf("blk0 tag=%02x ds=%u\n",enc[0],rd32le(enc+1));
    /* save enc to file */
    char path[256]; snprintf(path,sizeof path,
        "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/maxsize/enc_%zu.bin",n);
    FILE *f=fopen(path,"wb"); if(f){fwrite(enc,1,e,f);fclose(f);printf("saved %s\n",path);}
    /* decode back */
    uint8_t *dec=mmap(NULL,n,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANON,-1,0);
    if(dec==MAP_FAILED){printf("dec mmap fail\n");munmap(in,n);munmap(enc,dc);return 5;}
    size_t d=compression_decode_buffer(dec,n,enc,e,NULL,COMPRESSION_LZMESH);
    printf("dec -> %zu (expect %zu) %s\n",d,n,d==n?"OK":"MISMATCH");
    if(d==n){
        int ok=(dec[0]=='A'&&dec[n-1]=='A'&&dec[n/2]=='A');
        printf("spot check %s\n",ok?"OK":"FAIL");
        /* full memcmp? 2GB memcmp ~0.5s, do it */
        int eq=(memcmp(in,dec,n)==0);
        printf("full memcmp %s\n",eq?"MATCH":"DIFF");
    }
    /* forged variants on this huge block, dst cap = n (true) + also n+16 generous? */
    /* Use same dec buffer (size n) for forged; for forged>n, cap<n? Actually cap=n < forged huge? */
    /* For ladder: forge ds, decode with cap=n (true size, generous for true but smaller than forged oversize) */
    {
        uint32_t true_ds = e>5?rd32le(enc+1):0;
        uint32_t lad[]={0x7FFFFFFEUL,0x7FFFFFFFUL,0x80000000UL,0x80000001UL,0xFFFFFFFEUL,0xFFFFFFFFUL,0x80000005UL};
        uint8_t *fe=malloc(e); memcpy(fe,enc,e);
        for(size_t i=0;i<sizeof lad/sizeof lad[0];i++){
            memcpy(fe,enc,e); wr32le(fe+1,lad[i]);
            /* need fresh dst? reuse dec, but must not rely on stale; memset first 16? */
            size_t r=compression_decode_buffer(dec,n,fe,e,NULL,COMPRESSION_LZMESH);
            printf("forge true=%u -> 0x%08X cap=%zu -> %zu%s\n",true_ds,lad[i],n,r,r==0?" ZERO":"");
        }
        /* near-true: true-1,true,true+1 (if true near 2GB) */
        uint32_t near[]={true_ds-1,true_ds,true_ds+1};
        for(int i=0;i<3;i++){
            memcpy(fe,enc,e); wr32le(fe+1,near[i]);
            size_t r=compression_decode_buffer(dec,n,fe,e,NULL,COMPRESSION_LZMESH);
            printf("near true=%u -> %u (0x%08X) cap=%zu -> %zu%s\n",true_ds,near[i],near[i],n,r,r==0?" ZERO":"");
        }
        free(fe);
    }
    munmap(in,n);munmap(enc,dc);munmap(dec,n);
    return 0;
}
