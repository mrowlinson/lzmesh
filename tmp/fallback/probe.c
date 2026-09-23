#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

// fallback probe v1: encode, walk framing, dump blocks
// usage: probe <level-hex> <infile> [dstcap]
// dstcap 0 = generous (inlen+1024+ slack)

static uint16_t rd16(const uint8_t *p){ return (uint16_t)(p[0]|(p[1]<<8)); }
static uint32_t rd32(const uint8_t *p){ return (uint32_t)(p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24)); }

int main(int argc, char **argv){
    if(argc<3){ fprintf(stderr,"usage: %s level_hex infile [dstcap]\n",argv[0]); return 2; }
    unsigned lvl=0; sscanf(argv[1],"%x",&lvl);
    const char *path=argv[2];
    FILE *f=fopen(path,"rb"); if(!f){perror("open in");return 1;}
    fseek(f,0,SEEK_END); long inlen=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *in=NULL;
    if(inlen>0){ in=malloc(inlen); if(fread(in,1,inlen,f)!=(size_t)inlen){perror("read");return 1;} }
    fclose(f);
    size_t dstcap = (inlen>0? (size_t)inlen+65536 : 1024);
    if(argc>=4){ dstcap=(size_t)strtoul(argv[3],NULL,0); }
    // dstcap==0 means generous auto
    if(dstcap==0) dstcap=(inlen>0?(size_t)inlen+65536:1024);
    uint8_t *enc=malloc(dstcap?dstcap:1);
    memset(enc,0xAA,dstcap?dstcap:1);
    size_t e = compression_encode_buffer(enc,dstcap,in?in:(uint8_t*)"",inlen,NULL,(compression_algorithm)lvl);
    printf("inlen=%ld dstcap=%zu enclen=%zu\n",inlen,dstcap,e);
    if(e==0){ printf("encode returned 0\n"); return 0; }
    // hexdump first 64 and last 16
    printf("enc_head: ");
    for(size_t i=0;i<e && i<64;i++) printf("%02x%s",enc[i],i+1<e&&i+1<64?" ":"");
    printf("\n");
    if(e>64){
        printf("enc_tail16: ");
        size_t s=e>16?e-16:0;
        for(size_t i=s;i<e;i++) printf("%02x%s",enc[i],i+1<e?" ":"");
        printf("\n");
    }
    // framing walk (OWN implementation per S2.8, verifying)
    size_t pos=0; int blk=0; size_t sum_raw=0;
    while(1){
        if(pos>=e){ printf("walk: pos %zu >= enclen %zu WITHOUT terminator -> TRUNC\n",pos,e); break; }
        uint8_t tag=enc[pos];
        if(tag==0xFF){
            printf("walk: block#%d END at pos %zu (enclen %zu) trailing=%zu\n",blk,pos,e,e-pos-1);
            break;
        } else if(tag==0x00){
            if(pos+5>e){ printf("walk: raw header truncated at %zu\n",pos); break; }
            uint32_t ds=rd32(enc+pos+1);
            printf("walk: block#%d RAW pos=%zu decoded_size=%u totlen=%u\n",blk,pos,ds,5+ds);
            sum_raw+=ds;
            // verify payload identical to input at sum offset? check
            pos+=5+(size_t)ds;
            blk++;
        } else if(tag==0x01){
            if(pos+9>e){ printf("walk: comp header truncated at %zu\n",pos); break; }
            uint32_t ds=rd32(enc+pos+1);
            uint16_t bs=rd16(enc+pos+5);
            uint16_t fo=rd16(enc+pos+7);
            printf("walk: block#%d COMP pos=%zu decoded_size=%u bitstream_off=%u footer_off=%u totlen=%u\n",blk,pos,ds,bs,fo,fo+10);
            // footer fields if available
            if(pos+fo+10<=e){
                const uint8_t *fp=enc+pos+fo;
                uint16_t flags=rd16(fp), tc=rd16(fp+2), lc=rd16(fp+4), litc=rd16(fp+6), dc=rd16(fp+8);
                printf("      footer flags=0x%04x modes L=%u T=%u N=%u D=%u tok=%u len=%u lit=%u dist=%u byteregion=%d bitstream=%d\n",
                    flags, flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7, tc,lc,litc,dc,
                    (int)bs-9, (int)fo-(int)bs);
            }
            sum_raw+=ds;
            pos+=(size_t)fo+10;
            blk++;
            if(blk>200){ printf("walk: too many blocks, stop\n"); break; }
        } else {
            printf("walk: block#%d BADTAG 0x%02x at pos %zu\n",blk,tag,pos); break;
        }
    }
    printf("walk: nblocks=%d sum_raw=%zu inlen=%ld match=%d\n",blk,sum_raw,inlen,sum_raw==(size_t)inlen);
    // decode check with generous buffer
    size_t decap = inlen>0? (size_t)inlen : 1;
    uint8_t *dec=malloc(decap?decap:1);
    size_t d = compression_decode_buffer(dec,decap,enc,e,NULL,(compression_algorithm)lvl);
    printf("decode: got %zu expect %ld\n",d,inlen);
    if(d==(size_t)inlen && inlen>0){
        printf("decode match=%d\n",memcmp(in,dec,inlen)==0);
    }
    free(in); free(enc); free(dec);
    return 0;
}
