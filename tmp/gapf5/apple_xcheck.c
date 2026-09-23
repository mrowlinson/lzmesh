/* gapf5 Apple cross-check harness — own code, dlopen only.
 * No LZMESH sources read. Uses Apple public compression API via dlsym.
 * Build: clang -O2 -o apple_xcheck apple_xcheck.c -ldl
 * Usage: ./apple_xcheck <algo_hex> <infile> <tmpdir>
 * Writes: <tmpdir>/enc.bin, decodes, prints stats + tag walk.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*scr_fn)(compression_algorithm);

static uint16_t rd16le(uint8_t *p){ return (uint16_t)p[0]|((uint16_t)p[1]<<8); }
static uint32_t rd32le(uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }

int main(int argc, char **argv){
    if(argc!=4){ fprintf(stderr,"usage: %s <algo_hex> <infile> <tmpdir>\n",argv[0]); return 2; }
    unsigned algo = (unsigned)strtoul(argv[1],0,0);
    const char *inpath=argv[2], *tmpd=argv[3];
    FILE *f=fopen(inpath,"rb");
    if(!f){perror("in");return 3;}
    fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *in=malloc(n?n:1);
    if(n&&fread(in,1,n,f)!= (size_t)n){perror("read");return 3;}
    fclose(f);
    void *h=dlopen("/usr/lib/libcompression.dylib",RTLD_NOW);
    if(!h){fprintf(stderr,"dlopen fail %s\n",dlerror());return 4;}
    enc_fn E=(enc_fn)dlsym(h,"compression_encode_buffer");
    dec_fn D=(dec_fn)dlsym(h,"compression_decode_buffer");
    scr_fn DS=(scr_fn)dlsym(h,"compression_decode_scratch_buffer_size");
    scr_fn ES=(scr_fn)dlsym(h,"compression_encode_scratch_buffer_size");
    if(!E||!D){fprintf(stderr,"dlsym fail\n");return 4;}
    size_t ds = DS?DS((compression_algorithm)algo):0;
    size_t es = ES?ES((compression_algorithm)algo):0;
    size_t enc_cap = (size_t)n + 1024;
    if(enc_cap<1024) enc_cap=1024;
    uint8_t *enc=malloc(enc_cap);
    size_t e = E(enc,enc_cap,in,(size_t)n,NULL,(compression_algorithm)algo);
    // tag walk
    char walk[4096]; walk[0]=0; size_t wl=0;
    size_t pos=0; int nblocks=0; int badtag=0;
    uint32_t sumds=0;
    while(pos<e && wl+32<sizeof(walk)){
        uint8_t tag=enc[pos];
        if(tag==0xFF){ wl+=snprintf(walk+wl,sizeof(walk)-wl,"END@%zu ",pos); pos++; break; }
        else if(tag==0x00){
            if(pos+5>e){badtag=1;break;}
            uint32_t ds2=rd32le(enc+pos+1);
            wl+=snprintf(walk+wl,sizeof(walk)-wl,"R(ds=%u)@%zu ",ds2,pos);
            sumds+=ds2; nblocks++; pos+=5+ds2;
        } else if(tag==0x01){
            if(pos+9>e){badtag=1;break;}
            uint32_t ds2=rd32le(enc+pos+1);
            uint16_t bo=rd16le(enc+pos+5), fo=rd16le(enc+pos+7);
            wl+=snprintf(walk+wl,sizeof(walk)-wl,"C(ds=%u,bo=%u,fo=%u)@%zu ",ds2,bo,fo,pos);
            sumds+=ds2; nblocks++; pos+=fo+10;
        } else { badtag=1; wl+=snprintf(walk+wl,sizeof(walk)-wl,"BAD(%02x)@%zu ",tag,pos); break; }
        if(nblocks>200) break;
    }
    // decode
    size_t dec_cap = (size_t)(n?n:1);
    uint8_t *dec=malloc(dec_cap);
    size_t d = 0;
    if(e>0) d = D(dec,dec_cap,enc,e,NULL,(compression_algorithm)algo);
    int match = (d==(size_t)n && (n==0 || memcmp(in,dec,n)==0));
    // write enc
    char encpath[1024]; snprintf(encpath,sizeof(encpath),"%s/enc.bin",tmpd);
    FILE *g=fopen(encpath,"wb"); if(g){ if(e) fwrite(enc,1,e,g); fclose(g);} 
    // first bytes hex
    char hx[193]; size_t hn = e<96?e:96; for(size_t i=0;i<hn;i++) sprintf(hx+2*i,"%02x",enc[i]); hx[2*hn]=0;
    printf("algo=0x%x in=%ld enc=%zu dec=%zu match=%d dec_scratch=%zu enc_scratch=%zu blocks=%d sumds=%u badtag=%d\n",
        algo,n,e,d,match,ds,es,nblocks,sumds,badtag);
    printf("walk=%s\n",walk);
    printf("enc_head=%s\n",hx);
    // footer dump for first compressed block (if any)
    pos=0;
    while(pos<e){
        uint8_t tag=enc[pos];
        if(tag==0xFF) break;
        if(tag==0x00){ uint32_t ds2=rd32le(enc+pos+1); pos+=5+ds2; continue; }
        if(tag==0x01){
            uint16_t fo=rd16le(enc+pos+7);
            size_t fp=pos+fo;
            if(fp+10<=e){
                uint16_t fl=rd16le(enc+fp), tc=rd16le(enc+fp+2), lc=rd16le(enc+fp+4),
                         litc=rd16le(enc+fp+6), dc=rd16le(enc+fp+8);
                printf("footer0 flags=0x%04x tok=%u len=%u lit=%u dist=%u modes=%u/%u/%u/%u\n",
                    fl,tc,lc,litc,dc, fl&7,(fl>>3)&7,(fl>>6)&7,(fl>>9)&7);
            }
            pos+=fo+10; continue;
        }
        break;
    }
    free(in); free(enc); free(dec);
    dlclose(h);
    return 0;
}
