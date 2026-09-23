/* f1analyze.c — dissect F1 raw-first ZLIB false-accept (own harness) */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define ALG5 ((compression_algorithm)0xE05)
#define ALG_Z ((compression_algorithm)0x205)
static uint32_t xs(uint32_t*s){uint32_t x=*s;x^=x<<13;x^=x>>17;x^=x<<5;*s=x;return x;}
static uint32_t r32(const uint8_t*p){return p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);}
static uint16_t r16(const uint8_t*p){return p[0]|(p[1]<<8);}
static void gen_alpha(uint8_t*d,size_t n,int alpha,uint32_t seed){uint32_t st=seed;for(size_t i=0;i<n;i++){uint32_t v=xs(&st);d[i]=(alpha>=256)?(uint8_t)(v>>9):(uint8_t)((v>>7)%alpha);}}
int main(void){
    size_t sn=327680;uint8_t*src=malloc(sn);
    gen_alpha(src,64*1024,256,0x1111u);gen_alpha(src+64*1024,sn-64*1024,16,0x2222u);
    size_t ecap=sn+300000;uint8_t*enc=malloc(ecap);
    size_t en=compression_encode_buffer(enc,ecap,src,sn,NULL,ALG5);
    printf("F1 sn=%zu en=%zu\n",sn,en);
    /* walk */
    size_t pos=0;int nb=0;
    size_t blkoff[16];size_t blklen[16];int blktag[16];uint32_t blkds[16];
    while(1){
        uint8_t t=enc[pos];
        if(t==0xFF){printf(" walk nb=%d END at %zu\n",nb,pos);break;}
        if(t==0x00){uint32_t ds=r32(enc+pos+1);blkoff[nb]=pos;blklen[nb]=5+(size_t)ds;blktag[nb]=t;blkds[nb]=ds;printf(" blk%d raw ds=%u off=%zu len=%zu\n",nb,ds,pos,(size_t)5+ds);pos+=5+(size_t)ds;nb++;}
        else if(t==0x01){uint32_t ds=r32(enc+pos+1);uint16_t fo=r16(enc+pos+7);blkoff[nb]=pos;blklen[nb]=(size_t)fo+10;blktag[nb]=t;blkds[nb]=ds;printf(" blk%d comp ds=%u off=%zu len=%zu\n",nb,ds,pos,(size_t)fo+10);pos+=(size_t)fo+10;nb++;}
        else{printf(" bad tag\n");break;}
    }
    /* ZLIB decode */
    size_t dcap=4*1024*1024;uint8_t*dec=malloc(dcap);memset(dec,0xEE,dcap);
    size_t dr=compression_decode_buffer(dec,dcap,enc,en,NULL,ALG_Z);
    printf("ZLIB ret=%zu\n",dr);
    size_t pre=0;while(pre<dr&&pre<sn&&dec[pre]==src[pre])pre++;
    printf("prefix=%zu (blk0ds+blk1ds=%u)\n",pre,blkds[0]+blkds[1]);
    /* check staged copy hypothesis */
    /* stage0: out[0..16385) vs enc[5..16390) */
    size_t eq0=0;while(eq0<blkds[0]&&dec[eq0]==enc[5+eq0])eq0++;
    printf("stage0: out[0..%u) vs enc[5..%zu): match=%zu/%u\n",blkds[0],(size_t)5+blkds[0],eq0,blkds[0]);
    /* stage1: out[16385..49153) vs enc[16395..49163)? blk1 data starts blkoff[1]+5 */
    size_t b1d=blkoff[1]+5;size_t eq1=0;while(eq1<blkds[1]&&dec[blkds[0]+eq1]==enc[b1d+eq1])eq1++;
    printf("stage1: out[%u..%u) vs enc[%zu..%zu): match=%zu/%u\n",blkds[0],blkds[0]+blkds[1],b1d,b1d+blkds[1],eq1,blkds[1]);
    /* stage2: out[49153..92794) vs enc[49168..92809)? blk2 data starts blkoff[2]+5 */
    size_t b2d=blkoff[2]+5;size_t s2len=dr-(blkds[0]+blkds[1]);
    size_t eq2=0;while(eq2<s2len&&dec[blkds[0]+blkds[1]+eq2]==enc[b2d+eq2])eq2++;
    printf("stage2: out[%u..%zu) len=%zu vs enc[%zu..%zu): match=%zu/%zu (blk2ds=%u)\n",
        blkds[0]+blkds[1],dr,s2len,b2d,b2d+s2len,eq2,s2len,blkds[2]);
    /* what is next deflate header after stage2? offset b2d+s2len */
    size_t nx=b2d+s2len;
    printf("next offset after stage2: %zu (en=%zu) byte=0x%02x BFINAL=%d BTYPE=%d\n",
        nx,en,nx<en?enc[nx]:0xEE,nx<en?(enc[nx]&1):-1,nx<en?((enc[nx]>>1)&3):-1);
    if(nx+5<en)printf("  next5: %02x %02x %02x %02x %02x\n",enc[nx],enc[nx+1],enc[nx+2],enc[nx+3],enc[nx+4]);
    /* trailing: does ZLIB ignore rest? */
    free(src);free(enc);free(dec);
    return 0;
}
