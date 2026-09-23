#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint32_t rd32le(uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint16_t rd16le(uint8_t *p){ return (uint16_t)p[0]|((uint16_t)p[1]<<8); }

// walk blocks; fills ends[] with end offsets of each block (excl END), returns nblocks, sets endpos
static int walk(uint8_t *s, size_t n, size_t *ends, int maxends, size_t *endpos, size_t *dec_sum){
  size_t pos=0; int nb=0; size_t ds=0;
  while(pos<n){
    uint8_t tag=s[pos];
    if(tag==0xFF){ *endpos=pos; *dec_sum=ds; return nb; }
    else if(tag==0x00){
      if(pos+5>n) return -1;
      uint32_t d=rd32le(s+pos+1);
      ds+=d;
      if(nb<maxends) ends[nb]=pos+5+d;
      nb++;
      pos+=5+d;
    } else if(tag==0x01){
      if(pos+9>n) return -1;
      uint32_t d=rd32le(s+pos+1);
      uint16_t fo=rd16le(s+pos+7);
      ds+=d;
      if(nb<maxends) ends[nb]=pos+fo+10;
      nb++;
      pos+=fo+10;
    } else return -2;
    if(pos>n) return -3;
  }
  return -4;
}
static size_t prefix_match(uint8_t *a, uint8_t *b, size_t n){
  size_t i=0; while(i<n && a[i]==b[i]) i++; return i;
}

typedef struct { const char *name; size_t cut; } Cut;
typedef struct { const char *name; size_t cap; } Cap;

static void run_one(const char *id, uint8_t *in, size_t inlen, uint8_t *enc, size_t enclen){
  size_t ends[64]; size_t endpos=0, decsum=0;
  int nb = walk(enc,enclen,ends,64,&endpos,&decsum);
  printf("## %s inlen=%zu enclen=%zu nblocks=%d endpos=%zu decsum=%zu walk=%s\n",
    id,inlen,enclen,nb,endpos,decsum, (nb>=0 && endpos==enclen-1 && decsum==inlen)?"OK":"ODD");
  printf("   blocks:");
  for(int i=0;i<nb && i<64;i++) printf(" %zu(tag=%02x)",ends[i],enc[i==0?0:ends[i-1]]);
  printf("\n");
  // hex head
  printf("   head:");
  for(size_t i=0;i<enclen && i<32;i++) printf(" %02x",enc[i]);
  printf("%s\n", enclen>32?" ...":"");

  // build cut list
  Cut cuts[16]; int nc=0;
  cuts[nc++]=(Cut){"full",enclen};
  if(enclen>=1) cuts[nc++]=(Cut){"missFF",enclen-1};
  for(int i=0;i<nb && nc<12;i++){ char *nm=malloc(16); snprintf(nm,16,"blk%dend",i); cuts[nc++]=(Cut){nm,ends[i]}; }
  // mid first block
  if(nb>0){
    size_t b0len=ends[0];
    if(b0len>4) cuts[nc++]=(Cut){"midB0",b0len/2};
    // mid footer if compressed
    if(enc[0]==0x01 && b0len>=10){
      uint16_t fo=rd16le(enc+7);
      cuts[nc++]=(Cut){"midF0",(size_t)fo+5};
    }
  }
  if(enclen>2) cuts[nc++]=(Cut){"midH2",2};
  cuts[nc++]=(Cut){"cut0",0};

  // capacity set depends on cut (need prefix sum); compute per cut
  for(int ci=0;ci<nc;ci++){
    size_t cut=cuts[ci].cut;
    if(cut>enclen) continue;
    // prefix complete blocks before cut
    size_t prefsum=0;
    for(int i=0;i<nb;i++){
      if(ends[i]<=cut){
        size_t bstart=(i==0?0:ends[i-1]);
        uint8_t tag=enc[bstart];
        if(tag==0x00) prefsum+=rd32le(enc+bstart+1);
        else if(tag==0x01) prefsum+=rd32le(enc+bstart+1);
      }
    }
    size_t exact=inlen;
    size_t half=exact/2;
    // cap list
    struct {const char *n; long long v;} caps[]={
      {"exact",(long long)exact},
      {"plus1",(long long)exact+1},
      {"minus1",(long long)exact-1},
      {"half",(long long)half},
      {"double",(long long)exact*2},
      {"huge",(long long)exact*4+1024},
      {"prefix",(long long)prefsum},
    };
    int ncap=7;
    for(int k=0;k<ncap;k++){
      long long cv=caps[k].v;
      if(cv<0) continue;
      size_t cap=(size_t)cv;
      // guard huge alloc
      if(cap>8*1024*1024) cap=8*1024*1024;
      uint8_t *dst=malloc(cap?cap:1);
      if(!dst){ printf("malloc fail cap=%zu\n",cap); continue; }
      memset(dst,0xAA,cap?cap:1);
      size_t ret=0;
      // empty-dst edge: pass non-null with 0 size is fine
      ret=compression_decode_buffer(dst,cap,enc,cut,NULL,COMPRESSION_LZMESH);
      size_t mlen=0;
      int prefix_ok=-1; // -1 n/a
      if(cap>0){
        size_t cmpn = ret<inlen?ret:inlen;
        // check dst[0:ret] vs in[0:ret] when ret<=cap and ret<=inlen
        if(ret<=cap && ret<=inlen){
          prefix_ok = (ret==0)?-1:(memcmp(dst,in,ret)==0);
        } else if(ret<=cap && ret>inlen){
          // ret exceeds input: check first inlen bytes + extra?
          prefix_ok = (memcmp(dst,in,inlen)==0)?2:0;
        }
        // longest leading match (up to min(cap,inlen))
        size_t lim = cap<inlen?cap:inlen;
        mlen=prefix_match(dst,in,lim);
        // if ret==0 but mlen>0 => silent partial write
      } else {
        prefix_ok=-1; mlen=0;
      }
      // tail sentinel: check byte at mlen (if mlen<cap) is AA => writes stopped at mlen?
      const char *pok = prefix_ok==-1?"n/a":(prefix_ok==1?"Y":(prefix_ok==2?"Y+extra":"N"));
      printf("R %s cut=%s(%zu) cap=%s(%zu) prefsum=%zu ret=%zu mlen=%zu pok=%s\n",
        id,cuts[ci].name,cut,caps[k].n,cap,prefsum,ret,mlen,pok);
      // extra detail when surprising: dump first 16 dst bytes if ret!=0 or mlen!=0
      free(dst);
    }
  }
  for(int i=0;i<nc;i++) if(cuts[i].name[0]=='b'&&cuts[i].name[1]=='l') free((void*)cuts[i].name);
}

int main(void){
  printf("dec_scratch=%zu enc_scratch=%zu\n",
    compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
    compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
  // inputs
  static uint8_t inA[1]={ 'A' };
  static uint8_t inB[1000]; memset(inB,'A',sizeof inB);
  static uint8_t inC[100000]; for(size_t i=0;i<sizeof inC;i++) inC[i]="ABCD"[i%4];
  static uint8_t *enc = NULL;
  size_t maxin=100000;
  enc=malloc(maxin*2+4096);
  // A
  size_t eA=compression_encode_buffer(enc,maxin*2+4096,inA,sizeof inA,NULL,COMPRESSION_LZMESH);
  static uint8_t eAbuf[4096]; memcpy(eAbuf,enc,eA);
  run_one("A1",inA,sizeof inA,eAbuf,eA);
  // B
  size_t eB=compression_encode_buffer(enc,maxin*2+4096,inB,sizeof inB,NULL,COMPRESSION_LZMESH);
  static uint8_t eBbuf[8192]; memcpy(eBbuf,enc,eB);
  run_one("B1K-run",inB,sizeof inB,eBbuf,eB);
  // C
  size_t eC=compression_encode_buffer(enc,maxin*2+4096,inC,sizeof inC,NULL,COMPRESSION_LZMESH);
  uint8_t *eCbuf=malloc(eC); memcpy(eCbuf,enc,eC);
  run_one("C100K-pat",inC,sizeof inC,eCbuf,eC);
  free(eCbuf); free(enc);
  return 0;
}
