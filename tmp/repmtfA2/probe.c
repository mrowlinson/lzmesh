/* repmtfA2 probe — black-box Apple encoder only, dlopen TARGET_DYLIB.
 * build: xcrun clang -g -O0 -o probe probe.c -ldl
 * usage: ./probe <dylib> <algo_hex> <input.bin> [output.lz]
 * dylib: /usr/lib/libcompression.dylib (host cache) or path to sim dylib.
 * algo: e01/e05/e09 (L1/L5/L9) or full hex e.g. 0xE05.
 * prints: sizes, head/tail hex, block-walk attempt, roundtrip check.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);

static uint32_t rd32le(uint8_t *p){ return ((uint32_t)p[0])|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint16_t rd16le(uint8_t *p){ return (uint16_t)p[0]|((uint16_t)p[1]<<8); }

static void hexdump(uint8_t *b, size_t n, size_t maxb){
  size_t m = n < maxb ? n : maxb;
  for(size_t i=0;i<m;i++) printf("%02x%s", b[i], (i+1<m)?" ":"");
  if(n>maxb) printf(" ...");
  printf("\n");
}

int main(int argc, char **argv){
  if(argc<4){ fprintf(stderr,"usage: %s <dylib> <algo_hex> <input> [output]\n",argv[0]); return 2; }
  const char *dylib = argv[1];
  unsigned algo = (unsigned)strtoul(argv[2], NULL, 16);
  const char *inpath = argv[3];
  const char *outpath = argc>4 ? argv[4] : NULL;

  void *h = dlopen(dylib, RTLD_NOW);
  if(!h){
    /* fallback: bare install name resolves via dyld cache even when /usr/lib file missing */
    h = dlopen("libcompression.dylib", RTLD_NOW);
  }
  if(!h){ fprintf(stderr,"dlopen fail %s: %s\n", dylib, dlerror()); return 3; }
  enc_fn enc = (enc_fn)dlsym(h, "compression_encode_buffer");
  dec_fn dec = (dec_fn)dlsym(h, "compression_decode_buffer");
  sz_fn decsz = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
  sz_fn encsz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
  if(!enc||!dec){ fprintf(stderr,"dlsym fail enc=%p dec=%p\n",(void*)enc,(void*)dec); return 4; }

  FILE *f = fopen(inpath,"rb");
  if(!f){ perror("fopen in"); return 5; }
  fseek(f,0,SEEK_END); long inlen = ftell(f); fseek(f,0,SEEK_SET);
  uint8_t *in = malloc(inlen?inlen:1);
  if(inlen && fread(in,1,inlen,f)!= (size_t)inlen){ perror("fread"); return 6; }
  fclose(f);

  size_t cap = (size_t)inlen + ((size_t)inlen/2) + 2048;
  if(cap < 65536) cap = 65536;
  uint8_t *encb = malloc(cap);
  uint8_t *decb = malloc(inlen?inlen:1);
  size_t e = enc(encb, cap, in, inlen, NULL, (compression_algorithm)algo);
  printf("algo=0x%x src=%ld enc=%zu dec_scratch=%zu enc_scratch=%zu\n",
    algo, inlen, e,
    decsz?(size_t)decsz((compression_algorithm)algo):0,
    encsz?(size_t)encsz((compression_algorithm)algo):0);
  if(e==0){ printf("ENCODE_FAIL\n"); return 7; }
  if(e>cap){ printf("ENCODE_OVERRUN\n"); return 8; }
  printf("head16: "); hexdump(encb, e, 16);
  printf("tail1: %02x\n", encb[e-1]);
  /* block walk attempt per KICKOFF: 00 stored 5+raw, 01 compressed 10+u16@7?, ff term */
  {
    size_t pos=0; int nb=0; size_t rawsum=0;
    size_t pos9=0; size_t rawsum9=0; int ok10=1, ok9=1;
    /* try stride 10+f2 */
    pos=0; rawsum=0; nb=0;
    while(pos<e){
      uint8_t tag=encb[pos];
      if(tag==0xFF){ printf("walk10: term@%zu blocks=%d rawsum=%zu %s\n",pos,nb,rawsum,(pos+1==e && rawsum==(size_t)inlen)?"OK":"MISMATCH"); break; }
      else if(tag==0x00){ if(pos+5>e){printf("walk10: trunc stored\n"); ok10=0; break;} uint32_t raw=rd32le(encb+pos+1); rawsum+=raw; pos+=5+raw; nb++; }
      else if(tag==0x01){ if(pos+10>e){printf("walk10: trunc comp hdr\n"); ok10=0; break;} uint32_t raw=rd32le(encb+pos+1); uint16_t f1=rd16le(encb+pos+5); uint16_t f2=rd16le(encb+pos+7); if(nb==0) printf("walk10: comp0 raw=%u f1=%u f2=%u\n",raw,f1,f2); rawsum+=raw; pos+=10+f2; nb++; if(nb>64){printf("walk10: too many\n"); ok10=0; break;} }
      else { printf("walk10: unknown tag 0x%02x@%zu\n",tag,pos); ok10=0; break; }
    }
    if(pos>=e && encb[e-1]!=0xFF){ printf("walk10: no term\n"); }
    /* try stride 9+f2 */
    pos9=0; rawsum9=0; nb=0;
    while(pos9<e){
      uint8_t tag=encb[pos9];
      if(tag==0xFF){ printf("walk9: term@%zu blocks=%d rawsum=%zu %s\n",pos9,nb,rawsum9,(pos9+1==e && rawsum9==(size_t)inlen)?"OK":"MISMATCH"); break; }
      else if(tag==0x00){ if(pos9+5>e){ ok9=0; break;} uint32_t raw=rd32le(encb+pos9+1); rawsum9+=raw; pos9+=5+raw; nb++; }
      else if(tag==0x01){ if(pos9+9>e){ ok9=0; break;} uint32_t raw=rd32le(encb+pos9+1); uint16_t f2=rd16le(encb+pos9+7); rawsum9+=raw; pos9+=9+f2; nb++; if(nb>64){ ok9=0; break;} }
      else { ok9=0; break; }
    }
    (void)ok10; (void)ok9;
  }
  size_t d = dec(decb, inlen, encb, e, NULL, (compression_algorithm)algo);
  int match = (d==(size_t)inlen && (inlen==0||memcmp(in,decb,inlen)==0));
  printf("dec=%zu match=%d\n", d, match);
  if(outpath){
    FILE *o=fopen(outpath,"wb");
    if(o){ fwrite(encb,1,e,o); fclose(o); printf("wrote %s\n", outpath); }
    else perror("fopen out");
  }
  /* sha-ish: fnv1a of enc for level-identical? check without pasting full bytes */
  {
    uint64_t h64=1469598103934665603ULL;
    for(size_t i=0;i<e;i++){ h64^=encb[i]; h64*=1099511628211ULL; }
    printf("fnv1a=%016llx\n", (unsigned long long)h64);
  }
  return match?0:9;
}
