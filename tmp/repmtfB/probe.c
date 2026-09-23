/* repmtfB probe: black-box Apple encoder via dlopen. No disasm. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*, size_t, const uint8_t*, size_t, void*, compression_algorithm);
typedef size_t (*sz_fn)(compression_algorithm);

static uint64_t fnv1a64(const uint8_t *p, size_t n) {
  uint64_t h = 14695981039346656037ULL;
  for (size_t i = 0; i < n; i++) { h ^= p[i]; h *= 1099511628211ULL; }
  return h;
}
static uint32_t u32le(const uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint16_t u16le(const uint8_t *p){ return (uint16_t)p[0]|((uint16_t)p[1]<<8); }
static void hexdump(const uint8_t *p, size_t n, size_t maxb) {
  size_t m = n < maxb ? n : maxb;
  for (size_t i = 0; i < m; i++) printf("%02x%s", p[i], i+1<m?" ":"");
  if (n > maxb) printf(" ...(+%zu)", n-maxb);
}

int main(int argc, char **argv) {
  if (argc != 4) { fprintf(stderr,"usage: %s <in.bin> <out.lz> <0|1|5|9>\n",argv[0]); return 2; }
  const char *inpath=argv[1], *outpath=argv[2];
  int lvl=atoi(argv[3]);
  int alg=0;
  if (lvl==0) alg=0xE00; else if (lvl==1) alg=0xE01; else if (lvl==5) alg=0xE05; else if (lvl==9) alg=0xE09;
  else { fprintf(stderr,"bad level\n"); return 2; }
  FILE *f=fopen(inpath,"rb"); if(!f){perror("fopen in");return 1;}
  fseek(f,0,SEEK_END); long slen=ftell(f); fseek(f,0,SEEK_SET);
  uint8_t *src=malloc(slen? (size_t)slen:1); if(!src) return 1;
  if (slen>0 && fread(src,1,(size_t)slen,f)!=(size_t)slen){perror("fread");return 1;}
  fclose(f);
  size_t enc_cap=(size_t)slen+131072+64;
  uint8_t *enc=malloc(enc_cap); uint8_t *dec=malloc(slen? (size_t)slen:1);
  if(!enc||!dec) return 1;
  void *h=dlopen("/usr/lib/libcompression.dylib",RTLD_NOW);
  if(!h){ fprintf(stderr,"dlopen fail: %s\n",dlerror()); return 1; }
  enc_fn E=(enc_fn)dlsym(h,"compression_encode_buffer");
  dec_fn D=(dec_fn)dlsym(h,"compression_decode_buffer");
  sz_fn Es=(sz_fn)dlsym(h,"compression_encode_scratch_buffer_size");
  sz_fn Ds=(sz_fn)dlsym(h,"compression_decode_scratch_buffer_size");
  if(!E||!D||!Es||!Ds){fprintf(stderr,"dlsym fail\n");return 1;}
  size_t esz=Es((compression_algorithm)alg), dsz=Ds((compression_algorithm)alg);
  size_t elen=E(enc,enc_cap,src,(size_t)slen,NULL,(compression_algorithm)alg);
  if(elen==0){ printf("src%ld enc0 FAIL enc_scratch%zu dec_scratch%zu\n",(long)slen,esz,dsz); return 0; }
  FILE *g=fopen(outpath,"wb"); if(g){fwrite(enc,1,elen,g);fclose(g);}
  size_t dlen=D(dec,(size_t)slen,enc,elen,NULL,(compression_algorithm)alg);
  int match=(dlen==(size_t)slen && (slen==0||memcmp(src,dec,(size_t)slen)==0));
  uint64_t fnv=fnv1a64(enc,elen);
  /* block walk */
  size_t pos=0; int nblk=0; size_t rawsum=0; long term_at=-1; int walk_ok=1;
  printf("SRC=%ld ENC=%zu DEC=%zu MATCH=%d FNV=%016llx ENCSCR=%zu DECSCR=%zu ALG=0x%x\n",
    (long)slen,elen,dlen,match,(unsigned long long)fnv,esz,dsz,alg);
  printf("HEAD16: "); hexdump(enc,elen<16?elen:16,16); printf("\n");
  if(elen>16){ printf("TAIL16: "); hexdump(enc+elen-16,16,16); printf("\n"); }
  while(pos<elen){
    uint8_t tag=enc[pos];
    if(tag==0xFF){ term_at=(long)pos; nblk++; break; }
    else if(tag==0x00){
      if(pos+5>elen){walk_ok=0;printf("BLK%d raw trunc\n",nblk);break;}
      uint32_t rs=u32le(enc+pos+1);
      printf("BLK%d RAW pos%zu raw%u tot%u\n",nblk,pos,rs,5+rs);
      rawsum+=rs; pos+=5+(size_t)rs; nblk++;
    } else if(tag==0x01){
      if(pos+9>elen){walk_ok=0;printf("BLK%d comp hdr trunc\n",nblk);break;}
      uint32_t ds=u32le(enc+pos+1); uint16_t f1=u16le(enc+pos+5); uint16_t f2=u16le(enc+pos+7);
      size_t blklen=(size_t)f2+10;
      printf("BLK%d COMP pos%zu dec%u f1=%u f2=%u blklen%zu bytereg%u bitreg%u\n",
        nblk,pos,ds,f1,f2,blklen, f1>=9?f1-9:0, f2>=f1?f2-f1:0);
      rawsum+=ds;
      if(pos+f2+10>elen){walk_ok=0;printf("  footer beyond enc\n");break;}
      const uint8_t *ft=enc+pos+f2;
      uint16_t flags=u16le(ft+0), tc=u16le(ft+2), lc=u16le(ft+4), litc=u16le(ft+6), dc=u16le(ft+8);
      int m0=flags&7, m1=(flags>>3)&7, m2=(flags>>6)&7, m3=(flags>>9)&7;
      printf("  FOOT flags=0x%04x tc=%u lc=%u litc=%u dc=%u modes=%d/%d/%d/%d rsv=%d\n",
        flags,tc,lc,litc,dc,m0,m1,m2,m3,(flags>>12)&15);
      /* byte region cursor */
      size_t bstart=pos+9, bend=pos+f1;
      size_t cur=bstart;
      const char *names[4]={"lit","tok","len","dist"};
      int modes[4]={m0,m1,m2,m3}; uint16_t counts[4]={litc,tc,lc,dc};
      for(int s=0;s<4;s++){
        uint16_t c=counts[s]; int m=modes[s];
        if(c==0){ printf("  %s: cnt0 mode%d none\n",names[s],m); continue; }
        if(m==0){ /* RAW */
          if(cur+c>bend){printf("  %s: RAW cnt%u OVERFLOW cur%zu bend%zu\n",names[s],c,cur,bend);cur=bend;continue;}
          printf("  %s: RAW cnt%u @%zu: ",names[s],c,cur-pos);
          /* tok/dist/len full if small else head+tail; lit head only */
          if(s==1||s==3||s==2){ hexdump(enc+cur,c,c>64?64:c); if(c>64)printf(" (full in .dump)"); }
          else { hexdump(enc+cur,c,c>32?32:c); if(c>32)printf(" ..."); }
          printf("\n");
          /* for tokens also decode fields */
          if(s==1 && c<=64){
            printf("  tokdec:");
            for(uint16_t i=0;i<c;i++){
              uint8_t t=enc[cur+i];
              int lit=t>>6, nd=(t>>5)&1;
              if(nd){ int ll=t&31; printf(" [0x%02x L%d N1 len%d]",t,lit,ll); }
              else { int ri=(t>>3)&3, ll=t&7; printf(" [0x%02x L%d R%d len%d]",t,lit,ri,ll); }
            }
            printf("\n");
          }
          cur+=c;
        } else if(m==1){ /* REPEAT */
          if(cur+1>bend){printf("  %s: REP cnt%u OVERFLOW\n",names[s],c);continue;}
          printf("  %s: REP cnt%u byte=0x%02x @%zu\n",names[s],c,enc[cur],cur-pos);
          if(s==1){ uint8_t t=enc[cur]; int lit=t>>6, nd=(t>>5)&1;
            if(nd) printf("  tokdec: [0x%02x L%d N1 len%d] x%u\n",t,lit,t&31,c);
            else printf("  tokdec: [0x%02x L%d R%d len%d] x%u\n",t,lit,(t>>3)&3,t&7,c);
          }
          cur+=1;
        } else if(m==2){
          printf("  %s: HUF cnt%u (lanes)\n",names[s],c);
        } else {
          printf("  %s: mode%d cnt%u ?\n",names[s],m,c);
        }
      }
      printf("  bytecur_end=%zu bend=%zu leftover=%ld\n",cur,bend,(long)bend-(long)cur);
      size_t bitstart=pos+f1, bitend=pos+f2;
      if(bitend>bitstart){
        size_t bl=bitend-bitstart;
        printf("  BITREG len%zu: ",bl); hexdump(enc+bitstart,bl,bl>64?64:bl); printf("\n");
        if(bl>=1){ uint8_t last=enc[bitend-1]; printf("  idxbits=%u\n",last>>3); }
      } else printf("  BITREG empty\n");
      pos+=blklen; nblk++;
      if(nblk>200){printf("  ... too many blocks, stop dump\n"); break;}
    } else { walk_ok=0; printf("BLK%d BADTAG 0x%02x @%zu\n",nblk,tag,pos); break; }
  }
  int ok = walk_ok && term_at==(long)elen-1 && rawsum==(size_t)slen;
  printf("WALK blocks%d rawsum%zu term@%ld ok%d\n",nblk,rawsum,term_at,ok);
  free(src); free(enc); free(dec);
  return 0;
}
