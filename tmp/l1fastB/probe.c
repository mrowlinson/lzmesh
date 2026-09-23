// l1fastB probe: black-box Apple encoder via dlopen + token decode per S2/S3.
// build: TMPDIR=$PWD/cctmp xcrun clang -g -O0 -o probe probe.c -ldl
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, int);
typedef size_t (*ssz_fn)(int);

static uint16_t rd16(const uint8_t *p){ return (uint16_t)(p[0]|(p[1]<<8)); }
static uint32_t rd32(const uint8_t *p){ return (uint32_t)(p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24)); }
static uint64_t fnv(const uint8_t *p, size_t n){ uint64_t h=1469598103934665603ULL;
  for(size_t i=0;i<n;i++){ h^=p[i]; h*=1099511628211ULL; } return h; }

// ---- lane bit reader (LSB-first, S3.3/S3.4 behaviour; look-ahead within enc buffer) ----
typedef struct { const uint8_t *base; size_t blen; size_t bitpos; } Lane;
static uint32_t lane_read(Lane *l, int n, const uint8_t *enc, size_t enclen, int *err){
  if(n==0) return 0;
  size_t byteoff = l->bitpos/8; int bitoff = l->bitpos%8;
  uint64_t w = 0;
  for(int i=0;i<8;i++){
    const uint8_t *ptr = l->base + byteoff + i;
    uint8_t b = 0;
    if(ptr >= enc && ptr < enc+enclen) b = *ptr; // S3.4.a look-ahead within buffer
    w |= (uint64_t)b << (8*i);
  }
  w >>= bitoff;
  uint32_t v = (uint32_t)(w & (n>=32?0xFFFFFFFFu:((1u<<n)-1u)));
  l->bitpos += n;
  return v;
}

// ---- canonical huffman decode via filled table (S3.7) ----
typedef struct { int maxlen; uint16_t tab[1024]; } HT; // (sym<<8)|len
static int ht_build(HT *h, const uint8_t *lens, int n){
  int cnt[11]={0}, mx=0;
  for(int i=0;i<n;i++){ if(lens[i]>10) return -1; if(lens[i]){cnt[lens[i]]++; if(lens[i]>mx)mx=lens[i];} }
  if(mx==0) return -1;
  int sum=0; for(int i=0;i<n;i++) if(lens[i]) sum += 1<<(10-lens[i]);
  if(sum!=1024) return -2; // Kraft S3.7.c (warn only by caller)
  int code=0, first[11]={0};
  for(int l=1;l<=mx;l++){ code=(code+cnt[l-1])<<1; first[l]=code; }
  int next[11]; memcpy(next,first,sizeof next);
  int tn=1<<mx;
  for(int i=0;i<tn;i++) h->tab[i]=0;
  for(int s=0;s<n;s++){ int L=lens[s]; if(!L) continue;
    int c=next[L]++, rev=0;
    for(int b=0;b<L;b++){ rev=(rev<<1)|((c>>b)&1); }
    for(int idx=rev; idx<tn; idx+=(1<<L)) h->tab[idx]=(uint16_t)((s<<8)|L);
  }
  h->maxlen=mx; return 0;
}
static int ht_dec(HT *h, Lane *lanes, int li, const uint8_t *enc, size_t enclen, int *err){
  Lane tmp = lanes[li];
  uint32_t key = lane_read(&tmp, h->maxlen, enc, enclen, err);
  uint16_t e = h->tab[key & ((1<<h->maxlen)-1)];
  int L = e & 0xFF;
  if(L==0){ *err=1; return -1; }
  lanes[li].bitpos += L; // consume only L bits
  return e>>8;
}

// decode one HUFFMAN substream header+symbols (S3.8), round-robin i%8 (S3.5)
static int huff_stream(Lane *lanes, const uint8_t *enc, size_t enclen, int count,
                       uint8_t *out, int *err){
  uint8_t mlens[11];
  for(int i=0;i<11;i++) mlens[i]=(uint8_t)lane_read(&lanes[0],3,enc,enclen,err);
  uint32_t gbm = lane_read(&lanes[0],32,enc,enclen,err);
  if(gbm==0){ *err=1; return -1; }
  HT meta; int kr = ht_build(&meta, mlens, 11);
  if(kr<0){ *err=1; return -1; }
  int used=0; for(int g=0;g<32;g++) if(gbm&(1u<<g)) used+=8;
  uint8_t lens[256]; memset(lens,0,256);
  uint8_t flat[256]; int fi=0;
  for(int i=0;i<used;i++){ int s=ht_dec(&meta,lanes,i%8,enc,enclen,err); if(*err)return -1; flat[fi++]=(uint8_t)s; }
  fi=0;
  for(int g=0;g<32;g++) if(gbm&(1u<<g)) for(int k=0;k<8;k++) lens[8*g+k]=flat[fi++];
  HT main; if(ht_build(&main,lens,256)<0){ *err=1; return -1; }
  for(int i=0;i<count;i++){ int s=ht_dec(&main,lanes,i%8,enc,enclen,err); if(*err)return -1; out[i]=(uint8_t)s; }
  return 0;
}

static uint8_t *xread(const char *p, size_t *n){
  FILE *f=fopen(p,"rb"); if(!f){perror(p);exit(1);} fseek(f,0,SEEK_END); *n=ftell(f); fseek(f,0,SEEK_SET);
  uint8_t *b=malloc(*n?*n:1); if(*n && !fread(b,1,*n,f)){perror("read");exit(1);} fclose(f); return b;
}

int main(int argc, char **argv){
  if(argc<3){ fprintf(stderr,"usage: probe in.bin level[0xE01|0xE05] [out.lz]\n"); return 1; }
  size_t sn=0; uint8_t *src=xread(argv[1],&sn);
  int level=(int)strtol(argv[2],0,0);
  void *h=dlopen("/usr/lib/libcompression.dylib",RTLD_NOW);
  if(!h){ fprintf(stderr,"dlopen fail %s\n",dlerror()); return 1; }
  enc_fn E=(enc_fn)dlsym(h,"compression_encode_buffer");
  dec_fn D=(dec_fn)dlsym(h,"compression_decode_buffer");
  ssz_fn DS=(ssz_fn)dlsym(h,"compression_decode_scratch_buffer_size");
  ssz_fn ES=(ssz_fn)dlsym(h,"compression_encode_scratch_buffer_size");
  if(!E||!D||!DS||!ES){ fprintf(stderr,"dlsym fail\n"); return 1; }
  printf("DS=%zu ES=%zu level=0x%X src=%zu\n",DS(level),ES(level),level,sn);
  size_t ecap=sn+1024; uint8_t *enc=malloc(ecap);
  size_t en=E(enc,ecap,src,sn,NULL,level);
  printf("ENC=%zu FNV=%016llx\n",en,(unsigned long long)fnv(enc,en));
  if(argc>3){ FILE *f=fopen(argv[3],"wb"); fwrite(enc,1,en,f); fclose(f); }
  uint8_t *dec=malloc(sn?sn:1); size_t dn=D(dec,sn,enc,en,NULL,level);
  printf("DEC=%zu ROUNDTRIP=%d\n",dn,(dn==sn&&!memcmp(src,dec,sn)));
  // ---- block walk S2.8 ----
  size_t pos=0; int bi=0; uint32_t recent[4]={1,1,1,1}; size_t outpos=0;
  int lit0done = 0;
  while(pos<en){
    uint8_t tag=enc[pos];
    if(tag==0xFF){ printf("BLK-END @%zu\n",pos); break; }
    if(tag==0x00){ uint32_t ds=rd32(enc+pos+1);
      printf("BLK%d RAW ds=%u\n",bi,ds); outpos+=ds; pos+=5+ds; bi++; continue; }
    if(tag!=0x01){ printf("BLK%d BADTAG %02x\n",bi,tag); break; }
    uint32_t ds=rd32(enc+pos+1); uint16_t bo=rd16(enc+pos+5), fo=rd16(enc+pos+7);
    const uint8_t *blk=enc+pos;
    uint16_t flags=rd16(blk+fo); uint16_t tc=rd16(blk+fo+2), lc=rd16(blk+fo+4),
             litc=rd16(blk+fo+6), dc=rd16(blk+fo+8);
    int mode[4]={(flags>>0)&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7};
    size_t rsz=(fo>bo)?(size_t)(fo-bo):0;
    printf("BLK%d COMP ds=%u bo=%u fo=%u flags=%04x modes=%d%d%d%d tc=%u lc=%u litc=%u dc=%u rsz=%zu\n",
      bi,ds,bo,fo,flags,mode[0],mode[1],mode[2],mode[3],tc,lc,litc,dc,rsz);
    // lanes
    Lane lanes[8]; int lanesok = rsz>0;
    size_t payload=0;
    if(lanesok){
      int ib = blk[fo-1]>>3;
      size_t isz = (7*ib+12)/8; if(isz<4)isz=4;
      payload = rsz-isz;
      size_t off=0;
      for(int i=0;i<7;i++){
        size_t bit=i*ib, by=payload+bit/8; int bsh=bit%8;
        uint32_t w=0;
        for(int k=0;k<4;k++){ size_t ix=by+k; uint8_t b=0; // ix = region offset (S3.3.f)
          const uint8_t *ptr=blk+bo+ix;
          if(ix < rsz) b=blk[bo+ix];
          else if(ptr>=enc&&ptr<enc+en) b=*ptr; // u32 load may reach footer
          w|=(uint32_t)b<<(8*k); }
        size_t llen = ib?((w>>bsh)&(ib>=32?0xFFFFFFFFu:((1u<<ib)-1u))):0;
        lanes[i].base=blk+bo+off; lanes[i].blen=llen; lanes[i].bitpos=0; off+=llen;
      }
      lanes[7].base=blk+bo+off; lanes[7].blen=payload>off?payload-off:0; lanes[7].bitpos=0;
      printf("LANES ib=%d isz=%zu payload=%zu lens=%zu,%zu,%zu,%zu,%zu,%zu,%zu,%zu\n",ib,isz,payload,
        lanes[0].blen,lanes[1].blen,lanes[2].blen,lanes[3].blen,
        lanes[4].blen,lanes[5].blen,lanes[6].blen,lanes[7].blen);
    } else memset(lanes,0,sizeof lanes);
    // substreams
    uint8_t *ss[4]={0}; size_t scnt[4]={litc,tc,lc,dc};
    const char *sname[4]={"LIT","TOK","LEN","DIS"};
    size_t bcurs=9; int err=0;
    for(int s=0;s<4;s++){
      ss[s]=malloc(scnt[s]?scnt[s]:1);
      if(scnt[s]==0){ printf("SS-%s count=0 mode=%d\n",sname[s],mode[s]); continue; }
      if(mode[s]==0){ memcpy(ss[s],blk+bcurs,scnt[s]); bcurs+=scnt[s]; }
      else if(mode[s]==1){ memset(ss[s],blk[bcurs],scnt[s]); bcurs+=1; }
      else if(mode[s]==2){ if(!lanesok){err=1;} else if(huff_stream(lanes,enc,en,(int)scnt[s],ss[s],&err)){err=1;} }
      else err=1;
      printf("SS-%s mode=%d count=%zu err=%d\n",sname[s],mode[s],scnt[s],err);
      if(scnt[s]<=32||s>=1&&scnt[s]<=64){ printf("SS-%s bytes:",sname[s]);
        for(size_t i=0;i<scnt[s]&&i<64;i++) printf(" %02x",ss[s][i]); printf("\n"); }
      if(err) break;
    }
    // distance suffix pass (S3.6.b/S3.11), only if no err and dc>0
    uint32_t *dists=NULL;
    if(!err && dc>0){
      dists=malloc(sizeof(uint32_t)*dc);
      for(uint32_t i=0;i<dc;i++){
        int sb=(ss[3][i]>>3)&31, lo=ss[3][i]&7;
        uint32_t suf=lane_read(&lanes[i%8],sb,enc,en,&err);
        dists[i]=(uint32_t)((8u<<sb)+lo+8u*suf-7);
      }
      printf("DISTS:"); for(uint32_t i=0;i<dc;i++) printf(" %u",dists[i]); printf(" err=%d\n",err);
    }
    // token replay (S3.9/S3.10/S3.12) incl first-byte rule S4.1
    if(!err){
      size_t lenc=0; uint32_t di=0; size_t litused=0;
      size_t bstart=outpos;
      if(outpos==0 && !lit0done){ outpos++; litused++; lit0done=1; }
      for(uint32_t t=0;t<tc;t++){
        uint8_t tok=ss[1][t];
        int ls=(tok>>6)&3, nd=(tok>>5)&1;
        int lim = nd?31:7, rslot=nd?-1:((tok>>3)&3);
        int lsh = nd?(tok&31):(tok&7);
        // decode_len
        size_t lr, mc;
        if(ls!=3) lr=ls; else { uint8_t e=ss[2][lenc++];
          if(e==255){ uint32_t w=rd32(ss[2]+lenc); lenc+=4; lr=3+(size_t)w; } else lr=3+e; }
        if(lsh!=lim) mc=(size_t)lsh; else { uint8_t e=ss[2][lenc++];
          if(e==255){ uint32_t w=rd32(ss[2]+lenc); lenc+=4; mc=(size_t)lim+w; } else mc=(size_t)lim+e; }
        size_t ml=mc+2;
        uint32_t dd; int sel;
        if(nd){ if(di>=dc){printf("TOKDEC-ERR dist exhausted\n");err=1;break;} dd=dists[di++]; sel=4; }
        else { dd=recent[rslot]; sel=rslot; }
        for(int j=(sel<3?sel:3); j>=1; j--) recent[j]=recent[j-1];
        recent[0]=dd;
        size_t mpos=outpos+lr; int mok=(mpos+ml<=sn&&mpos>=dd&&!memcmp(src+mpos,src+mpos-dd,ml));
        if(!mok) err=1;
        printf("T%d tok=%02x %s lit=%zu m=%zu D=%u R={%u,%u,%u,%u} outpos=%zu MOK=%d\n",t,tok,
          nd?"N1":(rslot==0?"R0":rslot==1?"R1":rslot==2?"R2":"R3"),lr,ml,dd,
          recent[0],recent[1],recent[2],recent[3],outpos,mok);
        outpos+=lr+ml; litused+=lr;
      }
      printf("TOKDEC-END outpos=%zu expect=%zu litused=%zu/%u lenc=%zu/%u di=%u/%u err=%d\n",
        outpos,bstart+ds,litused,litc,lenc,lc,di,dc,err);
    }
    for(int s=0;s<4;s++) free(ss[s]); free(dists);
    if(err) printf("BLK%d DECODE-ERR\n",bi);
    pos+=fo+10; bi++;
  }
  printf("WALK-END blocks=%d\n",bi);
  return 0;
}
