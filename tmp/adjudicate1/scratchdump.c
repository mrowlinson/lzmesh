#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint64_t rng; static uint64_t rnd(void){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}
int main(int argc,char**argv){
    const char *corpus=argv[1]; size_t n=(size_t)atoll(argv[2]); unsigned seed=atoi(argv[3]);
    uint8_t *in=malloc(n),*enc=malloc(n+100000),*dec=malloc(n+1000);
    uint8_t *scr=malloc(65536);
    rng=seed;
    if(!strcmp(corpus,"alpha4")){for(size_t i=0;i<n;i++) in[i]=(uint8_t)(rnd()%4+0x40);}
    else if(!strcmp(corpus,"alpha16")){for(size_t i=0;i<n;i++) in[i]=(uint8_t)(rnd()%16+0x40);}
    else if(!strcmp(corpus,"A64k")){memset(in,'A',n);}
    else if(!strcmp(corpus,"rand16")){for(size_t i=0;i<n;i++) in[i]=(uint8_t)rnd();}
    size_t e=compression_encode_buffer(enc,n+100000,in,n,NULL,(compression_algorithm)0xE05);
    printf("corpus=%s n=%zu seed=%u e=%zu\n",corpus,n,seed,e);
    memset(scr,0xCC,65536);
    size_t d=compression_decode_buffer(dec,n,enc,e,scr,(compression_algorithm)0xE05);
    printf("dec=%zu match=%d\n",d,memcmp(in,dec,n)==0);
    /* HEAD [0..27] */
    printf("HEAD16:"); for(int i=0;i<16;i++) printf(" %02x",scr[i]); printf("\n");
    printf("HEADu32:"); for(int i=0;i<8;i++){uint32_t v=scr[4*i]|scr[4*i+1]<<8|scr[4*i+2]<<16|scr[4*i+3]<<24;printf(" %u",v);} printf("\n");
    /* changed extents (vs 0xCC): coarse runs */
    size_t mx=0; for(size_t i=65536;i>0;i--) if(scr[i-1]!=0xCC){mx=i;break;}
    printf("max_touched=%zu\n",mx);
    /* gap scan: longest untouched run inside [0,mx) */
    size_t best=0,bs=0,cs=0,cl=0;
    for(size_t i=0;i<mx;i++){ if(scr[i]==0xCC){ if(cl==0)cs=i; cl++; } else { if(cl>best){best=cl;bs=cs;} cl=0; } }
    if(cl>best){best=cl;bs=cs;}
    printf("biggest_gap=[%zu..%zu] len=%zu\n",bs,bs+best-1,best);
    /* tail 512 at end? check ramp 88..255 */
    /* echo scan: find 0x41 and 0x07 */
    if(!strcmp(corpus,"A64k")){ printf("echo41@"); for(size_t i=0;i<256;i++) if(scr[i]==0x41)printf("%zu ",i); printf("\necho07@"); for(size_t i=0;i<256;i++) if(scr[i]==0x07)printf("%zu ",i); printf("\n"); }
    char fn[256]; snprintf(fn,sizeof fn,"scratch_%s_%zu_%u.bin",corpus,n,seed);
    FILE*f=fopen(fn,"wb");fwrite(scr,1,65536,f);fclose(f);
    printf("wrote %s\n",fn);
    return 0;
}
