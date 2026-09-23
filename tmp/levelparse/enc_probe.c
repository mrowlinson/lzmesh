/* levelparse enc_probe — own harness, no LZMESH repo code consulted.
 * Encodes input file with given selector (e01/e05/e09/e00), prints framing walk.
 * Build: xcrun clang -g -O2 -o enc_probe enc_probe.c -lcompression
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint32_t u32le(uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint16_t u16le(uint8_t *p){ return (uint16_t)p[0]|((uint16_t)p[1]<<8); }

static void hexdump(uint8_t *b, size_t n, size_t maxb){
  size_t m = n < maxb ? n : maxb;
  for(size_t i=0;i<m;i++){
    printf("%02x%s", b[i], (i+1)%16==0?"\n":" ");
    if((i+1)%16==0 && i+1<m) printf("  ");
  }
  if(m) printf("\n");
  if(n>maxb) printf("  ... (%zu bytes total)\n", n);
}

int main(int argc, char **argv){
  if(argc<3){ fprintf(stderr,"usage: %s <selector-hex e00|e01|e05|e09> <input> [output-enc]\n",argv[0]); return 2; }
  unsigned sel = (unsigned)strtoul(argv[1],NULL,16);
  compression_algorithm algo = (compression_algorithm)sel;
  const char *inpath = argv[2];
  FILE *f = fopen(inpath,"rb");
  if(!f){ perror("fopen in"); return 1; }
  fseek(f,0,SEEK_END); long inlen = ftell(f); fseek(f,0,SEEK_SET);
  if(inlen<0) inlen=0;
  uint8_t *in = malloc(inlen>0?inlen:1);
  if(inlen>0 && fread(in,1,inlen,f)!=(size_t)inlen){ perror("fread"); return 1; }
  fclose(f);
  size_t enc_cap = (size_t)inlen + 1024*1024 + 64;
  if(enc_cap < 65536) enc_cap = 65536;
  uint8_t *enc = malloc(enc_cap);
  uint8_t *dec = malloc(inlen>0?inlen:1);
  size_t e = compression_encode_buffer(enc, enc_cap, in, inlen, NULL, algo);
  size_t d = 0;
  int match = -1;
  if(e>0 && inlen>0){
    d = compression_decode_buffer(dec, inlen, enc, e, NULL, algo);
    match = (d==(size_t)inlen && memcmp(in,dec,inlen)==0);
  } else if(e==1 && inlen==0){
    d = compression_decode_buffer(dec, 0, enc, e, NULL, algo);
    match = (d==0);
  } else if(e>0 && inlen==0){
    match = -1;
  }
  size_t ds = compression_decode_scratch_buffer_size(algo);
  size_t es = compression_encode_scratch_buffer_size(algo);
  printf("sel=0x%x in=%ld enc=%zu dec=%zu match=%d dec_scratch=%zu enc_scratch=%zu\n",
    sel, inlen, e, d, match, ds, es);
  if(e==0){ printf("ENCODE-FAILED sel=0x%x\n", sel); return 0; }
  if(argc>=4){
    FILE *o=fopen(argv[3],"wb"); if(o){ fwrite(enc,1,e,o); fclose(o); printf("wrote %s %zu bytes\n",argv[3],e);} else perror("fopen out");
  }
  printf("enc-hex(first 256):\n  ");
  hexdump(enc, e, 256);
  /* framing walk (OWN implementation of S2.8 shape, verified below) */
  size_t pos=0; int blk=0; size_t sum_raw=0;
  while(1){
    if(pos>=e){ printf("WALK-ERROR pos %zu >= enc %zu without END\n",pos,e); break; }
    uint8_t tag=enc[pos];
    if(tag==0xFF){
      printf("blk%d END at pos %zu (enc=%zu trailing=%zu)\n",blk,pos,e,e-pos-1);
      break;
    } else if(tag==0x00){
      if(pos+5>e){ printf("WALK-ERROR raw hdr truncated at %zu\n",pos); break; }
      uint32_t rs=u32le(enc+pos+1);
      printf("blk%d RAW pos=%zu raw_size=%u end=%zu\n",blk,pos,rs,pos+5+rs);
      sum_raw+=rs; pos+=5+rs; blk++;
    } else if(tag==0x01){
      if(pos+9>e){ printf("WALK-ERROR comp hdr truncated at %zu\n",pos); break; }
      uint32_t ds2=u32le(enc+pos+1);
      uint16_t bso=u16le(enc+pos+5), ffo=u16le(enc+pos+7);
      size_t blen=(size_t)ffo+10;
      printf("blk%d COMP pos=%zu dec_size=%u bso=%u ffo=%u blen=%zu end=%zu\n",blk,pos,ds2,bso,ffo,blen,pos+blen);
      if(pos+blen>e){ printf("WALK-ERROR comp block overruns enc\n"); break; }
      /* footer */
      if(bso<9||bso>ffo) printf("  !! bso/ffo invalid\n");
      uint8_t *foot=enc+pos+ffo;
      uint16_t flags=u16le(foot+0), tc=u16le(foot+2), lc=u16le(foot+4), litc=u16le(foot+6), dc=u16le(foot+8);
      int mL=flags&7, mT=(flags>>3)&7, mN=(flags>>6)&7, mD=(flags>>9)&7, res=(flags>>12)&15;
      printf("  footer flags=0x%04x mL=%d mT=%d mN=%d mD=%d res=%d tc=%u lc=%u litc=%u dc=%u\n",
        flags,mL,mT,mN,mD,res,tc,lc,litc,dc);
      printf("  byte_region_len=%d bitstream_len=%d\n", (int)(bso>=9?(bso-9):0), (int)(ffo>=bso?(ffo-bso):0));
      /* byte region hex (first 128) */
      if(bso>9){
        size_t brlen=bso-9; size_t hm=brlen<128?brlen:128;
        printf("  byte_region[%zu]: ",brlen);
        for(size_t i=0;i<hm;i++) printf("%02x ",enc[pos+9+i]);
        if(brlen>hm) printf("...");
        printf("\n");
      }
      sum_raw+=ds2; pos+=blen; blk++;
      if(blk>200){ printf("  ... stop after 200 blocks\n"); break; }
    } else {
      printf("WALK-ERROR bad tag 0x%02x at pos %zu\n",tag,pos);
      break;
    }
    if(blk>500) break;
  }
  printf("WALK sum_raw=%zu in=%ld exact=%d\n",sum_raw,inlen,sum_raw==(size_t)inlen);
  free(in); free(enc); free(dec);
  return 0;
}
