/* resbits2.c — follow-ups: find HUFFMAN/multi-token blocks, decoded_size small/oversize.
 * Build: xcrun clang -g -O0 -o resbits2 resbits2.c -lcompression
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
static uint8_t *g_dec=NULL; static size_t gcap=0;
static size_t trydec(const uint8_t *s,size_t sl,size_t dc,const uint8_t *o,size_t ol,int *m,long *fd){
    if(dc>gcap){ free(g_dec); g_dec=malloc(dc?dc:1); gcap=dc; }
    memset(g_dec,0xCC,dc?dc:1);
    size_t r=compression_decode_buffer(g_dec,dc,s,sl,NULL,COMPRESSION_LZMESH);
    *m=0;*fd=-1;
    if(r==ol&&ol<=dc&&memcmp(g_dec,o,ol)==0)*m=1;
    else if(r>0){ size_t mm=r<ol?r:ol; if(mm>dc)mm=dc; for(size_t i=0;i<mm;i++)if(g_dec[i]!=o[i]){*fd=(long)i;break;} }
    return r;
}
static void gen_xor(uint8_t *b,size_t n,uint32_t s){ uint32_t x=s; for(size_t i=0;i<n;i++){x^=x<<13;x^=x>>17;x^=x<<5;b[i]=x&0xFF;} }
static void gen_alpha(uint8_t *b,size_t n,int a,uint32_t s){ uint32_t x=s; for(size_t i=0;i<n;i++){x^=x<<13;x^=x>>17;x^=x<<5;b[i]='A'+(x%a);} }
static const char *lorem="Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. ";
static void gen_lorem(uint8_t *b,size_t n){ size_t L=strlen(lorem); for(size_t i=0;i<n;i++)b[i]=lorem[i%L]; }

int main(void){
    struct { const char *nm; size_t len; int kind; } ins[]={
        {"F-lorem-10K",10000,10},{"F-lorem-50K",50000,10},{"F-alpha4-20K",20000,11},
        {"F-alpha16-20K",20000,12},{"F-alpha64-20K",20000,13},{"F-textmix-30K",30000,14},
        {"F-period3-10K",10000,15},{"F-zeros-10K",10000,16},{"F-seq-big-64K",65536,17},
        {"F-abcd-50K",50000,18},
    };
    for(size_t ii=0;ii<sizeof(ins)/sizeof(ins[0]);ii++){
        const char *nm=ins[ii].nm; size_t L=ins[ii].len;
        uint8_t *in=malloc(L);
        if(ins[ii].kind==10) gen_lorem(in,L);
        else if(ins[ii].kind==11) gen_alpha(in,L,4,123);
        else if(ins[ii].kind==12) gen_alpha(in,L,16,456);
        else if(ins[ii].kind==13) gen_alpha(in,L,64,789);
        else if(ins[ii].kind==14){ gen_lorem(in,L/2); gen_alpha(in+L/2,L-L/2,4,999); }
        else if(ins[ii].kind==15) for(size_t i=0;i<L;i++) in[i]="ABC"[i%3];
        else if(ins[ii].kind==16) memset(in,0,L);
        else if(ins[ii].kind==17) for(size_t i=0;i<L;i++) in[i]=(uint8_t)(i&0xFF);
        else for(size_t i=0;i<L;i++) in[i]="ABCD"[i%4];
        size_t cap=L+65536; uint8_t *enc=malloc(cap);
        size_t el=compression_encode_buffer(enc,cap,in,L,NULL,COMPRESSION_LZMESH);
        printf("\n===== %s in=%zu enc=%zu ratio=%.3f =====\n",nm,L,el,L?(double)el/L:0);
        if(!el){printf("encode fail\n");free(in);free(enc);continue;}
        /* walk all blocks, print each footer */
        size_t pos=0;int bi=0;uint64_t sum=0;int npass=1;
        size_t first_cblk=(size_t)-1; uint32_t fdec=0;uint16_t ff1=0,ff2=0;
        while(pos<el){
            uint8_t t=enc[pos];
            if(t==0xFF){ printf(" blk%d@%zu END\n",bi,pos);
                if(pos!=el-1||sum!=L){printf(" WALK-FAIL sum=%llu\n",(unsigned long long)sum);npass=0;} else printf(" WALK-PASS sum=%llu\n",(unsigned long long)sum);
                break; }
            else if(t==0x00){ uint32_t rs=rd32(enc+pos+1); printf(" blk%d@%zu RAW rs=%u\n",bi,pos,rs); sum+=rs; pos+=5+rs; bi++; }
            else if(t==0x01){ uint32_t ds=rd32(enc+pos+1);uint16_t f1=rd16(enc+pos+5),f2=rd16(enc+pos+7);
                if(pos+f2+10>el){printf(" overrun\n");npass=0;break;}
                const uint8_t *fp=enc+pos+f2; uint16_t fl=rd16(fp);
                printf(" blk%d@%zu COMP dec=%u f1=%u f2=%u blen=%u flags=%04x(m%u,%u,%u,%u hi%x) ctok=%u clen=%u clit=%u cdist=%u bitlen=%d bytelen=%d\n",
                    bi,pos,ds,f1,f2,f2+10,fl,fl&7,(fl>>3)&7,(fl>>6)&7,(fl>>9)&7,(fl>>12)&0xF,
                    rd16(fp+2),rd16(fp+4),rd16(fp+6),rd16(fp+8), f2-f1, f1-9);
                if(first_cblk==(size_t)-1){first_cblk=pos;fdec=ds;ff1=f1;ff2=f2;}
                sum+=ds; pos+=f2+10; bi++; if(bi>200)break; }
            else { printf(" BADTAG %02x\n",t); npass=0; break; }
        }
        { int m;long fd; size_t r=trydec(enc,el,L,in,L,&m,&fd);
          printf("B0 ret=%zu match=%d %s\n",r,m,r==0?"REJECT":"ACCEPT"); }
        /* save */
        { char fn[128]; snprintf(fn,sizeof fn,"encode-%s.bin",nm); FILE *f=fopen(fn,"wb"); if(f){fwrite(enc,1,el,f);fclose(f);} }
        /* if has compressed block with HUFFMAN (mode 2) or multitoken, run Task1 subset */
        if(first_cblk!=(size_t)-1){
            uint16_t fl0=rd16(enc+first_cblk+ff2);
            int has_huff=((fl0&7)==2||((fl0>>3)&7)==2||((fl0>>6)&7)==2||((fl0>>9)&7)==2);
            uint16_t tc=rd16(enc+first_cblk+ff2+2);
            printf("first_cblk has_huff=%d token_count=%u\n",has_huff,tc);
            /* Task1 high bits + one reserved-mode per field (value 3 and 7) */
            const char *ids[]={"M-F12","M-F13","M-F14","M-F15","M-FALL-OR"};
            uint16_t mods[]={0x1000,0x2000,0x4000,0x8000,0xF000};
            for(int k=0;k<5;k++){
                uint8_t *b=malloc(el);memcpy(b,enc,el);
                uint8_t *fp=b+first_cblk+ff2; uint16_t f=rd16(fp);
                uint16_t nf=(k<4)?(f^mods[k]):(f|mods[k]); wr16(fp,nf);
                int m;long fd; size_t r=trydec(b,el,L,in,L,&m,&fd);
                printf("VERDICT %s %s ret=%zu match=%d %s flags %04x->%04x\n",nm,ids[k],r,m,r==0?"REJECT":"ACCEPT",f,nf);
                free(b);
            }
            for(int sh=0;sh<=9;sh+=3) for(int v=3;v<=7;v+=4){
                uint8_t *b=malloc(el);memcpy(b,enc,el);
                uint8_t *fp=b+first_cblk+ff2; uint16_t f=rd16(fp);
                uint16_t nf=(f&~(0x7u<<sh))|((uint16_t)(v<<sh)); wr16(fp,nf);
                int m;long fd; size_t r=trydec(b,el,L,in,L,&m,&fd);
                printf("VERDICT %s M-sh%d-v%d ret=%zu match=%d %s %04x->%04x\n",nm,sh,v,r,m,r==0?"REJECT":"ACCEPT",f,nf);
                free(b);
            }
            /* decoded_size small + oversize-dst */
            uint32_t smalls[]={fdec-1,fdec/2,1,2,fdec+1,0x7fffffff};
            const char *snames[]={"DEC-M1","DEC-HALF","DEC-1","DEC-2","DEC-P1","DEC-MAX"};
            for(size_t s=0;s<6;s++){
                if(smalls[s]==0||smalls[s]>=0x80000000u) continue;
                if(s==0&&fdec==0)continue;
                for(int di=0;di<2;di++){
                    size_t dc=di==0?L:(L+4096);
                    uint8_t *b=malloc(el);memcpy(b,enc,el); wr32(b+first_cblk+1,smalls[s]);
                    int m;long fd; size_t r=trydec(b,el,dc,in,L,&m,&fd);
                    printf("VERDICT %s %s-dst%s ret=%zu match=%d fd=%ld %s dec %u->%u\n",nm,snames[s],di==0?"exact":"big",r,m,fd,r==0?"REJECT":"ACCEPT",fdec,smalls[s]);
                    free(b);
                }
            }
            /* token_count muts beyond 0 */
            {
                uint16_t true_tc=rd16(enc+first_cblk+ff2+2);
                uint16_t tcs[]={0,1,(uint16_t)(true_tc+1),(uint16_t)(true_tc>1?true_tc-1:0)};
                const char *tn[]={"TOK0","TOK1","TOK-P1","TOK-M1"};
                for(int t=0;t<4;t++){
                    uint8_t *b=malloc(el);memcpy(b,enc,el); wr16(b+first_cblk+ff2+2,tcs[t]);
                    int m;long fd; size_t r=trydec(b,el,L,in,L,&m,&fd);
                    printf("VERDICT %s %s(%u->%u) ret=%zu match=%d %s\n",nm,tn[t],true_tc,tcs[t],r,m,r==0?"REJECT":"ACCEPT");
                    free(b);
                }
            }
        }
        free(in);free(enc);
    }
    free(g_dec); return 0;
}
