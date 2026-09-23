// probe.c — ceilingsrc4 black-box encoder probe harness.
// dlopen TARGET_DYLIB only. No static analysis. Commands: enc/dec/walk.
// build: xcrun clang -g -O0 -o probe probe.c
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TARGET_DYLIB "/usr/lib/libcompression.dylib"
#define ALGO_LZMESH 0xE05

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);

static enc_fn p_enc; static dec_fn p_dec; static sz_fn p_encsz, p_decsz;

static uint32_t rd32le(uint8_t *p){return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);}
static uint16_t rd16le(uint8_t *p){return (uint16_t)p[0]|((uint16_t)p[1]<<8);}
static size_t r32up(size_t x){ if(x==0) return 0; return (x+31)&~(size_t)31; }

static uint8_t* readfile(const char *path, size_t *outlen){
    FILE *f=fopen(path,"rb"); if(!f){perror(path); return NULL;}
    fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *b=malloc(n?n:1); if(n>0 && fread(b,1,n,f)!=(size_t)n){perror("fread"); fclose(f); free(b); return NULL;}
    fclose(f); *outlen=(size_t)n; return b;
}
static int writefile(const char *path, uint8_t *b, size_t n){
    FILE *f=fopen(path,"wb"); if(!f){perror(path); return -1;}
    if(n>0 && fwrite(b,1,n,f)!=n){perror("fwrite"); fclose(f); return -1;}
    fclose(f); return 0;
}

// walk + dump. returns sum decoded_size, or (size_t)-1 on structural error.
static size_t walk(const char *path, int verbose){
    size_t len=0; uint8_t *s=readfile(path,&len);
    if(!s) return (size_t)-1;
    size_t pos=0; int bi=0; size_t sum=0;
    printf("walk %s srclen=%zu dylib=%s\n", path, len, TARGET_DYLIB);
    while(1){
        if(pos>=len){ printf("  END-OF-BUFFER without 0xFF pos=%zu -> TRUNC\n", pos); free(s); return (size_t)-1; }
        uint8_t tag=s[pos];
        size_t rem=len-pos;
        if(tag==0xFF){
            printf("  [%d] pos=%zu tag=FF END sum_decoded=%zu trailing=%zu\n", bi, pos, sum, rem-1);
            if(rem!=1) printf("  WARN trailing bytes after END: %zu\n", rem-1);
            break;
        } else if(tag==0x00){
            if(rem<5){ printf("  [%d] pos=%zu RAW trunc header\n", bi, pos); free(s); return (size_t)-1; }
            uint32_t ds=rd32le(s+pos+1);
            size_t blen=5+(size_t)ds;
            printf("  [%d] pos=%zu tag=00 RAW ds=%u blen=%zu rem=%zu\n", bi, pos, ds, blen, rem);
            if(ds==0) printf("    C2-FAIL ds==0\n");
            if(blen>rem) printf("    TRUNC need %zu have %zu\n", blen, rem);
            sum+=ds; pos+=blen; bi++;
            if(blen>rem){ free(s); return (size_t)-1; }
        } else if(tag==0x01){
            if(rem<9){ printf("  [%d] pos=%zu COMP trunc header\n", bi, pos); free(s); return (size_t)-1; }
            uint32_t ds=rd32le(s+pos+1);
            uint16_t bo=rd16le(s+pos+5), fo=rd16le(s+pos+7);
            size_t blen=(size_t)fo+10;
            printf("  [%d] pos=%zu tag=01 COMP ds=%u bo=%u fo=%u blen=%zu rem=%zu\n", bi, pos, ds, bo, fo, blen, rem);
            // constraints C1..C7 quick
            if(ds==0) printf("    C2-FAIL ds==0\n");
            if(bo<9) printf("    C4-FAIL bo<9\n");
            if(bo>fo) printf("    C5-FAIL bo>fo\n");
            if(!((size_t)fo < ds)) printf("    C6-FAIL fo<ds (%u<%u?)\n", fo, ds);
            if(!(fo+10 < rem)) printf("    C7-FAIL fo+10<rem (%u<%zu?)\n", fo+10, rem);
            if(blen>rem){ printf("    TRUNC need %zu have %zu\n", blen, rem); free(s); return (size_t)-1; }
            if(fo+10>rem){ printf("    TRUNC footer\n"); free(s); return (size_t)-1; }
            uint8_t *fb=s+pos+fo;
            uint16_t flags=rd16le(fb), tc=rd16le(fb+2), lc=rd16le(fb+4), litc=rd16le(fb+6), dc=rd16le(fb+8);
            // NOTE: footer counts are u16le per spec; tc<=0x4000 caps etc. wraps? report raw.
            int m0=flags&7, m1=(flags>>3)&7, m2=(flags>>6)&7, m3=(flags>>9)&7; int res=(flags>>12)&15;
            size_t t4=r32up((size_t)4*dc), t1=r32up(dc), t2=r32up(lc), t3=r32up(litc), t4b=r32up(tc);
            size_t tot=t4+t1+t2+t3+t4b+2576;
            size_t bytereg = (fo>=bo)? (size_t)(fo-bo):0; // bo..fo is bitstream; byte region 9..bo
            size_t byte_region = (bo>=9)? (size_t)(bo-9):0;
            size_t bitstream = (fo>=bo)? (size_t)(fo-bo):0;
            printf("    footer flags=0x%04x modes=%d/%d/%d/%d res=%d tc=%u lc=%u litc=%u dc=%u\n",
                flags, m0,m1,m2,m3,res, tc,lc,litc,dc);
            printf("    geom byte_region=%zu bitstream=%zu\n", byte_region, bitstream);
            printf("    budget r4dc=%zu rdc=%zu rlc=%zu rlitc=%zu rtc=%zu +2576 tot=%zu %s\n",
                t4,t1,t2,t3,t4b,tot, tot>65536?"OVER":"ok");
            // count constraints
            if(tc==0) printf("    C8-FAIL tc==0\n");
            if(tc>ds) printf("    C9-FAIL tc>ds\n");
            if(lc>ds) printf("    C10-FAIL lc>ds\n");
            if(litc>ds) printf("    C11-FAIL litc>ds\n");
            if(dc>tc) printf("    C12-FAIL dc>tc\n");
            sum+=ds; pos+=blen; bi++;
        } else {
            printf("  [%d] pos=%zu tag=%02x INVALID -> REJECT\n", bi, pos, tag);
            free(s); return (size_t)-1;
        }
        if(bi>1000){ printf("  too many blocks, abort\n"); free(s); return (size_t)-1; }
    }
    free(s);
    printf("  blocks=%d sum=%zu\n", bi, sum);
    return sum;
}

static int do_enc(const char *in, const char *out, int algo){
    size_t ilen=0; uint8_t *ib=readfile(in,&ilen);
    if(!ib) return 1;
    size_t ocap = ilen + 65536 + 16;
    uint8_t *ob=malloc(ocap);
    size_t e = p_enc(ob, ocap, ib, ilen, NULL, (compression_algorithm)algo);
    printf("enc algo=0x%x in=%zu out=%zu cap=%zu dylib=%s\n", algo, ilen, e, ocap, TARGET_DYLIB);
    printf("  enc_scratch=%zu dec_scratch=%zu\n", p_encsz((compression_algorithm)algo), p_decsz((compression_algorithm)algo));
    int rc=0;
    if(e==0){ printf("  ENC returned 0\n"); rc=2; }
    else rc=writefile(out, ob, e);
    free(ib); free(ob);
    return rc;
}

static int do_dec(const char *in, const char *out, long caparg){
    size_t ilen=0; uint8_t *ib=readfile(in,&ilen);
    if(!ib) return 1;
    size_t cap;
    if(caparg>=0) cap=(size_t)caparg;
    else {
        // derive cap via walk sum (parse without print? just re-walk quietly by summing)
        // simplest: allocate 4MB and decode, report ret. then caller checks.
        cap = 4*1024*1024;
    }
    if(cap==0) cap=1;
    uint8_t *ob=malloc(cap);
    memset(ob, 0xA5, cap);
    size_t d = p_dec(ob, cap, ib, ilen, NULL, (compression_algorithm)ALGO_LZMESH);
    printf("dec in=%zu cap=%zu ret=%zu dylib=%s %s\n", ilen, cap, d, TARGET_DYLIB, d==0?"REJECT":"BYTES");
    int rc=0;
    if(out && d>0) rc=writefile(out, ob, d);
    free(ib); free(ob);
    return rc;
}

int main(int argc, char **argv){
    void *h=dlopen(TARGET_DYLIB, RTLD_NOW);
    if(!h){ fprintf(stderr,"dlopen fail: %s\n", dlerror()); return 99; }
    p_enc=(enc_fn)dlsym(h,"compression_encode_buffer");
    p_dec=(dec_fn)dlsym(h,"compression_decode_buffer");
    p_encsz=(sz_fn)dlsym(h,"compression_encode_scratch_buffer_size");
    p_decsz=(sz_fn)dlsym(h,"compression_decode_scratch_buffer_size");
    if(!p_enc||!p_dec||!p_encsz||!p_decsz){ fprintf(stderr,"dlsym fail\n"); return 99; }
    if(argc<2){ fprintf(stderr,"usage: %s enc <in> <out> [algo] | dec <in> [out] [cap] | walk <file>\n", argv[0]); return 2; }
    if(!strcmp(argv[1],"enc") && argc>=4){
        int algo=ALGO_LZMESH; if(argc>=5) algo=(int)strtol(argv[4],NULL,0);
        return do_enc(argv[2],argv[3],algo);
    } else if(!strcmp(argv[1],"dec") && argc>=3){
        const char *out = argc>=4? argv[3]:NULL;
        long cap=-1; if(argc>=5) cap=atol(argv[4]);
        // allow "dec in cap" with 3 args where argv[3] numeric and no out? keep simple: dec in out cap
        return do_dec(argv[2],out,cap);
    } else if(!strcmp(argv[1],"walk") && argc>=3){
        size_t s=walk(argv[2],1);
        return (s==(size_t)-1)? 3:0;
    } else { fprintf(stderr,"bad args\n"); return 2; }
}
