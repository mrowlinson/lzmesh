#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef size_t (*enc_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,int);
typedef size_t (*dec_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,int);
typedef size_t (*sz_fn)(int);
static uint64_t fnv(const uint8_t*p,size_t n){uint64_t h=14695981039346656037ULL;for(size_t i=0;i<n;i++){h^=p[i];h*=1099511628211ULL;}return h;}
static uint16_t u16(const uint8_t*p){return (uint16_t)(p[0]|(p[1]<<8));}
static uint32_t u32(const uint8_t*p){return (uint32_t)(p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24));}
typedef struct{const uint8_t*base;size_t nbytes;size_t bitpos;} Lane;
static int lane_read(Lane*l,unsigned nbits,uint32_t*out){
  uint32_t v=0;
  for(unsigned i=0;i<nbits;i++){
    if(l->bitpos>=l->nbytes*8) return -1;
    unsigned b=(l->base[l->bitpos/8]>>(l->bitpos%8))&1;
    v|=(b<<i); l->bitpos++;
  }
  *out=v; return 0;
}
static void hexn(const uint8_t*p,size_t n,size_t maxp){
  size_t m=n<maxp?n:maxp;
  for(size_t i=0;i<m;i++) printf("%02x%s",p[i],i+1<m?" ":"");
  if(n>maxp) printf(" ...(+%zu)",n-maxp);
}
int main(int argc,char**argv){
  if(argc!=4){fprintf(stderr,"usage: %s <algo_hex> <in> <out>\n",argv[0]);return 2;}
  int algo=(int)strtol(argv[1],0,0);
  FILE*f=fopen(argv[2],"rb"); if(!f){perror("in");return 2;}
  fseek(f,0,SEEK_END); long slen=ftell(f); fseek(f,0,SEEK_SET);
  uint8_t*src=malloc(slen>0?slen:1); if(slen>0&&fread(src,1,slen,f)!=(size_t)slen){perror("read");return 2;} fclose(f);
  void*h=dlopen("/usr/lib/libcompression.dylib",RTLD_NOW);
  if(!h){fprintf(stderr,"dlopen fail %s\n",dlerror());return 2;}
  enc_fn E=(enc_fn)dlsym(h,"compression_encode_buffer");
  dec_fn D=(dec_fn)dlsym(h,"compression_decode_buffer");
  sz_fn DS=(sz_fn)dlsym(h,"compression_decode_scratch_buffer_size");
  sz_fn ES=(sz_fn)dlsym(h,"compression_encode_scratch_buffer_size");
  if(!E||!D){fprintf(stderr,"dlsym fail\n");return 2;}
  size_t ds=DS?DS(algo):0, es=ES?ES(algo):0;
  size_t ecap=(size_t)slen*2+1024; if(ecap<1024)ecap=1024;
  uint8_t*enc=malloc(ecap);
  size_t elen=E(enc,ecap,src,slen,NULL,algo);
  uint64_t fh=elen?fnv(enc,elen):0;
  size_t dlen=0; int match=0;
  uint8_t*dec=malloc(slen>0?slen:1);
  if(elen>0){ dlen=D(dec,slen,enc,elen,NULL,algo); match=(dlen==(size_t)slen&&memcmp(src,dec,slen)==0); }
  printf("ENC algo=0x%X src=%ld enc=%zu fnv=%016llx dec=%zu match=%d ds=%zu es=%zu\n",
    algo,slen,elen,(unsigned long long)fh,dlen,match,ds,es);
  if(elen>0){ FILE*o=fopen(argv[3],"wb"); if(o){fwrite(enc,1,elen,o);fclose(o);} }
  if(elen==0){printf("ENCODE-FAIL\n");return 1;}
  // block walk
  size_t pos=0; int bi=0; size_t rawsum=0; int walkok=1;
  while(pos<elen){
    uint8_t tag=enc[pos];
    if(tag==0xFF){ printf("BLK%d END pos=%zu\n",bi,pos); pos++; break; }
    else if(tag==0x00){
      if(pos+5>elen){walkok=0;break;}
      uint32_t ds2=u32(enc+pos+1);
      printf("BLK%d RAW pos=%zu dec=%u blk=%u\n",bi,pos,ds2,5+ds2);
      rawsum+=ds2; pos+=5+ds2; bi++;
    } else if(tag==0x01){
      if(pos+9>elen){walkok=0;break;}
      uint32_t dd=u32(enc+pos+1); uint16_t f1=u16(enc+pos+5), f2=u16(enc+pos+7);
      size_t blk=f2+10;
      size_t byteN=(f1>=9)?(size_t)(f1-9):0;
      size_t bitN=(f2>=f1)?(size_t)(f2-f1):0;
      printf("BLK%d COMP pos=%zu dec=%u f1=%u f2=%u blk=%zu byte=%zu bit=%zu\n",bi,pos,dd,f1,f2,blk,byteN,bitN);
      rawsum+=dd;
      // footer
      if(pos+f2+10>elen){printf(" FOOT-TRUNC\n");walkok=0;break;}
      const uint8_t*fp=enc+pos+f2;
      uint16_t flags=u16(fp),tc=u16(fp+2),lc=u16(fp+4),litc=u16(fp+6),dc=u16(fp+8);
      int m0=flags&7,m1=(flags>>3)&7,m2=(flags>>6)&7,m3=(flags>>9)&7;
      printf(" FOOT flags=0x%04x modes=%d/%d/%d/%d tc=%u lc=%u litc=%u dc=%u\n",flags,m0,m1,m2,m3,tc,lc,litc,dc);
      // byte region
      const uint8_t*br=enc+pos+9, *bend=enc+pos+f1, *cur=br;
      int huf=(m0==2||m1==2||m2==2||m3==2);
      const uint8_t *litP=NULL,*tokP=NULL,*lenP=NULL,*disP=NULL;
      uint8_t litR=0,tokR=0,lenR=0,disR=0;
      size_t litN=0,tokN=0,lenN=0,disN=0;
      int mA[4]={m0,m1,m2,m3}; uint16_t cA[4]={litc,tc,lc,dc};
      const char*nm[4]={"lit","tok","len","dis"};
      int ok=1;
      for(int s=0;s<4;s++){
        int m=mA[s]; uint16_t c=cA[s];
        if(c==0) continue;
        if(m==0){ if(cur+c>bend){printf(" BYTE-OVER %s\n",nm[s]);ok=0;break;}
          if(s==0){litP=cur;litN=c;} else if(s==1){tokP=cur;tokN=c;}
          else if(s==2){lenP=cur;lenN=c;} else{disP=cur;disN=c;}
          cur+=c;
        } else if(m==1){ if(cur+1>bend){printf(" BYTE-OVER %s-rep\n",nm[s]);ok=0;break;}
          uint8_t v=*cur; cur+=1;
          if(s==0){litR=v;litN=c;} else if(s==1){tokR=v;tokN=c;}
          else if(s==2){lenR=v;lenN=c;} else{disR=v;disN=c;}
        } else { /* HUF */ }
      }
      printf(" BYTE cur_used=%ld/%ld %s\n",(long)(cur-br),(long)(bend-br),huf?"HUF-PRESENT":"");
      if(litN>0){ printf(" LIT %s n=%zu : ",m0==1?"REP":"RAW",litN);
        if(m0==1) printf("%02x x%zu",litR,litN); else hexn(litP,litN,16); printf("\n"); }
      if(tokN>0){ printf(" TOK %s n=%zu : ",m1==1?"REP":"RAW",tokN);
        if(m1==1) printf("%02x x%zu",tokR,tokN); else hexn(tokP,tokN,32); printf("\n"); }
      if(lenN>0){ printf(" LEN %s n=%zu : ",m2==1?"REP":"RAW",lenN);
        if(m2==1) printf("%02x x%zu",lenR,lenN); else hexn(lenP,lenN,32); printf("\n"); }
      // distances: symbols + suffix via lanes
      uint8_t*dsyms=NULL; uint64_t*dsts=NULL;
      if(dc>0){
        dsyms=malloc(dc);
        if(m3==0){ if(disP) memcpy(dsyms,disP,dc); else ok=0; }
        else if(m3==1){ memset(dsyms,disR,dc); }
        else { printf(" DIS HUF-symbols, skip\n"); }
        if(m3==0||m3==1){
          printf(" DISSYM : "); hexn(dsyms,dc,32); printf("\n");
          // lanes for suffix
          const uint8_t*rg=enc+pos+f1; size_t rsz=bitN;
          Lane lanes[8]; for(int i=0;i<8;i++){lanes[i].base=NULL;lanes[i].nbytes=0;lanes[i].bitpos=0;}
          int laneok=1;
          if(rsz==0){
            for(int i=0;i<dc;i++){ if((dsyms[i]>>3)!=0) laneok=0; }
            if(!laneok) printf(" SUF: no-bitstream-but-need-bits\n");
          } else {
            unsigned ib=rg[rsz-1]>>3;
            if(ib<1||ib>23){printf(" SUF: bad-index_bits %u\n",ib);laneok=0;}
            else{
              size_t isz=(7*ib+12)/8; if(isz<4)isz=4;
              if(isz>=rsz){printf(" SUF: index>=region\n");laneok=0;}
              else{
                size_t pay=rsz-isz; size_t lens[8]={0}; size_t sum=0;
                for(int i=0;i<7;i++){
                  size_t bo=pay+(i*ib)/8; unsigned sh=(i*ib)%8;
                  size_t avail=elen-(pos+f1);
                  if(bo+4>avail){printf(" SUF: index-load-over lane%d\n",i);laneok=0;break;}
                  uint32_t w=rg[bo]|(rg[bo+1]<<8)|(rg[bo+2]<<16)|(rg[bo+3]<<24);
                  uint32_t v=(w>>sh)&(ib>=32?0xFFFFFFFFu:((ib==32)?0xFFFFFFFFu:((1u<<ib)-1)));
                  lens[i]=v; sum+=v;
                }
                if(sum>pay){printf(" SUF: lane-sum>pay\n");laneok=0;}
                else{
                  lens[7]=pay-sum; size_t off=0;
                  for(int i=0;i<8;i++){lanes[i].base=rg+off;lanes[i].nbytes=lens[i];lanes[i].bitpos=0;off+=lens[i];}
                }
              }
            }
          }
          dsts=malloc(sizeof(uint64_t)*dc);
          if(laneok){
            for(int i=0;i<dc;i++){
              unsigned sb=dsyms[i]>>3, lo=dsyms[i]&7;
              uint32_t suf=0;
              if(sb>0){ int ln=i%8; if(lane_read(&lanes[ln],sb,&suf)!=0){printf(" SUF: lane%d-over dist%d\n",ln,i);laneok=0;break;} }
              uint64_t dd2=((uint64_t)8<<sb)+lo+(uint64_t)8*suf-7;
              dsts[i]=dd2;
            }
            if(laneok){ printf(" DISTS: "); for(int i=0;i<dc;i++)printf("%llu%s",(unsigned long long)dsts[i],i+1<dc?" ":""); printf("\n"); }
            else { free(dsts); dsts=NULL; }
          } else { free(dsts); dsts=NULL; }
          if(m3==1&&dc<=16){ /* REP suffix still per-dist from lanes, already done */ }
        }
      }
      // token decode (needs RAW/REP toks + lens + dsts; no HUF)
      if(!huf&&ok&&tokN>0){
        uint8_t*toks=malloc(tokN);
        if(m1==0) memcpy(toks,tokP,tokN); else memset(toks,tokR,tokN);
        uint8_t*lb=NULL;
        if(lenN>0){ lb=malloc(lenN); if(m2==0) memcpy(lb,lenP,lenN); else memset(lb,lenR,lenN); }
        size_t lcur=0; int di=0; int fail=0;
        printf(" TOKDEC:\n");
        for(size_t ti=0;ti<tokN;ti++){
          uint8_t t=toks[ti];
          unsigned ls=(t>>6)&3, nd=(t>>5)&1;
          unsigned lsh,llim; int ri=-1;
          if(nd){lsh=t&31;llim=31;} else{ri=(t>>3)&3;lsh=t&7;llim=7;}
          // lit
          unsigned lit;
          if(ls!=3) lit=ls;
          else{ if(!lb||lcur>=lenN){fail=1;break;}
            unsigned e=lb[lcur++];
            if(e==255){ if(!lb||lcur+4>lenN){fail=1;break;}
              uint32_t w=lb[lcur]|(lb[lcur+1]<<8)|(lb[lcur+2]<<16)|(lb[lcur+3]<<24); lcur+=4; e=w; }
            lit=3+e; }
          unsigned mc;
          if(lsh!=llim) mc=lsh;
          else{ if(!lb||lcur>=lenN){fail=1;break;}
            unsigned e=lb[lcur++];
            if(e==255){ if(!lb||lcur+4>lenN){fail=1;break;}
              uint32_t w=lb[lcur]|(lb[lcur+1]<<8)|(lb[lcur+2]<<16)|(lb[lcur+3]<<24); lcur+=4; e=w; }
            mc=llim+e; }
          unsigned ml=mc+2;
          if(nd){ if(!dsts||di>=dc){fail=1;break;}
            printf("  T%zu %02x N1 lit=%u mc=%u m=%u D=%llu\n",ti,t,lit,mc,ml,(unsigned long long)dsts[di]); di++;
          } else {
            printf("  T%zu %02x R%d lit=%u mc=%u m=%u\n",ti,t,ri,lit,mc,ml);
          }
        }
        if(fail) printf("  TOKDEC-FAIL lcur=%zu/%zu di=%d/%u\n",lcur,lenN,di,dc);
        else printf("  TOKDEC-END lcur=%zu/%zu di=%d/%u\n",lcur,lenN,di,dc);
        free(toks); if(lb)free(lb);
      } else if(huf) { printf(" TOKDEC-SKIP HUF\n"); }
      if(dsyms)free(dsyms); if(dsts)free(dsts);
      pos+=blk; bi++;
      if(bi>64){printf("TOO-MANY-BLOCKS\n");walkok=0;break;}
    }
  }
  printf("WALK rawsum=%zu srclen=%ld ok=%d endpos=%zu/%zu\n",rawsum,slen,walkok&&rawsum==(size_t)slen,pos,elen);
  return 0;
}
