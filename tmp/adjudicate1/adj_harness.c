/* adj_harness.c — own Apple-codec harness, re-derived for adjudication.
 * build: xcrun clang -g -O0 -o adj_harness adj_harness.c -lcompression
 * No LZMESH sources read. Only <compression.h> + own measurements.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint32_t u32le(uint8_t *p){return p[0]|p[1]<<8|p[2]<<16|p[3]<<24;}
static uint16_t u16le(uint8_t *p){return p[0]|p[1]<<8;}

/* deterministic xorshift for own corpora */
static uint64_t rng=0x123456789abcdefULL;
static uint64_t rnd(void){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}

/* walk blocks: print table, return 0 ok / -1 bad */
static int walk(uint8_t *enc, size_t enclen, int verbose){
    size_t pos=0; int nb=0; size_t sum=0;
    while(pos<enclen){
        uint8_t tag=enc[pos];
        if(tag==0xFF){ if(verbose) printf("END@%zu sum=%zu\n",pos,sum); return (pos==enclen-1)?0:-2; }
        else if(tag==0x00){
            if(pos+5>enclen) return -1;
            uint32_t ds=u32le(enc+pos+1);
            if(verbose) printf("blk%d RAW ds=%u @%zu\n",nb,ds,pos);
            sum+=ds; pos+=5+ds; nb++;
        } else if(tag==0x01){
            if(pos+9>enclen) return -1;
            uint32_t ds=u32le(enc+pos+1);
            uint16_t bo=u16le(enc+pos+5), fo=u16le(enc+pos+7);
            uint16_t fl=0,tc=0,lc=0,lic=0,dc=0;
            if(pos+fo+10<=enclen){ fl=u16le(enc+pos+fo); tc=u16le(enc+pos+fo+2); lc=u16le(enc+pos+fo+4); lic=u16le(enc+pos+fo+6); dc=u16le(enc+pos+fo+8); }
            if(verbose) printf("blk%d COMP ds=%u bo=%u fo=%u blen=%u flags=0x%04x tok=%u len=%u lit=%u dis=%u @%zu\n",nb,ds,bo,fo,fo+10,fl,tc,lc,lic,dc,pos);
            sum+=ds; pos+=fo+10; nb++;
        } else { if(verbose) printf("BADTAG 0x%02x @%zu\n",tag,pos); return -3; }
        if(nb>2000) return -4;
    }
    return -5;
}

static uint8_t *in, *enc, *dec;
static size_t INMAX=35000000, ENMAX=36000000, DEMAX=35000000;

static size_t do_encode(uint8_t *dst,size_t dcap,uint8_t *src,size_t slen,int level){
    compression_algorithm sel=(compression_algorithm)(0xE00|level);
    return compression_encode_buffer(dst,dcap,src,slen,NULL,sel);
}
static size_t do_decode(uint8_t *dst,size_t dcap,uint8_t *src,size_t slen){
    return compression_decode_buffer(dst,dcap,src,slen,NULL,COMPRESSION_LZMESH);
}

int main(int argc,char**argv){
    if(argc<2){fprintf(stderr,"usage: %s <cmd> [args]\n",argv[0]);return 2;}
    in=malloc(INMAX); enc=malloc(ENMAX); dec=malloc(DEMAX);
    if(!in||!enc||!dec){fprintf(stderr,"malloc fail\n");return 3;}
    memset(enc,0xA5,ENMAX);
    const char *cmd=argv[1];
    if(!strcmp(cmd,"scratch")){
        for(int L=0;L<16;L++){compression_algorithm s=(compression_algorithm)(0xE00|L);
            size_t e=compression_encode_scratch_buffer_size(s), d=compression_decode_scratch_buffer_size(s);
            printf("sel E%02X enc_scratch=%zu dec_scratch=%zu\n",L,e,d);}
        return 0;
    }
    if(!strcmp(cmd,"enc_walk")){ /* enc_walk <level> <gen> [p1 p2] */
        int level=atoi(argv[2]); const char *gen=argv[3];
        size_t n=1000; if(argc>4) n=(size_t)atoll(argv[4]);
        long p1=argc>5?atol(argv[5]):0, p2=argc>6?atol(argv[6]):0;
        /* gens: runA, period<P>, alpha<A>, textlike, rand, zeros */
        rng=0x123456789abcdefULL + n*31 + (uint64_t)level;
        if(!strncmp(gen,"runA",4)){memset(in,'A',n);}
        else if(!strncmp(gen,"zeros",5)){memset(in,0,n);}
        else if(!strncmp(gen,"period",6)){long per=atol(gen+6); for(size_t i=0;i<n;i++) in[i]='A'+(i%per);}
        else if(!strncmp(gen,"alpha",5)){long A=atol(gen+5); for(size_t i=0;i<n;i++) in[i]=(uint8_t)(rnd()%A);}
        else if(!strcmp(gen,"textlike")){const char *w="the quick brown fox jumps over lazy dog. ";size_t wl=strlen(w);for(size_t i=0;i<n;i++) in[i]=w[i%wl];}
        else if(!strcmp(gen,"rand")){for(size_t i=0;i<n;i++) in[i]=(uint8_t)rnd();}
        else{fprintf(stderr,"unknown gen\n");return 2;}
        (void)p1;(void)p2;
        size_t e=do_encode(enc,ENMAX,in,n,level);
        printf("gen=%s n=%zu level=%d enclen=%zu\n",gen,n,level,e);
        walk(enc,e,1);
        size_t d=do_decode(dec,DEMAX,enc,e);
        printf("dec=%zu match=%d\n",d,d==n?memcmp(in,dec,n)==0:-1);
        return 0;
    }
    if(!strcmp(cmd,"plant")){ /* plant <level> <D> <L> <base:rand|text> <baselen> : copy L bytes at distance D */
        int level=atoi(argv[2]); size_t D=(size_t)atoll(argv[3]), L=(size_t)atoll(argv[4]);
        const char *base=argv[5]; size_t bn=argc>6?(size_t)atoll(argv[6]):8192;
        /* base block then planted copy of base[0..L) at offset bn (distance bn) — adjust: build prefix P then suffix copy */
        /* simpler: prefix P of length D (base bytes), then L bytes copied from P[0..L) */
        size_t P=D; rng=0xBEEF + D*7 + L*13 + level;
        if(!strcmp(base,"rand")){for(size_t i=0;i<P+L;i++) in[i]=(uint8_t)rnd();}
        else{const char *w="the quick brown fox jumps over lazy dog. ";size_t wl=strlen(w);for(size_t i=0;i<P+L;i++) in[i]=w[(i+rnd()%3)%wl];}
        /* overwrite suffix with copy of prefix start */
        memcpy(in+P,in,L);
        size_t n=P+L;
        size_t e=do_encode(enc,ENMAX,in,n,level);
        /* baseline: same but suffix random (no copy) */
        rng=0xBEEF + D*7 + L*13 + level;
        static uint8_t *in2=NULL; if(!in2) in2=malloc(INMAX);
        memcpy(in2,in,n);
        /* re-randomize suffix deterministically different */
        for(size_t i=0;i<L;i++){in2[P+i]=(uint8_t)(rnd()^0x5A);}
        /* ensure not accidentally equal */
        size_t e2=do_encode(enc,ENMAX,in2,n,level);
        /* note: enc reused; walk second then first? just report sizes */
        printf("plant D=%zu L=%zu base=%s n=%zu e_copy=%zu e_nocopy=%zu gain=%zd\n",D,L,base,n,e,e2,(ssize_t)e2-(ssize_t)e);
        return 0;
    }
    if(!strcmp(cmd,"appendgain")){ /* appendgain <level> <L> : 8k-text prefix + suffix copy (LEVELS style) */
        int level=atoi(argv[2]); size_t L=(size_t)atoll(argv[3]);
        size_t P=8192;
        rng=42;
        const char *w="the quick brown fox jumps over lazy dog. ";
        size_t wl=strlen(w);
        for(size_t i=0;i<P+L;i++) in[i]=w[i%wl];
        memcpy(in+P,in,L);
        size_t n=P+L;
        size_t e=do_encode(enc,ENMAX,in,n,level);
        static uint8_t *in2=NULL; if(!in2) in2=malloc(INMAX);
        memcpy(in2,in,n);
        for(size_t i=0;i<L;i++) in2[P+i]=(uint8_t)('0'+(i%10));
        size_t e2=do_encode(enc,ENMAX,in2,n,level);
        printf("appendgain L=%zu e_copy=%zu e_nocopy=%zu gain=%zd\n",L,e,e2,(ssize_t)e2-(ssize_t)e);
        return 0;
    }
    if(!strcmp(cmd,"tie")){ /* tie <variant> ... : TIEBREAK-style A100+F0+P+F1+P+S layouts */
        /* tie freshthresh <L> <tail>: A*100 + F0(10 distinct) + P(L 'Q's?) ... use DISTCOST-like: prefix then two copies */
        const char *v=argv[2];
        if(!strcmp(v,"freshthresh")){
            size_t L=(size_t)atoll(argv[3]); size_t TAIL=argc>4?(size_t)atoll(argv[4]):2;
            /* A*100 + F0 10 distinct + P(L of 'P') + F1 (D-L filler) + P(L) + S(TAIL) ; D=12 */
            size_t D=12;
            uint8_t *p=in; size_t pos=0;
            memset(p,'A',100); pos=100;
            for(int i=0;i<10;i++) p[pos++]='a'+i;
            size_t p1off=pos; memset(p+pos,'P',L); pos+=L;
            size_t f1len=D>L?0:0; /* F1 = D-L filler; if L>=D use D=50 */
            if(L>=D){D=50;}
            f1len=D; /* gap of D distinct bytes then second P at distance D+L? simplify: distance D from 2nd P to 1st P */
            for(size_t i=0;i<f1len;i++) p[pos++]='0'+(i%10);
            /* second P */
            memset(p+pos,'P',L); pos+=L;
            memset(p+pos,'Z',TAIL); pos+=TAIL;
            size_t n=pos;
            size_t e=do_encode(enc,ENMAX,in,n,5);
            printf("freshthresh L=%zu TAIL=%zu D=%zu n=%zu e=%zu\n",L,TAIL,D,n,e);
            walk(enc,e,1);
            /* also token count of first block tells taken/not: parse footer */
            return 0;
        }
        if(!strcmp(v,"sameslot")){
            /* same-pos two-new: near inadequate L6 + far adequate at same pos; DISTCOST-style */
            /* N-prefix then at pos: near-copy L6 (from D_near) and far-copy L30 (from D_far) same start */
            size_t Ln=(size_t)atoll(argv[3]), Lf=(size_t)atoll(argv[4]);
            size_t Dn=1000, Df=5000;
            /* build: [near-src Ln bytes 'N'][pad][far-src Lf bytes 'F'][filler][pos: Ln 'N' + (Lf-Ln) 'F' ...] — approximate: pos content = first Ln bytes equal near-src, full Lf bytes equal far-src */
            /* simplest discriminating: near-src = 'N'xLn at Dn back; far-src='N'xLn+'F'x(Lf-Ln) at Df back; pos = 'N'xLn+'F'x(Lf-Ln) */
            uint8_t *p=in; size_t pos=0;
            /* far-src at 0 */
            memset(p,'N',Ln); memset(p+Ln,'F',Lf-Ln); pos=Lf;
            /* filler to make Dn */
            size_t fill1 = Dn>Lf ? Dn-Lf : 0;
            for(size_t i=0;i<fill1;i++) p[pos++]='a'+(i%26);
            /* near-src */
            memset(p+pos,'N',Ln); pos+=Ln;
            /* filler to pos so that Dn exact: pos_now - (pos_now-Dn) ... track: near-src start = pos-Ln; want pos_start - (pos-Ln) = Dn → filler Dn-Ln */
            /* we already placed; recompute: easier fixed: just place filler Dn-Ln then pos */
            /* redo cleanly below */
            pos=0;
            memset(p,'F',Lf); /* far-src placeholder, will overwrite head with N-part */
            memcpy(p,"NNNNNNNNNNNNNNNNNNNN",Ln>20?20:Ln);
            for(size_t i=0;i<Ln;i++) p[i]='N';
            for(size_t i=Ln;i<Lf;i++) p[i]='F';
            pos=Lf;
            /* filler A */
            size_t wantFar=Df; /* distance from pos-start to far-src start (0) */
            size_t nearLen=Ln;
            /* layout: [far-src Lf][fillA][near-src Ln][fillB][POS] with |POS..| ; pos_start = Lf+fillA+Ln+fillB; want pos_start-0=Df and pos_start-(Lf+fillA)=Dn */
            size_t fillB = Dn - Ln;
            size_t fillA = Df - Lf - Ln - fillB;
            for(size_t i=0;i<fillA;i++) p[pos++]='a'+(i%26);
            memset(p+pos,'N',Ln); pos+=Ln;
            for(size_t i=0;i<fillB;i++) p[pos++]='0'+(i%10);
            /* POS content */
            for(size_t i=0;i<Ln;i++) p[pos++]='N';
            for(size_t i=Ln;i<Lf;i++) p[pos++]='F';
            memset(p+pos,'Z',32); pos+=32;
            size_t n=pos;
            size_t e=do_encode(enc,ENMAX,in,n,5);
            printf("sameslot Ln=%zu Lf=%zu Dn=%zu Df=%zu n=%zu e=%zu\n",Ln,Lf,Dn,Df,n,e);
            walk(enc,e,1);
            return 0;
        }
        fprintf(stderr,"unknown tie variant\n");return 2;
    }
    if(!strcmp(cmd,"forgedp1")){ /* forgedp1 <gen> <n> : forge ds true+1, decode big cap */
        const char *gen=argv[2]; size_t n=(size_t)atoll(argv[3]);
        rng=777;
        if(!strcmp(gen,"textmix")){for(size_t i=0;i<n;i++) in[i]='a'+(rnd()%26);}
        else if(!strcmp(gen,"alpha4")){for(size_t i=0;i<n;i++) in[i]=(uint8_t)(rnd()%4);}
        else if(!strcmp(gen,"alpha64")){for(size_t i=0;i<n;i++) in[i]=(uint8_t)(rnd()%64);}
        else if(!strcmp(gen,"run100")){memset(in,'B',n);}
        else if(!strcmp(gen,"abab")){for(size_t i=0;i<n;i++) in[i]=(i%2)?'B':'A';}
        else{for(size_t i=0;i<n;i++) in[i]=(uint8_t)rnd();}
        size_t e=do_encode(enc,ENMAX,in,n,5);
        /* forge first block ds +1 */
        static uint8_t *enc2=NULL; if(!enc2) enc2=malloc(ENMAX);
        memcpy(enc2,enc,e);
        uint8_t tag=enc2[0];
        uint32_t ds=u32le(enc2+1);
        uint32_t nds=ds+1;
        enc2[1]=nds&0xff;enc2[2]=(nds>>8)&0xff;enc2[3]=(nds>>16)&0xff;enc2[4]=(nds>>24)&0xff;
        size_t big=n+1000;
        size_t r1=do_decode(dec,big,enc2,e);
        size_t r0=do_decode(dec,big,enc,e);
        printf("forgedp1 gen=%s n=%zu tag=%02x ds=%u e=%zu base_dec=%zu forged_dec=%zu\n",gen,n,tag,ds,e,r0,r1);
        if(r1>0 && r1<=big){ /* check prefix correctness */
            size_t ck=r1<n?n:r1; size_t firstdiff=(size_t)-1;
            for(size_t i=0;i<ck;i++) if(dec[i]!=in[i]){firstdiff=i;break;}
            printf("firstdiff=%zd\n",(ssize_t)firstdiff);
        }
        walk(enc2,e,1);
        return 0;
    }
    if(!strcmp(cmd,"d0min")){ /* d0min <level>: sweep gens, report first-block ds */
        int level=atoi(argv[2]);
        const char *gens[]={"alpha8","alpha16","alpha32","alpha64","rand","textlike",NULL};
        size_t sizes[]={262144,262144,262144,262144,262144,262144};
        for(int g=0;gens[g];g++){
            rng=0x123456789abcdefULL + (uint64_t)level*1000+g;
            size_t n=sizes[g];
            if(!strncmp(gens[g],"alpha",5)){long A=atol(gens[g]+5);for(size_t i=0;i<n;i++) in[i]=(uint8_t)(rnd()%A);}
            else if(!strcmp(gens[g],"rand")){for(size_t i=0;i<n;i++) in[i]=(uint8_t)rnd();}
            else{const char *w="the quick brown fox jumps over lazy dog. ";size_t wl=strlen(w);for(size_t i=0;i<n;i++) in[i]=w[i%wl];}
            size_t e=do_encode(enc,ENMAX,in,n,level);
            /* first block ds */
            uint8_t tag=enc[0]; uint32_t ds=u32le(enc+1);
            /* count blocks */
            size_t pos=0;int nb=0;while(pos<e){uint8_t t=enc[pos];if(t==0xFF)break;else if(t==0x00){pos+=5+u32le(enc+pos+1);nb++;}else if(t==0x01){pos+=u16le(enc+pos+7)+10;nb++;}else break;}
            printf("d0min gen=%s n=%zu e=%zu first_tag=%02x first_ds=%u nblocks=%d\n",gens[g],n,e,tag,ds,nb);
        }
        return 0;
    }
    if(!strcmp(cmd,"pat4k")){
        /* two candidate pat4k definitions */
        rng=1;
        /* defA: ABCD repeated */
        for(int i=0;i<4096;i++) in[i]="ABCD"[i%4];
        size_t eA=do_encode(enc,ENMAX,in,4096,5);
        /* defB: ABCD x4K = 16384? or ABAB? try period-4 'ABCD' x1024 =4096 same; alternative: 'ABCD' pattern 4K total vs 4K repeats */
        for(int i=0;i<4096;i++) in[i]="ABCD"[i%4];
        /* defC: random 4k with period 4K? just report defA + period8 */
        for(int i=0;i<4096;i++) in[i]='A'+(i%8);
        size_t eC=do_encode(enc,ENMAX,in,4096,5);
        printf("pat4k ABCDx4096 e=%zu per8x4096 e=%zu\n",eA,eC);
        return 0;
    }
    if(!strcmp(cmd,"fallbackwin")){
        /* search sum_blocks in [inlen+1, inlen+4]: mutate RC-style: random compressible? use text prefix + random tail */
        /* brute: sizes around multi/single boundary; report sum vs inlen for kept-multis */
        for(size_t n=39000;n<41000;n+=250){
            rng=n;
            for(size_t i=0;i<n;i++) in[i]='a'+(rnd()%26);
            size_t e=do_encode(enc,ENMAX,in,n,5);
            /* walk: sum block lens excl ff */
            size_t pos=0,blsum=0;int nb=0;while(pos<e){uint8_t t=enc[pos];if(t==0xFF)break;else if(t==0x00){uint32_t ds=u32le(enc+pos+1);blsum+=5+ds;pos+=5+ds;nb++;}else if(t==0x01){uint16_t fo=u16le(enc+pos+7);blsum+=fo+10;pos+=fo+10;nb++;}else break;}
            long delta=(long)blsum-(long)n;
            if(nb>1 && delta>=-2 && delta<=6) printf("n=%zu e=%zu nb=%d blsum=%zu delta=%ld\n",n,e,nb,blsum,delta);
        }
        return 0;
    }
    if(!strcmp(cmd,"huffmin")){
        /* smallest HUFFMAN counts: skew/small vectors */
        struct{const char *name; size_t n; int kind;} v[]={
            {"bin2_110",110,2},{"skew90_50",50,90},{"lit11",200,11},{"lit12",200,12},{NULL,0,0}};
        for(int i=0;v[i].name;i++){
            rng=100+i;
            size_t n=v[i].n;
            if(v[i].kind==2){for(size_t k=0;k<n;k++) in[k]=(rnd()%10<9)?'A':'B';}
            else if(v[i].kind==90){for(size_t k=0;k<n;k++) in[k]=(rnd()%100<90)?'A':(uint8_t)('B'+rnd()%5);}
            else{for(size_t k=0;k<n;k++) in[k]=(uint8_t)('A'+(rnd()%v[i].kind));}
            size_t e=do_encode(enc,ENMAX,in,n,5);
            printf("== %s n=%zu e=%zu\n",v[i].name,n,e);
            walk(enc,e,1);
        }
        return 0;
    }
    fprintf(stderr,"unknown cmd %s\n",cmd);return 2;
}
