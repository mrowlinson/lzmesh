/* compraw2_enc.c — black-box Apple encoder CLI via dlopen, no link-time compression.
 * usage: ./compraw2_enc <in.bin> <out.lz> <algo_hex> [dec_check:0/1]
 * prints: enc=<n> dec=<n> match=<0/1> enc_scratch=<n> dec_scratch=<n> algo=<hex> in=<n>
 * plus head16 hex + blockwalk line.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dlfcn.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*sz_fn)(int);

static uint16_t rd16le(uint8_t *p){ return (uint16_t)(p[0]|(p[1]<<8)); }
static uint32_t rd32le(uint8_t *p){ return (uint32_t)(p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24)); }

int main(int argc, char **argv){
    if(argc<4){ fprintf(stderr,"usage: %s <in> <out> <algo_hex>\n",argv[0]); return 2; }
    const char *inpath=argv[0+1], *outpath=argv[0+2];
    int algo=(int)strtol(argv[3],NULL,0);
    const char *cand[3]={"/usr/lib/libcompression.dylib","libcompression.dylib","/System/Library/Frameworks/Compression.framework/Compression"};
    void *h=NULL; const char *used=NULL;
    for(int i=0;i<3;i++){ h=dlopen(cand[i],RTLD_NOW); if(h){used=cand[i];break;} }
    if(!h){ fprintf(stderr,"dlopen fail: %s\n",dlerror()); return 3; }
    enc_fn f_enc=(enc_fn)dlsym(h,"compression_encode_buffer");
    dec_fn f_dec=(dec_fn)dlsym(h,"compression_decode_buffer");
    sz_fn f_esz=(sz_fn)dlsym(h,"compression_encode_scratch_buffer_size");
    sz_fn f_dsz=(sz_fn)dlsym(h,"compression_decode_scratch_buffer_size");
    if(!f_enc||!f_dec||!f_esz||!f_dsz){ fprintf(stderr,"dlsym fail\n"); return 4; }
    FILE *f=fopen(inpath,"rb"); if(!f){perror("in");return 5;}
    fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *in=malloc(n>0?n:1); if(n>0&&fread(in,1,n,f)!=(size_t)n){perror("read");return 6;} fclose(f);
    size_t cap=(size_t)n+4096+64; if(cap<1024)cap=1024;
    uint8_t *enc=malloc(cap);
    size_t esz=f_esz(algo), dsz=f_dsz(algo);
    size_t e=f_enc(enc,cap,in,(size_t)n,NULL,algo);
    if(e>0&&e<=cap){ FILE *o=fopen(outpath,"wb"); fwrite(enc,1,e,o); fclose(o); }
    size_t d=0; int match=0;
    if(e>0){ uint8_t *dec=malloc(n>0?n:1); d=f_dec(dec,(size_t)n,enc,e,NULL,algo); match=(d==(size_t)n&& (n==0||memcmp(in,dec,n)==0))?1:0; free(dec); }
    printf("enc=%zu dec=%zu match=%d enc_scratch=%zu dec_scratch=%zu algo=0x%x in=%ld dylib=%s\n",
        e,d,match,esz,dsz,algo,n,used);
    if(e>0){
        printf("head16=");
        for(size_t i=0;i<16&&i<e;i++) printf("%02x%s",enc[i],i+1<16&&i+1<e?" ":"");
        printf("\n");
        /* block walk */
        size_t pos=0; int bi=0;
        printf("walk=");
        while(pos<e){
            uint8_t tag=enc[pos];
            if(tag==0xFF){ printf("[%d:END@%zu] ",bi,pos); pos++; break; }
            else if(tag==0x00){
                if(pos+5>e){printf("[%d:RAW-TRUNC] ",bi);break;}
                uint32_t ds=rd32le(enc+pos+1);
                printf("[%d:RAW@%zu ds=%u blen=%u] ",bi,pos,ds,5+ds);
                pos+=5+ds; bi++;
            } else if(tag==0x01){
                if(pos+9>e){printf("[%d:COMP-TRUNC] ",bi);break;}
                uint32_t ds=rd32le(enc+pos+1);
                uint16_t bo=rd16le(enc+pos+5), fo=rd16le(enc+pos+7);
                printf("[%d:COMP@%zu ds=%u bo=%u fo=%u blen=%u] ",bi,pos,ds,bo,fo,fo+10);
                if(fo+10>e-pos){ /* still advance */ }
                /* footer if present */
                if(pos+fo+10<=e){
                    uint16_t fl=rd16le(enc+pos+fo), tc=rd16le(enc+pos+fo+2),
                             lc=rd16le(enc+pos+fo+4), litc=rd16le(enc+pos+fo+6),
                             dc=rd16le(enc+pos+fo+8);
                    printf("{flags=0x%04x t=%u l=%u L=%u d=%u} ",fl,tc,lc,litc,dc);
                }
                pos+=fo+10; bi++;
            } else { printf("[%d:BADTAG0x%02x@%zu] ",bi,tag,pos); break; }
            if(bi>64){printf("...");break;}
        }
        printf("endpos=%zu e=%zu %s\n",pos,e,(pos==e)?"exact":"NONEXACT");
    }
    free(in); free(enc);
    return 0;
}
