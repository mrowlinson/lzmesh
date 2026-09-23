/* ceilingsrc8 probe: own harness. enc + walk + footer + sum/tot + tokdump.
 * build: xcrun clang -g -O0 -o probe probe.c -lcompression
 * usage: ./probe <level 0|1|5|9> <infile> <outlz> [--dump]
 * No code shared with sibling tracks; derived from 02 Part A fields only.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint32_t u32le(const uint8_t *p){return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);}
static uint32_t u16le(const uint8_t *p){return (uint32_t)p[0]|((uint32_t)p[1]<<8);}
static size_t r32(size_t x){return (x+31)&~(size_t)31;}

static uint8_t *readfile(const char *path, size_t *out_n){
    FILE *f=fopen(path,"rb");
    if(!f){perror(path);exit(2);}
    fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *b=malloc(n?n:1);
    if(n>0 && fread(b,1,n,f)!=(size_t)n){perror("fread");exit(2);}
    fclose(f); *out_n=n; return b;
}

/* decode_len walk over RAW lens array; returns value, advances *c, counts bytes used */
static long dec_len_walk(long sh, long esc, const uint8_t *lens, size_t lenn, size_t *c, int *used){
    *used=0;
    if(sh!=esc) return sh;
    if(*c>=lenn) return -1;
    unsigned e=lens[(*c)++]; (*used)++;
    if(e==255){
        if(*c+4>lenn) return -1;
        uint32_t v=u32le(lens+*c); *c+=4; *used+=4;
        return esc+(long)v;
    }
    return esc+(long)e;
}

int main(int argc, char **argv){
    if(argc<4){fprintf(stderr,"usage: %s <level> <in> <outlz> [--dump]\n",argv[0]);return 2;}
    int level=atoi(argv[1]);
    int dump=(argc>4&&strcmp(argv[4],"--dump")==0);
    size_t n=0; uint8_t *in=readfile(argv[2],&n);
    size_t cap=n+1024;
    uint8_t *enc=malloc(cap?cap:1);
    compression_algorithm sel=(compression_algorithm)(0xE00|level);
    size_t e=compression_encode_buffer(enc,cap,in,n,NULL,sel);
    if(e==0){printf("n=%zu level=%d ENCFAIL cap=%zu\n",n,level,cap);return 1;}
    FILE *f=fopen(argv[3],"wb"); fwrite(enc,1,e,f); fclose(f);
    /* roundtrip */
    uint8_t *dec=malloc(n?n:1);
    size_t d=compression_decode_buffer(dec,n,enc,e,NULL,sel);
    int match=(d==n&&(n==0||memcmp(in,dec,n)==0));
    /* walk */
    size_t pos=0; int nb=0; long dssum=0; int walkerr=0;
    static const long BUD[3]={16384,32768,62448};
    printf("n=%zu level=%d enc=%zu roundtrip=%d\n",n,level,e,match);
    while(pos<e){
        uint8_t tag=enc[pos];
        if(tag==0xFF){ printf("end pos=%zu trail=%zu\n",pos,e-pos-1); pos++; break; }
        else if(tag==0x00){
            if(pos+5>e){walkerr=1;break;}
            uint32_t ds=u32le(enc+pos+1);
            printf("b%d RAW ds=%u blen=%u\n",nb,ds,5+ds);
            dssum+=ds; pos+=5+ds; nb++;
        } else if(tag==0x01){
            if(pos+9>e){walkerr=1;break;}
            uint32_t ds=u32le(enc+pos+1);
            uint32_t bo=u16le(enc+pos+5), fo=u16le(enc+pos+7);
            if(pos+fo+10>e){walkerr=1;break;}
            const uint8_t *fp=enc+pos+fo;
            uint32_t flags=u16le(fp), tc=u16le(fp+2), lc=u16le(fp+4),
                     litc=u16le(fp+6), dc=u16le(fp+8);
            int m0=flags&7,m1=(flags>>3)&7,m2=(flags>>6)&7,m3=(flags>>9)&7;
            long sum=(long)tc+lc+litc+5L*dc;
            /* tot: count COMP blocks only for budget index */
            long tot=(long)(r32(4*(size_t)dc)+r32(dc)+r32(lc)+r32(litc)+r32(tc)+2576);
            printf("b%d COMP ds=%u bo=%u fo=%u blen=%u flags=0x%04x modes=%d%d%d%d tc=%u lc=%u litc=%u dc=%u sum=%ld tot=%ld\n",
                nb,ds,bo,fo,fo+10,flags,m0,m1,m2,m3,tc,lc,litc,dc,sum,tot);
            if(dump){
                /* byte-region cursor in substream order */
                const uint8_t *br=enc+pos+9; size_t brlen=bo>=9?bo-9:0;
                size_t cur=0;
                const uint8_t *litp=NULL,*tokp=NULL,*lenp=NULL; size_t litn=0,tokn=0,lenn=0;
                int litr=0,tokr=0,lenr=0; uint8_t litrv=0,tokrv=0,lenrv=0;
                uint32_t counts[4]={litc,tc,lc,dc};
                int modes[4]={m0,m1,m2,m3};
                for(int s=0;s<4;s++){
                    if(modes[s]==0){ /* RAW */
                        if(s==0){litp=br+cur;litn=counts[s];}
                        if(s==1){tokp=br+cur;tokn=counts[s];}
                        if(s==2){lenp=br+cur;lenn=counts[s];}
                        cur+=counts[s];
                    } else if(modes[s]==1){ /* REPEAT */
                        uint8_t v=cur<brlen?br[cur]:0; cur+=1;
                        if(s==0){litrv=v;litr=1;litn=counts[s];}
                        if(s==1){tokrv=v;tokr=1;tokn=counts[s];}
                        if(s==2){lenrv=v;lenr=1;lenn=counts[s];}
                    }
                }
                printf("  brlen=%zu used=%zu %s\n",brlen,cur,cur<=brlen?"ok":"OVER");
                if(tokp||tokr){
                    if(tokn<=16){
                        printf("  toks:");
                        for(size_t i=0;i<tokn;i++) printf(" %02x",tokr?tokrv:tokp[i]);
                        printf("\n");
                    } else {
                        printf("  toks[%zu]:",tokn);
                        for(int i=0;i<4;i++) printf(" %02x",tokr?tokrv:tokp[i]);
                        printf(" ...");
                        for(size_t i=tokn-4;i<tokn;i++) printf(" %02x",tokr?tokrv:tokp[i]);
                        printf("\n");
                    }
                } else printf("  toks: HUFFMAN tc=%u\n",tc);
                if(lenp||lenr){
                    if(lenn<=24){
                        printf("  lens:");
                        for(size_t i=0;i<lenn;i++) printf(" %02x",lenr?lenrv:lenp[i]);
                        printf("\n");
                    } else {
                        printf("  lens[%zu]:",lenn);
                        for(int i=0;i<8;i++) printf(" %02x",lenr?lenrv:lenp[i]);
                        printf(" ...");
                        for(size_t i=lenn-8;i<lenn;i++) printf(" %02x",lenr?lenrv:lenp[i]);
                        printf("\n");
                    }
                } else printf("  lens: HUFFMAN lc=%u\n",lc);
                /* token walk if toks+lens both material (RAW/REPEAT) */
                if((tokp||tokr)&&(lenp||lenr)){
                    /* expand REPEAT lens to array for walk */
                    uint8_t *la=NULL;
                    const uint8_t *L=lenp; size_t Ln=lenn;
                    if(lenr){la=malloc(lenn?lenn:1);memset(la,lenrv,lenn);L=la;}
                    size_t c=0; long litpos=0;
                    for(size_t i=0;i<tokn;i++){
                        uint8_t t=tokr?tokrv:tokp[i];
                        int ls=(t>>6)&3, nd=(t>>5)&1;
                        long lim=nd?31:7, lsh=nd?(t&31):(t&7);
                        int rep=nd?4:((t>>3)&3);
                        int u1=0,u2=0;
                        long lr=dec_len_walk(ls,3,L,Ln,&c,&u1);
                        long mc=dec_len_walk(lsh,lim,L,Ln,&c,&u2);
                        int show=(tokn<=16)||i<2||i+2>=tokn;
                        if(show) printf("  t%zu %02x lit=%ld lc1=%d mc=%ld(len%ld) lc2=%d %s cost=%ld\n",
                            i,t,lr,u1,mc,mc+2,u2,nd?"new":"rep",lr+u1+u2+1+(nd?5:0));
                        else if(i==2) printf("  ...\n");
                        litpos+=lr;
                    }
                    printf("  lencur=%zu/%zu\n",c,Ln);
                    free(la);
                }
            }
            dssum+=ds; pos+=fo+10; nb++;
        } else { printf("BADTAG 0x%02x at %zu\n",tag,pos); walkerr=1; break; }
        if(nb>40){printf("TOOLIMIT\n");walkerr=1;break;}
    }
    printf("dssum=%ld %s walkerr=%d\n",dssum,dssum==(long)n?"OK":"MISMATCH",walkerr);
    /* per-COMP-block budget/overshoot (COMP index order) */
    pos=0; nb=0; int ci=0;
    while(pos<e){
        uint8_t tag=enc[pos];
        if(tag==0xFF) break;
        else if(tag==0x00){ pos+=5+u32le(enc+pos+1); nb++; }
        else if(tag==0x01){
            uint32_t fo=u16le(enc+pos+7); const uint8_t *fp=enc+pos+fo;
            uint32_t tc=u16le(fp+2), lc=u16le(fp+4), litc=u16le(fp+6), dc=u16le(fp+8);
            long sum=(long)tc+lc+litc+5L*dc;
            long b=BUD[ci<2?ci:2];
            /* is-final: no block at all after? scan ahead */
            size_t q=pos+fo+10; int more=0;
            while(q<e){ uint8_t t2=enc[q];
                if(t2==0xFF) break;
                else if(t2==0x00){more=1;break;}
                else if(t2==0x01){more=1;break;} else break; }
            printf("over b%d ci%d sum=%ld budget=%ld over=%+ld %s\n",nb,ci,sum,b,sum-b,more?"full":"FINAL");
            pos+=fo+10; nb++; ci++;
        } else break;
    }
    return (match&&!walkerr&&dssum==(long)n)?0:1;
}
