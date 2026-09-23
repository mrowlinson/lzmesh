/* ceilingsrc5 probe — black-box Apple encoder only via dlopen.
 * build: xcrun clang -g -O0 -o probe probe.c -ldl
 * usage: ./probe <infile> [selector_hex] [--dump]
 * selector default 0xe05. --dump prints byte-region/token hex.
 * No LZMESH repo reads. Only host libcompression via dlopen.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm_t;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm_t);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm_t);
typedef size_t (*sz_fn)(compression_algorithm_t);

static uint16_t u16le(const uint8_t *p){ return (uint16_t)(p[0]|(p[1]<<8)); }
static uint32_t u32le(const uint8_t *p){ return (uint32_t)(p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24)); }
static size_t r32up(size_t x){ if(x==0) return 0; return ((x+31)/32)*32; }

static void hexdump(const uint8_t *p, size_t n, size_t maxb){
    size_t m = n < maxb ? n : maxb;
    for(size_t i=0;i<m;i++) printf("%02x%s", p[i], (i+1<m)?" ":"");
    if(n>m) printf(" ...(+%zu)", n-m);
}

int main(int argc, char **argv){
    if(argc<2){ fprintf(stderr,"usage: %s <infile> [selector_hex] [--dump]\n",argv[0]); return 2; }
    const char *inpath = argv[0+1];
    unsigned sel = 0xE05;
    int do_dump = 0;
    for(int i=2;i<argc;i++){
        if(strcmp(argv[i],"--dump")==0) do_dump=1;
        else sel = (unsigned)strtoul(argv[i], NULL, 0);
    }
    FILE *f = fopen(inpath,"rb");
    if(!f){ perror("fopen in"); return 1; }
    fseek(f,0,SEEK_END); long in_len = ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *in = (uint8_t*)malloc(in_len>0?in_len:1);
    if(in_len>0 && fread(in,1,in_len,f)!=(size_t)in_len){ perror("fread"); return 1; }
    fclose(f);

    const char *names[] = {"/usr/lib/libcompression.dylib","libcompression.dylib",NULL};
    void *h = NULL; const char *used = NULL;
    for(int i=0;names[i];i++){ h = dlopen(names[i], RTLD_NOW); if(h){ used=names[i]; break; } }
    if(!h){ fprintf(stderr,"dlopen fail: %s\n", dlerror()); return 1; }
    enc_fn enc = (enc_fn)dlsym(h,"compression_encode_buffer");
    dec_fn dec = (dec_fn)dlsym(h,"compression_decode_buffer");
    sz_fn encsz = (sz_fn)dlsym(h,"compression_encode_scratch_buffer_size");
    sz_fn decsz = (sz_fn)dlsym(h,"compression_decode_scratch_buffer_size");
    if(!enc||!dec||!encsz||!decsz){ fprintf(stderr,"dlsym fail\n"); return 1; }
    printf("dylib=%s enc=%p dec=%p sel=0x%x\n",(const char*)used,(void*)enc,(void*)dec,sel);
    printf("enc_scratch=%zu dec_scratch=%zu\n", encsz((compression_algorithm_t)sel), decsz((compression_algorithm_t)sel));

    size_t enc_cap = (size_t)in_len + 65536 + 1024;
    uint8_t *encb = (uint8_t*)malloc(enc_cap);
    size_t elen = enc((uint8_t*)encb, enc_cap, in, in_len, NULL, (compression_algorithm_t)sel);
    printf("in=%ld enc=%zu\n", in_len, elen);
    if(elen==0){ printf("ENCODE_RET0\n"); return 0; }
    /* write .lz alongside */
    {
        char op[4096]; snprintf(op,sizeof(op),"%s.lz",inpath);
        FILE *of=fopen(op,"wb"); if(of){ fwrite(encb,1,elen,of); fclose(of); printf("wrote=%s\n",op); }
    }
    /* walk blocks */
    size_t pos=0; int bi=0; size_t dssum=0;
    size_t cpos_out=0; /* cumulative decoded output offset */
    while(1){
        if(pos>=elen){ printf("WALK_TRUNC pos=%zu elen=%zu\n",pos,elen); break; }
        uint8_t tag=encb[pos];
        if(tag==0xFF){
            printf("block=END pos=%zu\n",pos);
            if(pos+1!=elen) printf("WALK_TRAIL pos=%zu elen=%zu\n",pos,elen);
            break;
        } else if(tag==0x00){
            if(pos+5>elen){ printf("RAW_TRUNC\n"); break; }
            uint32_t ds=u32le(encb+pos+1);
            size_t blen=5+(size_t)ds;
            printf("block=%d tag=RAW pos=%zu ds=%u blen=%zu out_off=%zu\n",bi,pos,ds,blen,cpos_out);
            dssum+=ds; cpos_out+=ds; pos+=blen; bi++;
        } else if(tag==0x01){
            if(pos+9>elen){ printf("COMP_TRUNC_HDR\n"); break; }
            uint32_t ds=u32le(encb+pos+1);
            uint16_t bo=u16le(encb+pos+5), fo=u16le(encb+pos+7);
            size_t blen=(size_t)fo+10;
            if(pos+blen>elen){ printf("COMP_TRUNC_BLK bi=%d pos=%zu blen=%zu elen=%zu ds=%u bo=%u fo=%u\n",bi,pos,blen,elen,ds,bo,fo); break; }
            const uint8_t *blk=encb+pos;
            const uint8_t *foot=blk+fo;
            uint16_t flags=u16le(foot+0), tc=u16le(foot+2), lc=u16le(foot+4), litc=u16le(foot+6), dc=u16le(foot+8);
            int m_lit=flags&7, m_tok=(flags>>3)&7, m_len=(flags>>6)&7, m_dist=(flags>>9)&7;
            int rsv=(flags>>12)&0xF;
            size_t tot=r32up(4*(size_t)dc)+r32up(dc)+r32up(lc)+r32up(litc)+r32up(tc)+2576;
            long long sum=(long long)tc+(long long)lc+(long long)litc+5LL*(long long)dc;
            size_t brlen = bo>=9 ? (size_t)(bo-9) : 0;
            size_t bslen = fo>=bo ? (size_t)(fo-bo) : 0;
            /* budget for this block index (non-final assumption) */
            long budget = (bi==0)?16384:(bi==1)?32768:62448;
            long long sd = sum - budget;
            printf("block=%d tag=COMP pos=%zu ds=%u bo=%u fo=%u blen=%zu out_off=%zu\n",bi,pos,ds,bo,fo,blen,cpos_out);
            printf("  footer flags=0x%04x(m%u/%u/%u/%u rsv%x) tc=%u lc=%u litc=%u dc=%u tot=%zu sum=%lld budget=%ld sum-bud=%lld brlen=%zu bslen=%zu\n",
                flags,m_lit,m_tok,m_len,m_dist,rsv,tc,lc,litc,dc,tot,sum,budget,sd,brlen,bslen);
            if(bslen>0){
                uint8_t last=blk[fo-1];
                unsigned ib=last>>3;
                size_t isz=(7*(size_t)ib+12)/8; if(isz<4) isz=4;
                long long pay=(long long)bslen-(long long)isz;
                printf("  bs index_bits=%u index_size=%zu payload=%lld\n",ib,isz,pay);
            }
            /* byte-region cursor parse */
            size_t cur=0;
            size_t toff=0,tlen=0; int tok_in_br=0; uint8_t tok_rep=0;
            size_t lenoff=0,lenlen=0; int len_in_br=0;
            /* literals */
            if(litc>0){
                if(m_lit==0){ cur+=litc; }
                else if(m_lit==1){ cur+=1; }
                else if(m_lit!=2){ printf("  BAD m_lit=%d\n",m_lit); }
            }
            /* tokens */
            if(tc>0){
                if(m_tok==0){ toff=cur; tlen=tc; tok_in_br=1; cur+=tc; }
                else if(m_tok==1){ toff=cur; tlen=1; tok_in_br=2; cur+=1; }
                else if(m_tok!=2){ printf("  BAD m_tok=%d\n",m_tok); }
            }
            /* lengths */
            if(lc>0){
                if(m_len==0){ lenoff=cur; lenlen=lc; len_in_br=1; cur+=lc; }
                else if(m_len==1){ lenoff=cur; lenlen=1; len_in_br=2; cur+=1; }
                else if(m_len!=2){ printf("  BAD m_len=%d\n",m_len); }
            }
            /* distances symbols */
            if(dc>0){
                if(m_dist==0){ cur+=dc; }
                else if(m_dist==1){ cur+=1; }
                else if(m_dist!=2){ printf("  BAD m_dist=%d\n",m_dist); }
            }
            printf("  br_cursor_end=%zu brlen=%zu %s\n",cur,brlen,(cur<=brlen)?"OK":"OVER");
            if(tok_in_br==1){
                printf("  toks_RAW n=%zu hex: ",tlen); hexdump(blk+9+toff,tlen,32); printf("\n");
            } else if(tok_in_br==2){
                tok_rep=blk[9+toff];
                printf("  toks_REPEAT byte=0x%02x count=%u\n",tok_rep,tc);
            } else if(tc>0 && m_tok==2){
                printf("  toks_HUFFMAN count=%u (no br bytes)\n",tc);
            }
            if(len_in_br==1){
                printf("  lens_RAW n=%zu hex: ",lenlen); hexdump(blk+9+lenoff,lenlen,32); printf("\n");
            } else if(len_in_br==2){
                printf("  lens_REPEAT byte=0x%02x count=%u\n",blk[9+lenoff],lc);
            } else if(lc>0 && m_len==2){
                printf("  lens_HUFFMAN count=%u\n",lc);
            }
            if(do_dump){
                printf("  br_hex(%zu): ",brlen); hexdump(blk+9,brlen,128); printf("\n");
                if(tok_in_br){
                    /* decode up to 8 token fields */
                    size_t nd = (tok_in_br==1)?tlen:1;
                    size_t show = nd<8?nd:8;
                    for(size_t i=0;i<show;i++){
                        uint8_t t = (tok_in_br==1)?blk[9+toff+i]:tok_rep;
                        unsigned lit_s=(t>>6)&3, nd2=(t>>5)&1;
                        if(!nd2){ unsigned rep=(t>>3)&3, ls=t&7; printf("    tok[%zu]=0x%02x lit%u rep%u len%u%s",i,t,lit_s,rep,ls,(ls==7)?"(esc)":""); }
                        else { unsigned ls=t&0x1F; printf("    tok[%zu]=0x%02x lit%u NEW len%u%s",i,t,lit_s,ls,(ls==31)?"(esc)":""); }
                        printf("\n");
                    }
                    if(tok_in_br==2 && tc>8) printf("    ... +%u more same byte\n",tc-8);
                    if(tok_in_br==1 && tlen>8){
                        /* also show last 2 */
                        for(size_t i=tlen-2;i<tlen;i++){
                            uint8_t t=blk[9+toff+i];
                            unsigned lit_s=(t>>6)&3, nd2=(t>>5)&1;
                            if(!nd2){ unsigned rep=(t>>3)&3, ls=t&7; printf("    tok[%zu]=0x%02x lit%u rep%u len%u%s\n",i,t,lit_s,rep,ls,(ls==7)?"(esc)":""); }
                            else { unsigned ls=t&0x1F; printf("    tok[%zu]=0x%02x lit%u NEW len%u%s\n",i,t,lit_s,ls,(ls==31)?"(esc)":""); }
                        }
                    }
                }
            }
            dssum+=ds; cpos_out+=ds; pos+=blen; bi++;
            if(bi>200){ printf("TOO_MANY_BLOCKS\n"); break; }
        } else {
            printf("BADTAG 0x%02x at %zu\n",tag,pos); break;
        }
    }
    printf("dssum=%zu in=%ld %s nblocks=%d\n",dssum,in_len,(dssum==(size_t)in_len)?"SUMOK":"SUMMISMATCH",bi);
    /* decode roundtrip */
    uint8_t *decb=(uint8_t*)malloc(in_len>0?in_len:1);
    size_t dlen = dec(decb, in_len, encb, elen, NULL, (compression_algorithm_t)sel);
    int match = (dlen==(size_t)in_len && (in_len==0||memcmp(in,decb,in_len)==0));
    printf("dec=%zu match=%d %s\n",dlen,match,(dlen==(size_t)in_len)?"LENOK":"LENMISMATCH");
    {
        char op[4096]; snprintf(op,sizeof(op),"%s.out",inpath);
        FILE *of=fopen(op,"wb"); if(of){ if(dlen) fwrite(decb,1,dlen,of); fclose(of); }
    }
    free(in); free(encb); free(decb);
    return 0;
}
