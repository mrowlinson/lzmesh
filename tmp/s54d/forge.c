/* forge.c — mutate footer counts upward on real blocks, observe decode.
 * Usage: ./forge <enc_file> <block_index(comp-only)> <d_tok> <d_len> <d_lit> <d_dist>
 *   Adds deltas (signed ints, saturate at 0xFFFF) to the 4 counts of the Nth
 *   compressed block (0-based among compressed blocks), then decodes.
 * Prints: orig counts+scratch, forged counts+scratch, S4.2.e violation flag,
 *   C8-C12 flags, decode return, first-diff info.
 * Also supports mode: ./forge <enc_file> scan — decode orig + report per-block scratch.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint32_t u32le(const uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint32_t u16le(const uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8); }
static void w16le(uint8_t *p, uint32_t v){ p[0]=v&0xFF; p[1]=(v>>8)&0xFF; }
static size_t r32(size_t x){ return (x+31)&~(size_t)31; }
static size_t scratch_of(uint32_t tok,uint32_t lenc,uint32_t litc,uint32_t distc){
    return r32((size_t)4*distc)+r32(distc)+r32(lenc)+r32(litc)+r32(tok)+2576;
}
static long sat_add(uint32_t base, long d){
    long v=(long)base+d; if(v<0)v=0; if(v>0xFFFF)v=0xFFFF; return v;
}

int main(int argc, char **argv){
    if(argc<3){ fprintf(stderr,"usage: %s <enc> scan | <enc> <cidx> <dtok> <dlen> <dlit> <ddist> [dst_size_override]\n",argv[0]); return 2; }
    FILE *f=fopen(argv[1],"rb"); if(!f){perror("fopen");return 2;}
    fseek(f,0,SEEK_END); long el=ftell(f); fseek(f,0,SEEK_SET);
    size_t enc_n=(size_t)el;
    uint8_t *enc=malloc(enc_n); fread(enc,1,enc_n,f); fclose(f);
    /* walk to find compressed blocks + total decoded */
    size_t pos=0; size_t total=0;
    size_t cpos[4096]; int ncomp=0;
    while(pos<enc_n){
        uint8_t tag=enc[pos];
        if(tag==0xFF) break;
        else if(tag==0x00){ uint32_t ds=u32le(enc+pos+1); total+=ds; pos+=5+ds; }
        else if(tag==0x01){
            uint32_t ds=u32le(enc+pos+1); uint32_t fo=u16le(enc+pos+7);
            if(ncomp<4096) cpos[ncomp]=pos; ncomp++;
            total+=ds; pos+=(size_t)fo+10;
        } else break;
    }
    if(argc==3 && !strcmp(argv[2],"scan")){
        /* decode orig with exact size */
        uint8_t *dec=malloc(total?total:1);
        size_t r=compression_decode_buffer(dec,total?total:1,enc,enc_n,NULL,(compression_algorithm)0xE05);
        printf("ORIG total=%zu enc=%zu ncomp=%d dec_ret=%zu ok=%d\n",total,enc_n,ncomp,r,(r==total));
        for(int i=0;i<ncomp;i++){
            size_t p=cpos[i];
            uint32_t ds=u32le(enc+p+1); uint32_t fo=u16le(enc+p+7);
            uint8_t *fp=enc+p+fo;
            uint32_t tok=u16le(fp+2),lenc=u16le(fp+4),litc=u16le(fp+6),distc=u16le(fp+8);
            size_t sc=scratch_of(tok,lenc,litc,distc);
            printf("CBLOCK cidx=%d pos=%zu ds=%u tok=%u len=%u lit=%u dist=%u scratch=%zu viol=%d\n",
                i,p,ds,tok,lenc,litc,distc,sc,(sc>65536));
        }
        free(enc); free(dec); return 0;
    }
    if(argc<7){ fprintf(stderr,"need cidx + 4 deltas\n"); return 2; }
    int cidx=atoi(argv[2]);
    long dtok=atol(argv[3]), dlen=atol(argv[4]), dlit=atol(argv[5]), ddist=atol(argv[6]);
    size_t dst_sz=total;
    if(argc>=8) dst_sz=(size_t)atol(argv[7]);
    if(cidx<0||cidx>=ncomp){ printf("cidx %d out of range ncomp=%d\n",cidx,ncomp); return 2; }
    size_t p=cpos[cidx];
    uint32_t ds=u32le(enc+p+1); uint32_t fo=u16le(enc+p+7);
    uint8_t *fp=enc+p+fo;
    uint32_t tok0=u16le(fp+2),len0=u16le(fp+4),lit0=u16le(fp+6),dis0=u16le(fp+8);
    size_t sc0=scratch_of(tok0,len0,lit0,dis0);
    uint32_t tok1=(uint32_t)sat_add(tok0,dtok), len1=(uint32_t)sat_add(len0,dlen),
             lit1=(uint32_t)sat_add(lit0,dlit), dis1=(uint32_t)sat_add(dis0,ddist);
    size_t sc1=scratch_of(tok1,len1,lit1,dis1);
    size_t sum1=(size_t)len1+lit1+tok1+(size_t)5*dis1;
    int c8=(tok1!=0), c9=(tok1<=ds), c10=(len1<=ds), c11=(lit1<=ds), c12=(dis1<=tok1);
    w16le(fp+2,tok1); w16le(fp+4,len1); w16le(fp+6,lit1); w16le(fp+8,dis1);
    uint8_t *dec=malloc(dst_sz?dst_sz:1);
    memset(dec,0xCC,dst_sz?dst_sz:1);
    size_t r=compression_decode_buffer(dec,dst_sz?dst_sz:1,enc,enc_n,NULL,(compression_algorithm)0xE05);
    printf("FORGE cidx=%d ds=%u orig(t=%u,l=%u,li=%u,d=%u,sc=%zu) -> new(t=%u,l=%u,li=%u,d=%u,sc=%zu,viol=%d) sum=%zu sum16=%zu c8=%d c9=%d c10=%d c11=%d c12=%d dst=%zu ret=%zu\n",
        cidx,ds,tok0,len0,lit0,dis0,sc0,tok1,len1,lit1,dis1,sc1,(sc1>65536),sum1,sum1/16,c8,c9,c10,c11,c12,dst_sz,r);
    if(r>0 && r<=256){ printf("  dec_head:"); for(size_t i=0;i<(r<16?r:16);i++) printf(" %02x",dec[i]); printf("\n"); }
    free(enc); free(dec); return 0;
}
