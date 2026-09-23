/* rep3dead harness — own dlopen, no link-time libcompression.
 * build: xcrun clang -g -O0 -o harness harness.c -ldl
 * usage: ./harness <in> <enc> <dec> <algo_hex>
 * wall: clean-room. Apple binary only via dlopen. no third-party reads.
 */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*scratch_fn)(compression_algorithm);

static void hexdump(const uint8_t *b, size_t n, size_t max) {
  size_t m = n < max ? n : max;
  for (size_t i=0;i<m;i++) printf("%02x%s", b[i], (i+1<m)?" ":"");
  if (n>m) printf(" ...");
  printf("\n");
}

int main(int argc, char **argv) {
  if (argc!=5) { fprintf(stderr,"usage: %s <in> <enc> <dec> <algo_hex>\n",argv[0]); return 2; }
  const char *in_p=argv[1], *enc_p=argv[2], *dec_p=argv[3];
  unsigned algo=0; sscanf(argv[4],"%x",&algo);

  void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
  if (!h) { fprintf(stderr,"dlopen fail: %s\n", dlerror()); return 3; }
  enc_fn enc=(enc_fn)dlsym(h,"compression_encode_buffer");
  dec_fn dec=(dec_fn)dlsym(h,"compression_decode_buffer");
  scratch_fn dec_scratch=(scratch_fn)dlsym(h,"compression_decode_scratch_buffer_size");
  scratch_fn enc_scratch=(scratch_fn)dlsym(h,"compression_encode_scratch_buffer_size");
  if (!enc||!dec) { fprintf(stderr,"dlsym fail\n"); return 4; }

  FILE *f=fopen(in_p,"rb"); if(!f){perror("in");return 5;}
  fseek(f,0,SEEK_END); long in_n=ftell(f); fseek(f,0,SEEK_SET);
  uint8_t *in=malloc(in_n?in_n:1);
  if(in_n>0 && fread(in,1,in_n,f)!=(size_t)in_n){perror("read");return 6;}
  fclose(f);

  size_t enc_cap = (size_t)in_n + 1024 + 128;
  if (enc_cap < 1024) enc_cap=1024;
  uint8_t *encb=malloc(enc_cap);
  uint8_t *decb=malloc(in_n?in_n:1);

  size_t ds = dec_scratch?dec_scratch((compression_algorithm)algo):0;
  size_t es = enc_scratch?enc_scratch((compression_algorithm)algo):0;

  size_t e1 = enc(encb, enc_cap, in, in_n, NULL, (compression_algorithm)algo);
  /* determinism: second encode */
  uint8_t *encb2=malloc(enc_cap);
  size_t e2 = enc(encb2, enc_cap, in, in_n, NULL, (compression_algorithm)algo);
  int det = (e1==e2)&&(e1==0||memcmp(encb,encb2,e1)==0);

  size_t d=0; int mok=0;
  if (e1>0) {
    d = dec(decb, in_n, encb, e1, NULL, (compression_algorithm)algo);
    mok = (d==(size_t)in_n)&&(in_n==0||memcmp(in,decb,in_n)==0);
  } else {
    d=0; mok=(in_n==0);
  }

  if (e1>0) { FILE *o=fopen(enc_p,"wb"); fwrite(encb,1,e1,o); fclose(o); }
  else { FILE *o=fopen(enc_p,"wb"); fclose(o); }
  if (d>0) { FILE *o=fopen(dec_p,"wb"); fwrite(decb,1,d,o); fclose(o); }
  else { FILE *o=fopen(dec_p,"wb"); fclose(o); }

  printf("in=%ld enc=%zu dec=%zu mok=%d det=%d dec_scratch=%zu enc_scratch=%zu algo=0x%x\n",
    in_n,e1,d,mok,det,ds,es,algo);
  printf("enc_hex: "); hexdump(encb,e1,64);
  if (e1!=e2) printf("NONDET e1=%zu e2=%zu\n",e1,e2);
  free(in); free(encb); free(encb2); free(decb);
  dlclose(h);
  return mok?0:1;
}
