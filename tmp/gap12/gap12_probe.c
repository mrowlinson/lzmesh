/* gap12_probe.c — GAP-12 API/ABI contract battery, host leg only.
 * One cell per process invocation; each codec call runs in forked child
 * with MAP_SHARED arena so parent survives child SIGSEGV and dumps bytes.
 * Harness exits 0 always (codec crash recorded in transcript, not as harness crash).
 * Build: cc -g -O0 -o gap12_probe gap12_probe.c -lpthread
 * Usage: ./gap12_probe CELL [SUB] [N]  (N unused; runner loops for repeats)
 * Transcript: stdout line-buffered, fflush after every line.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <unistd.h>
#include <errno.h>
#include <dlfcn.h>
#include <signal.h>
#include <pthread.h>
#include <sys/mman.h>
#include <sys/wait.h>
#include <sys/time.h>

typedef int calg_t;
typedef size_t (*enc_fn_t)(uint8_t*,size_t,const uint8_t*,size_t,void*,calg_t);
typedef size_t (*dec_fn_t)(uint8_t*,size_t,const uint8_t*,size_t,void*,calg_t);
typedef size_t (*sz_fn_t)(calg_t);
static enc_fn_t p_enc=0; static dec_fn_t p_dec=0;
static sz_fn_t p_encsz=0, p_decsz=0;

#define E00 0xE00
#define E01 0xE01
#define E05 0xE05
#define E09 0xE09
#define ERRMARK 0x5EED
#define DSTFILL 0xA5
#define REDFILL 0xCC

static uint32_t xs=0x12345678u;
static uint32_t xr(void){ xs^=xs<<13; xs^=xs>>17; xs^=xs<<5; return xs; }
static void xr_seed(uint32_t s){ xs=s?s:0x9e3779b9u; }
static uint32_t fnv(const uint8_t*d,size_t n){ uint32_t h=0x811c9dc5u; for(size_t i=0;i<n;i++){h^=d[i];h*=0x01000193u;} return h; }
static void hex1(char*o,uint8_t b){ static const char*h="0123456789abcdef"; o[0]=h[b>>4]; o[1]=h[b&15]; }
static void hexstr(char*out,const uint8_t*d,size_t n,size_t maxb){ size_t m=n<maxb?n:maxb; for(size_t i=0;i<m;i++){hex1(out+3*i,d[i]); out[3*i+2]=(i+1<m)?' ':'\0';} if(n>maxb){strcat(out,"...");} if(m==0)strcpy(out,"(empty)"); }

/* block walk per S2.8 (tag00:+5+u32, tag01:+u16@7+10, ff=end, else reject) */
static int block_walk(const uint8_t*s,size_t n,int*out_nb,uint32_t*out_sum,int*out_endpos){
  size_t pos=0; int nb=0; uint32_t sum=0;
  while(pos<n){ uint8_t t=s[pos];
    if(t==0xFF){ *out_nb=nb; *out_sum=sum; *out_endpos=(int)pos; return (pos==n-1)?0:-2; }
    else if(t==0x00){ if(pos+5>n) return -1; uint32_t ds=s[pos+1]|(s[pos+2]<<8)|(s[pos+3]<<16)|(s[pos+4]<<24); sum+=ds; nb++; pos+=5+(size_t)ds; if(pos>n) return -1; }
    else if(t==0x01){ if(pos+9>n) return -1; uint32_t fo=s[pos+7]|(s[pos+8]<<8); nb++; { uint32_t ds=s[pos+1]|(s[pos+2]<<8)|(s[pos+3]<<16)|(s[pos+4]<<24); sum+=ds; } pos+= (size_t)fo+10; if(pos>n) return -1; }
    else return -3;
  }
  return -4;
}
static int lib_init(void){
  void*h=dlopen("/usr/lib/libcompression.dylib",RTLD_NOW);
  if(!h){ fprintf(stdout,"LIBFAIL dlopen %s\n",dlerror()); fflush(stdout); return -1; }
  p_enc=(enc_fn_t)dlsym(h,"compression_encode_buffer");
  p_dec=(dec_fn_t)dlsym(h,"compression_decode_buffer");
  p_encsz=(sz_fn_t)dlsym(h,"compression_encode_scratch_buffer_size");
  p_decsz=(sz_fn_t)dlsym(h,"compression_decode_scratch_buffer_size");
  if(!p_enc||!p_dec||!p_encsz||!p_decsz){ fprintf(stdout,"LIBFAIL dlsym %p %p %p %p\n",(void*)p_enc,(void*)p_dec,(void*)p_encsz,(void*)p_decsz); fflush(stdout); return -1; }
  return 0;
}
/* fixtures: fill buf[0..len) deterministically; return 0 */
enum { F_EMPTY=0,F_ONE_A,F_TWO_AB,F_RUN_A,F_PAT_ABCD,F_PRNG,F_TEXT };
static int fill_fixture(int fid,uint8_t*b,size_t len,uint32_t seed){
  size_t i;
  switch(fid){
    case F_EMPTY: break;
    case F_ONE_A: if(len>=1)b[0]='A'; for(i=1;i<len;i++)b[i]=0; break;
    case F_TWO_AB: if(len>=1)b[0]='A'; if(len>=2)b[1]='B'; for(i=2;i<len;i++)b[i]=0; break;
    case F_RUN_A: memset(b,'A',len); break;
    case F_PAT_ABCD: for(i=0;i<len;i++)b[i]="ABCD"[i&3]; break;
    case F_PRNG: xr_seed(seed?seed:0xC0FFEEu); for(i=0;i<len;i++)b[i]=(uint8_t)(xr()>>9); break;
    case F_TEXT: { static const char*W[]={"the ","quick ","brown ","fox ","jumps ","over ","lazy ","dog ","lorem ","ipsum ","dolor ","sit ","amet ","apple ","codec ","block ","stream ","match ","distance ","token ","header ","footer ","lane ","huffman ","table ","scratch ","window ","buffer ",NULL};
      size_t p=0; int wi=0; xr_seed(seed?seed:77u);
      while(p<len){ const char*w=W[wi%28]; wi++; size_t L=strlen(w);
        /* occasionally inject prng word for variety */
        if((xr()&7)==0){ size_t k=1+(xr()%6); for(size_t j=0;j<k&&p<len;j++)b[p++]=(uint8_t)('a'+(xr()%26)); if(p<len)b[p++]=' '; }
        else { for(size_t j=0;j<L&&p<len;j++)b[p++]=(uint8_t)w[j]; } }
      break; }
    default: memset(b,0xEE,len); break;
  }
  return 0;
}
/* encode helper (parent setup only, safe args): returns enclen or 0 */
static size_t setup_encode(const uint8_t*src,size_t slen,uint8_t*dst,size_t dcap,int alg){
  errno=0;
  return p_enc(dst,dcap,src,slen,NULL,alg);
}
/* forges: write bytes into b (cap assumed >= needed), set *out_len. ids: */
enum { FG_NONE=0, FG_A3_C8ZERO, FG_A4_C3VIOL, FG_RAW16_TRUNC5, FG_C14C15_DUAL,
  FG_RESV_MODE3, FG_RESV_HI, FG_TAG00_DS0, FG_TAG00_AB, FG_TAG00_TRUNC,
  FG_2BLK_RAWBADTAG, FG_C7_EDGE, FG_RAW4101 };
static int build_forge(int fg,uint8_t*b,size_t*out_len){
  memset(b,0,*out_len);
  switch(fg){
    case FG_A3_C8ZERO: /* comp tag, ds=16, bo=9, fo=9, footer tok0 -> C8 viol, +END */
      b[0]=0x01; b[1]=16; b[5]=9; b[7]=9; /* footer@9: flags0 tok0 len0 lit0 dist0 */
      b[19]=0xFF; *out_len=20; break;
    case FG_A4_C3VIOL: /* ds=0x80000000 (>MAX), bo=9 fo=9, footer tok1, +END */
      b[0]=0x01; b[1]=0x00;b[2]=0x00;b[3]=0x00;b[4]=0x80; b[5]=9; b[7]=9;
      b[9]=0;b[10]=0; b[11]=1;b[12]=0; b[13]=0;b[14]=0; b[15]=0;b[16]=0; b[17]=0;b[18]=0;
      b[19]=0xFF; *out_len=20; break;
    case FG_RAW16_TRUNC5: /* raw ds=16 but only 5 payload + END (trunc) */
      b[0]=0x00; b[1]=16; memcpy(b+5,"HELLO",5); b[10]=0xFF; *out_len=11; break;
    case FG_C14C15_DUAL: /* RAW-mode comp: tok requires newdist but distcnt=0 (C14);
      * tok dissected later; here craft flags RAW all, tokcnt=1 lencnt=0 litcnt=0 distcnt=0,
      * byte region 1 token byte 0x20 (new_dist=1). litcnt=0 so literal copy ok; C14 fires. */
      b[0]=0x01; b[1]=8; b[5]=10; b[7]=10; b[9]=0x20; /* token byte */
      /* footer@10: flags=0, tok=1,len=0,lit=0,dist=0 */
      b[10]=0;b[11]=0; b[12]=1;b[13]=0; b[14]=0;b[15]=0; b[16]=0;b[17]=0; b[18]=0;b[19]=0;
      b[20]=0xFF; *out_len=21; break;
    case FG_RESV_MODE3: /* flags lit mode=3 reserved */
      b[0]=0x01; b[1]=4; b[5]=9; b[7]=9;
      b[9]=3;b[10]=0; b[11]=1;b[12]=0; b[13]=0;b[14]=0; b[15]=1;b[16]=0; b[17]=0;b[18]=0;
      b[19]=0xFF; *out_len=20; break;
    case FG_RESV_HI: /* valid RAW comp "Hi": lit RAW cnt2? use lit=2 tok? need C8 tok!=0.
      * Build: ds=2? minimal: ds=2, byte region: lit "Hi"(2B)+token(1B)? but token would replay.
      * Simpler: ds=1, litcnt=1 (first-byte rule), tokcnt=1 with token 0x00 (lit0,rep0,len0->match2? would exceed ds -> C17? hmm).
      * Use ds=3: lit "Hi!"? Let litcnt=3 tokcnt=1 token 0x00: first-byte consumes lit[0], token lit0 rep0 len0 -> match2, total 1+2=3==ds, C17 ok, C18? lit consumed 1 of 3 -> C18 viol. Adjust: litcnt=1.
      * ds=3, litcnt=1 ("H"), tokcnt=1 (0x00 -> match2 "HH"), total 3. C18: lit 1/1 ok. C20 lencnt=0 ok. C19 dist0 ok.
      * flags hi bits set: flags=0xF000. */
      b[0]=0x01; b[1]=3; b[5]=11; b[7]=11; b[9]='H'; b[10]=0x00;
      b[11]=0x00;b[12]=0xF0; b[13]=1;b[14]=0; b[15]=0;b[16]=0; b[17]=1;b[18]=0; b[19]=0;b[20]=0;
      b[21]=0xFF; *out_len=22; break;
    case FG_TAG00_DS0: b[0]=0x00; /* ds=0 */ b[5]=0xFF; *out_len=6; break;
    case FG_TAG00_AB: b[0]=0x00; b[1]=2; b[5]='A'; b[6]='B'; b[7]=0xFF; *out_len=8; break;
    case FG_TAG00_TRUNC: b[0]=0x00; b[1]=2; b[5]='A'; *out_len=6; break;
    case FG_2BLK_RAWBADTAG: /* raw "AB" block (7B no END) + badtag 0x02 + END */
      b[0]=0x00; b[1]=2; b[5]='A'; b[6]='B'; b[7]=0x02; b[8]=0xFF; *out_len=9; break;
    case FG_C7_EDGE: /* comp block footer+10==remaining exactly (no trailing byte): single comp + nothing.
      * ds=3 same as RESV_HI but flags=0, no END byte. remaining=21, fo=11, fo+10=21==remaining -> C7 viol (needs <). */
      b[0]=0x01; b[1]=3; b[5]=11; b[7]=11; b[9]='H'; b[10]=0x00;
      b[11]=0;b[12]=0; b[13]=1;b[14]=0; b[15]=0;b[16]=0; b[17]=1;b[18]=0; b[19]=0;b[20]=0;
      *out_len=21; break;
    case FG_RAW4101: /* raw ds=4101 + payload 'Q'*4101 + END; caller must provide big buf */
      b[0]=0x00; b[1]=0x05;b[2]=0x10;b[3]=0;b[4]=0; memset(b+5,'Q',4101); b[5+4101]=0xFF; *out_len=5+4101+1; break;
    default: return -1;
  }
  return 0;
}
/* garbage input #k (deterministic): classes cycle: prng len varied, all00, allFF, ascii, tag00-big, tag01-big */
static size_t build_garbage(int k,uint8_t*b,size_t cap){
  int cls=k%6; size_t len=0;
  xr_seed(0x6A426100u+(uint32_t)k*2654435761u);
  switch(cls){
    case 0: len=1+(xr()%2000); if(len>cap)len=cap; for(size_t i=0;i<len;i++)b[i]=(uint8_t)xr(); break;
    case 1: len=1+(xr()%1500); if(len>cap)len=cap; memset(b,0x00,len); break;
    case 2: len=1+(xr()%1500); if(len>cap)len=cap; memset(b,0xFF,len); break;
    case 3: len=1+(xr()%1800); if(len>cap)len=cap; for(size_t i=0;i<len;i++)b[i]=(uint8_t)(32+(xr()%95)); break;
    case 4: len=64+(xr()%500); if(len>cap)len=cap; b[0]=0x00; for(size_t i=1;i<len;i++)b[i]=(uint8_t)xr(); break;
    case 5: len=64+(xr()%500); if(len>cap)len=cap; b[0]=0x01; for(size_t i=1;i<len;i++)b[i]=(uint8_t)xr(); break;
  }
  return len;
}
/* shared control block */
typedef struct { volatile size_t ret; volatile int errafter; volatile int done; } shctl_t;
static size_t pgSZ(void){ static size_t p=0; if(!p){ long v=sysconf(_SC_PAGESIZE); p=v>0?(size_t)v:16384; } return p; }
/* mmap shared region; returns base or NULL */
static void* shmap(size_t n){
  void*p=mmap(NULL,n,PROT_READ|PROT_WRITE,MAP_SHARED|MAP_ANON,-1,0);
  return (p==MAP_FAILED)?NULL:p;
}
/* generic single-call executor.
 * op:0 enc 1 dec. src_pre/src_len prepared by caller (ignored if src_null).
 * scratch_mode:0 NULL,1 explicit sized,2 under1K,3 under8K.
 * guard_dst/guard_src: PROT_NONE page after dst/src.
 * red_dst: redzone bytes after dst (0/64/8192). tag16: if 1, dst prefilled with per-16B distinct tags.
 * out transcript printed by parent. returns child-crash signal (0=none).
 */
static int exec_one(const char*cell,int sub,int op,int alg,
  const uint8_t*src_pre,size_t src_len,int src_null,
  size_t dst_cap,int dst_null,int scratch_mode,
  int guard_dst,int guard_src,size_t red_dst,int tag16, size_t scratch_red)
{
  size_t pg=pgSZ();
  shctl_t*ctl=(shctl_t*)shmap(sizeof(*ctl));
  if(!ctl){ printf("%s sub%d SETUPFAIL ctl mmap\n",cell,sub); fflush(stdout); return -1; }
  memset((void*)ctl,0,sizeof(*ctl));
  uint8_t*dst=NULL,*sbuf=NULL; void*scr=NULL;
  uint8_t*dmaps=NULL,*dmapguard=NULL; size_t dmapn=0;
  uint8_t*smaps=NULL,*smapguard=NULL; size_t smapn=0;
  uint8_t*cmaps=NULL; size_t cmapn=0;
  size_t scr_len=0;
  uint32_t src_hash_pre=0, src_hash_post=0;
  /* dst region */
  if(!dst_null){
    size_t need=dst_cap+red_dst;
    size_t npg=(need+pg-1)/pg;
    dmapn=npg*pg+(guard_dst?pg:0);
    if(dmapn==0)dmapn=pg;
    dmaps=(uint8_t*)shmap(dmapn);
    if(!dmaps){ printf("%s sub%d SETUPFAIL dst mmap\n",cell,sub); fflush(stdout); return -1; }
    dst=dmaps;
    if(tag16){ for(size_t i=0;i<dst_cap;i++)dst[i]=(uint8_t)(0x10+((i>>4)&0x0F)); }
    else memset(dst,DSTFILL,dst_cap);
    if(red_dst)memset(dst+dst_cap,REDFILL,red_dst);
    if(guard_dst){ dmapguard=dmaps+npg*pg; mprotect(dmapguard,pg,PROT_NONE); }
  }
  /* src region */
  if(!src_null){
    size_t npg=(src_len+pg-1)/pg; if(src_len==0)npg=1;
    smapn=npg*pg+(guard_src?pg:0);
    smaps=(uint8_t*)shmap(smapn);
    if(!smaps){ printf("%s sub%d SETUPFAIL src mmap\n",cell,sub); fflush(stdout); return -1; }
    sbuf=smaps;
    if(src_len&&src_pre)memcpy(sbuf,src_pre,src_len);
    src_hash_pre=fnv(sbuf,src_len);
    if(guard_src){ smapguard=smaps+npg*pg; mprotect(smapguard,pg,PROT_NONE); }
  }
  /* scratch region */
  if(scratch_mode!=0){
    size_t q=(op==0)?p_encsz(alg):p_decsz(alg);
    if(scratch_mode==1)scr_len=q;
    else if(scratch_mode==2)scr_len=1024;
    else if(scratch_mode==3)scr_len=8192;
    size_t tot=scr_len+scratch_red;
    size_t npg=(tot+pg-1)/pg; if(tot==0)npg=1;
    cmapn=npg*pg;
    cmaps=(uint8_t*)shmap(cmapn);
    if(!cmaps){ printf("%s sub%d SETUPFAIL scr mmap\n",cell,sub); fflush(stdout); return -1; }
    memset(cmaps,0xB7,scr_len);
    if(scratch_red)memset(cmaps+scr_len,0xD9,scratch_red);
    scr=cmaps;
  }
  pid_t c=fork();
  if(c<0){ printf("%s sub%d SETUPFAIL fork %d\n",cell,sub,errno); fflush(stdout); return -1; }
  if(c==0){
    /* child: single codec call, no prints */
    errno=ERRMARK;
    size_t r=0;
    if(op==0) r=p_enc(dst_null?NULL:dst,dst_cap,src_null?NULL:sbuf,src_len,scr,alg);
    else r=p_dec(dst_null?NULL:dst,dst_cap,src_null?NULL:sbuf,src_len,scr,alg);
    ctl->ret=r; ctl->errafter=errno; ctl->done=1;
    _exit(0);
  }
  int st=0, sig=0; pid_t w;
  do{ w=waitpid(c,&st,0); }while(w<0&&errno==EINTR);
  if(WIFSIGNALED(st))sig=WTERMSIG(st);
  /* parent dumps (guard pages untouched) */
  char hx[256];
  uint32_t dsth=0; size_t red_clob=0; long red_first=-1;
  uint32_t scrh=0; size_t scr_clob=0; long scr_first=-1;
  if(!dst_null){
    dsth=fnv(dst,dst_cap);
    for(size_t i=0;i<red_dst;i++){ if(dst[dst_cap+i]!=(uint8_t)REDFILL){ if(red_first<0)red_first=(long)i; red_clob++; } }
    hexstr(hx,dst,dst_cap,24);
  } else strcpy(hx,"(null)");
  if(!src_null)src_hash_post=fnv(sbuf,src_len);
  if(scr&&scratch_red){ for(size_t i=0;i<scratch_red;i++){ if(cmaps[scr_len+i]!=(uint8_t)0xD9){ if(scr_first<0)scr_first=(long)i; scr_clob++; } } scrh=fnv(cmaps,scr_len<256?scr_len:256); }
  const char*opn=op==0?"enc":"dec";
  if(sig){
    printf("%s sub%d %s alg=%#x CRASH sig=%d ret=? errno=? dstcap=%zu srclen=%zu scrm=%d srchash=%08x->%08x red_clob=%zu/%zu first=%ld scr_clob=%zu/%zu sfirst=%ld\n",
      cell,sub,opn,alg,sig,dst_cap,src_len,scratch_mode,src_hash_pre,src_hash_post,red_clob,red_dst,red_first,scr_clob,scratch_red,scr_first);
    printf("%s sub%d DSTFNv=%08x head=%s\n",cell,sub,dsth,hx); fflush(stdout);
  } else {
    size_t beyond_clob=0; long beyond_first=-1;
    if(!dst_null && (size_t)ctl->ret<=dst_cap){
      for(size_t j=(size_t)ctl->ret;j<dst_cap;j++){ uint8_t exp=tag16?(uint8_t)(0x10+((j>>4)&0x0F)):(uint8_t)DSTFILL;
        if(dst[j]!=exp){ if(beyond_first<0)beyond_first=(long)j; beyond_clob++; } }
    }
    printf("%s sub%d %s alg=%#x OK ret=%zu errno=%d->%d dstcap=%zu srclen=%zu scrm=%d srchash=%08x->%08x(%s) red_clob=%zu/%zu first=%ld scr_clob=%zu/%zu sfirst=%ld beyond_clob=%zu first=%ld\n",
      cell,sub,opn,alg,(size_t)ctl->ret,ERRMARK,ctl->errafter,dst_cap,src_len,scratch_mode,
      src_hash_pre,src_hash_post,(src_hash_pre==src_hash_post?"same":"DIFF"),red_clob,red_dst,red_first,scr_clob,scratch_red,scr_first,beyond_clob,beyond_first);
    printf("%s sub%d DSTFNv=%08x head=%s\n",cell,sub,dsth,hx); fflush(stdout);
    if(beyond_clob && (size_t)ctl->ret<dst_cap){ char h0[256]; size_t tail=dst_cap-(size_t)ctl->ret; if(tail>16)tail=16;
      hexstr(h0,dst+(size_t)ctl->ret,tail,16);
      printf("%s sub%d TAILDIFF ret=%zu bytes=%s\n",cell,sub,(size_t)ctl->ret,h0); fflush(stdout); }
    if(red_clob){ char h2[256]; size_t o=(size_t)red_first; size_t m=red_dst-o; if(m>32)m=32; hexstr(h2,dst+dst_cap+o,m,32);
      printf("%s sub%d REDDIFF off=%ld n=%zu bytes=%s\n",cell,sub,red_first,red_clob,h2); fflush(stdout); }
    if(scr_clob){ char h3[256]; size_t o=(size_t)scr_first; size_t m=scratch_red-o; if(m>32)m=32; hexstr(h3,cmaps+scr_len+o,m,32);
      printf("%s sub%d SCRDIFF off=%ld n=%zu bytes=%s\n",cell,sub,scr_first,scr_clob,h3); fflush(stdout); }
  }
  if(dmaps)munmap(dmaps,dmapn); if(smaps)munmap(smaps,smapn); if(cmaps)munmap(cmaps,cmapn); munmap(ctl,sizeof(*ctl));
  return sig;
}
/* overlap executor: single shared arena, src@soff len slen, dst@doff cap dcap (may overlap) */
static int exec_overlap(const char*cell,int sub,int op,int alg,
  const uint8_t*src_pre,size_t slen,size_t arena,size_t soff,size_t doff,size_t dcap,int scratch_mode)
{
  size_t pg=pgSZ();
  size_t n=((arena+pg-1)/pg)*pg;
  shctl_t*ctl=(shctl_t*)shmap(sizeof(*ctl)); memset((void*)ctl,0,sizeof(*ctl));
  uint8_t*ar=(uint8_t*)shmap(n);
  if(!ar||!ctl){ printf("%s sub%d SETUPFAIL overlap mmap\n",cell,sub); fflush(stdout); return -1; }
  memset(ar,0xA5,arena);
  memcpy(ar+soff,src_pre,slen);
  uint8_t*scr=NULL; uint8_t*cm=NULL; size_t scr_len=0;
  if(scratch_mode!=0){ scr_len=(op==0)?p_encsz(alg):p_decsz(alg); cm=(uint8_t*)shmap((scr_len+pg-1)/pg*pg); memset(cm,0xB7,scr_len); scr=cm; }
  uint32_t pre=fnv(ar,arena);
  pid_t c=fork(); if(c<0){ printf("%s sub%d SETUPFAIL fork\n",cell,sub); fflush(stdout); return -1; }
  if(c==0){ errno=ERRMARK; size_t r=(op==0)?p_enc(ar+doff,dcap,ar+soff,slen,scr,alg):p_dec(ar+doff,dcap,ar+soff,slen,scr,alg);
    ctl->ret=r; ctl->errafter=errno; ctl->done=1; _exit(0); }
  int st=0,sig=0;
  { pid_t w; do{ w=waitpid(c,&st,0);}while(w<0&&errno==EINTR); }
  if(WIFSIGNALED(st))sig=WTERMSIG(st);
  uint32_t post=fnv(ar,arena);
  char hx[256]; hexstr(hx,ar+doff,dcap,24);
  if(sig)printf("%s sub%d %s OVERLAP alg=%#x CRASH sig=%d arena=%zu soff=%zu doff=%zu dcap=%zu slen=%zu fnv %08x->%08x\n",
    cell,sub,op==0?"enc":"dec",alg,sig,arena,soff,doff,dcap,slen,pre,post);
  else { uint32_t dh=fnv(ar+doff,(size_t)ctl->ret<dcap?(size_t)ctl->ret:dcap);
    printf("%s sub%d %s OVERLAP alg=%#x OK ret=%zu dretfnv=%08x errno=%d->%d arena=%zu soff=%zu doff=%zu dcap=%zu slen=%zu fnv %08x->%08x head=%s\n",
    cell,sub,op==0?"enc":"dec",alg,(size_t)ctl->ret,dh,ERRMARK,ctl->errafter,arena,soff,doff,dcap,slen,pre,post,hx); }
  fflush(stdout);
  munmap(ar,n); if(cm)munmap(cm,(scr_len+pg-1)/pg*pg); munmap(ctl,sizeof(*ctl));
  return sig;
}
/* thread battery */
typedef struct { const uint8_t*src; size_t slen,dcap; uint8_t*dst; int alg,op; size_t*rp; uint32_t*hp; } targ_t;
static void* tfn(void*a){ targ_t*t=(targ_t*)a; errno=0; size_t r=(t->op==0)?p_enc(t->dst,t->dcap,t->src,t->slen,NULL,t->alg):p_dec(t->dst,t->dcap,t->src,t->slen,NULL,t->alg);
  *t->rp=r; *t->hp=fnv(t->dst,r<t->dcap?r:t->dcap); return NULL; }
typedef struct { size_t ret[8]; uint32_t h[8]; } shres_t;
static int exec_thread(const char*cell,int op,int alg,const uint8_t*src,size_t slen,size_t dcap,int nthreads,int shared_dst,int iters){
  shres_t*res=(shres_t*)shmap(sizeof(*res)); memset((void*)res,0,sizeof(*res));
  size_t srg=((slen+4095)/4096)*4096; if(srg==0)srg=4096;
  uint8_t*shs=(uint8_t*)shmap(srg); memcpy(shs,src,slen);
  pid_t c=fork(); if(c<0){ printf("%s THR SETUPFAIL fork\n",cell); fflush(stdout); return -1; }
  if(c==0){
    uint8_t*dsts[8]; for(int i=0;i<nthreads;i++){ dsts[i]=(uint8_t*)malloc(dcap?dcap:1); if(!dsts[i])_exit(3); }
    uint8_t*one=shared_dst?(uint8_t*)malloc(dcap?dcap:1):NULL;
    for(int it=0;it<iters;it++){
      pthread_t th[8]; targ_t ta[8];
      for(int i=0;i<nthreads;i++){ ta[i].src=shs; ta[i].slen=slen; ta[i].dcap=dcap; ta[i].dst=shared_dst?one:dsts[i];
        ta[i].alg=alg; ta[i].op=op; ta[i].rp=&res->ret[i]; ta[i].hp=&res->h[i];
        if(shared_dst){ /* racy same-dst: still join, last wins */ }
        pthread_create(&th[i],NULL,tfn,&ta[i]); }
      for(int i=0;i<nthreads;i++)pthread_join(th[i],NULL);
      if(shared_dst){ res->h[0]=fnv(one,res->ret[0]<dcap?res->ret[0]:dcap); }
    }
    _exit(0);
  }
  int st=0,sig=0; { pid_t w; do{w=waitpid(c,&st,0);}while(w<0&&errno==EINTR); }
  if(WIFSIGNALED(st))sig=WTERMSIG(st);
  int alleq=1; for(int i=1;i<nthreads;i++)if(res->ret[i]!=res->ret[0]||(!shared_dst&&res->h[i]!=res->h[0]))alleq=0;
  if(sig)printf("%s THR %s alg=%#x CRASH sig=%d nthr=%d iters=%d shared=%d\n",cell,op==0?"enc":"dec",alg,sig,nthreads,iters,shared_dst);
  else { printf("%s THR %s alg=%#x OK nthr=%d iters=%d shared=%d alleq=%d ret0=%zu h0=%08x\n",cell,op==0?"enc":"dec",alg,nthreads,iters,shared_dst,alleq,res->ret[0],res->h[0]);
    for(int i=0;i<nthreads;i++)printf("%s THR th%d ret=%zu h=%08x\n",cell,i,res->ret[i],res->h[i]); }
  fflush(stdout);
  munmap(res,sizeof(*res)); munmap(shs,srg);
  return sig;
}
/* tiny one-size: two arms (TEXT/PRNG) at size S, isolated encodes + parent walk on re-encode */
static void tiny_size(const char*cell,size_t S){
  uint8_t*src=(uint8_t*)malloc(S); uint8_t*dst=(uint8_t*)malloc(S+131072);
  size_t cap=S+65536;
  for(int arm=0;arm<2;arm++){
    fill_fixture(arm==0?F_TEXT:F_PRNG,src,S,arm==0?1000u+S:2000u+S);
    exec_one(cell,arm,0,E05,src,S,0,cap,0,0,0,0,64,0,0);
    size_t e=setup_encode(src,S,dst,cap,E05);
    if(e>0){ int nb=0,ep=0; uint32_t sum=0; int w=block_walk(dst,e,&nb,&sum,&ep);
      char hx[128]; hexstr(hx,dst,e,16);
      printf("%s WALK arm=%s S=%zu enclen=%zu nb=%d sum=%u endpos=%d w=%d head=%s\n",cell,arm==0?"TEXT":"PRNG",S,e,nb,sum,ep,w,hx); fflush(stdout);
    } else printf("%s WALK arm=%s S=%zu enclen=0\n",cell,arm==0?"TEXT":"PRNG",S);
    fflush(stdout);
  }
  free(src); free(dst);
}
/* valid stream cache for decode cells: encode fixture once per call (parent direct, safe args) */
static size_t valid_stream(int fid,size_t len,uint32_t seed,int alg,uint8_t*out,size_t ocap){
  uint8_t*src=(uint8_t*)malloc(len?len:1); fill_fixture(fid,src,len,seed);
  size_t e=setup_encode(src,len,out,ocap,alg); free(src); return e;
}
#define SRCB 262144
int main(int argc,char**argv){
  setvbuf(stdout,NULL,_IOLBF,0);
  if(argc<2){ printf("usage: gap12_probe CELL [SUB]\n"); return 2; }
  if(lib_init())return 3;
  const char*cell=argv[1];
  static uint8_t S7A[]={0x00,0x01,0x00,0x00,0x00,0x41,0xFF};
  static uint8_t S6TRUNC[]={0x00,0x01,0x00,0x00,0x00,0x41}; /* "A" stream minus END */
  uint8_t*tmp=(uint8_t*)malloc(SRCB); uint8_t*stm=(uint8_t*)malloc(SRCB); uint8_t*fg=(uint8_t*)malloc(SRCB);
  size_t flen=SRCB;
  /* heap-shape alt for A1-15 */
  void*heapfrag=NULL;
  if(!strcmp(cell,"A1-15")){ heapfrag=malloc(1024*1024); if(heapfrag){ memset(heapfrag,0xE4,1024*1024); free(heapfrag); heapfrag=malloc(512*1024); } }
  /* ---- A1-W0 ---- */
  if(!strcmp(cell,"A1-01")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E05,tmp,1,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-02")){ exec_one(cell,0,1,E05,S7A,7,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-03")){ fill_fixture(F_RUN_A,tmp,1024,0); exec_one(cell,0,0,E09,tmp,1024,0,8192,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-04")){ fill_fixture(F_PAT_ABCD,tmp,4096,0);
    exec_one(cell,0,0,E05,tmp,4096,0,8192,0,0,0,0,64,0,0);
    exec_one(cell,1,0,E05,tmp,4096,0,8192,0,1,0,0,64,0,0); }
  /* ---- A1-W1 ---- */
  else if(!strcmp(cell,"A1-10")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E09,tmp,1,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-11")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E09,tmp,1,0,64,0,1,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-12")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E05,tmp,1,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-13")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E09,tmp,1,0,7,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-14")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E09,tmp,1,0,0,0,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A1-15")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E09,tmp,1,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-16")){ exec_one(cell,0,0,E09,NULL,0,1,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-17")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E01,tmp,1,0,64,0,0,0,0,64,0,0); }
  /* ---- A1-W2 ---- */
  else if(!strcmp(cell,"A1-20")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E05,tmp,1,0,64,1,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A1-21")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E05,tmp,1,0,0,1,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A1-22")){ exec_one(cell,0,0,E05,NULL,1,1,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-23")){ exec_one(cell,0,0,E05,NULL,0,1,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-24")){ exec_one(cell,0,0,E05,NULL,0,1,64,1,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A1-25")){ exec_one(cell,0,0,E05,NULL,0,1,0,1,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A1-26")){ exec_one(cell,0,1,E05,S7A,7,0,64,1,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A1-27")){ exec_one(cell,0,1,E05,S7A,7,0,0,1,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A1-28")){ exec_one(cell,0,1,E05,NULL,7,1,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-29")){ exec_one(cell,0,1,E05,NULL,0,1,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-30")){ exec_one(cell,0,1,E05,NULL,7,1,64,1,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A1-31")){ fill_fixture(F_PRNG,tmp,16384,11u);
    exec_one(cell,0,0,E09,tmp,16384,0,20480,0,0,0,0,64,0,0);
    exec_one(cell,1,0,E09,tmp,16384,0,20480,0,1,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-32")){ size_t e=valid_stream(F_PAT_ABCD,4096,0,E05,stm,SRCB);
    printf("%s CTRL enclen=%zu\n",cell,e); fflush(stdout);
    exec_one(cell,0,1,E05,stm,e,0,4096,0,0,0,0,64,0,0);
    exec_one(cell,1,1,E05,stm,e,0,4096,0,1,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-33")){ exec_one(cell,0,0,E05,NULL,0,1,1,1,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A1-34")){ exec_one(cell,0,1,E05,NULL,0,1,0,1,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A1-35")){ exec_one(cell,0,0,E05,NULL,0,1,0,0,0,0,0,0,0,0); }
  /* ---- A1-W3 ---- */
  else if(!strcmp(cell,"A1-40")){ fill_fixture(F_PAT_ABCD,tmp,4096,0);
    size_t E=setup_encode(tmp,4096,stm,SRCB,E05);
    printf("%s CTRL enclen=%zu cap=%zu\n",cell,E,E>=10?E-10:0); fflush(stdout);
    if(E>=10)exec_one(cell,0,0,E05,tmp,4096,0,E-10,0,0,1,0,64,0,0); }
  else if(!strcmp(cell,"A1-41")){ size_t e=valid_stream(F_PAT_ABCD,4096,0,E05,stm,SRCB);
    printf("%s CTRL enclen=%zu\n",cell,e); fflush(stdout);
    exec_one(cell,0,1,E05,stm,e,0,100,0,0,1,0,64,0,0); }
  else if(!strcmp(cell,"A1-42")){ fill_fixture(F_RUN_A,tmp,1024,0); exec_one(cell,0,0,E05,tmp,1024,0,8192,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-43")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E05,tmp,1,0,64,1,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A1-44")){ size_t e=valid_stream(F_PAT_ABCD,4096,0,E05,stm,SRCB);
    printf("%s CTRL enclen=%zu\n",cell,e); fflush(stdout);
    exec_one(cell,0,1,E05,stm,e,0,4096,0,2,0,0,64,1,8192); }
  else if(!strcmp(cell,"A1-45")){ flen=SRCB; build_forge(FG_2BLK_RAWBADTAG,fg,&flen);
    exec_one(cell,0,1,E05,fg,flen,0,64,0,0,0,0,0,1,0); }
  /* ---- A1-W4 ---- */
  else if(!strcmp(cell,"A1-50")){ fill_fixture(F_PRNG,tmp,16384,11u);
    size_t E=setup_encode(tmp,16384,stm,SRCB,E05);
    printf("%s CTRL enclen=%zu cap=%zu\n",cell,E,E>=100?E-100:0); fflush(stdout);
    if(E>=100)exec_one(cell,0,0,E05,tmp,16384,0,E-100,0,0,1,0,8192,0,0); }
  else if(!strcmp(cell,"A1-51")){ size_t e=valid_stream(F_TEXT,32768,1001u,E05,stm,SRCB);
    printf("%s CTRL enclen=%zu\n",cell,e); fflush(stdout);
    exec_one(cell,0,1,E05,stm,e,0,32768,0,3,0,0,64,0,8192); }
  else if(!strcmp(cell,"A1-52")){ size_t e=valid_stream(F_PAT_ABCD,4096,0,E05,stm,SRCB);
    printf("%s CTRL enclen=%zu\n",cell,e); fflush(stdout);
    exec_one(cell,0,1,E05,stm,e,0,4096,0,0,1,0,0,0,0); }
  else if(!strcmp(cell,"A1-53")){ flen=SRCB; build_forge(FG_C7_EDGE,fg,&flen);
    exec_one(cell,0,1,E05,fg,flen,0,64,0,0,0,1,64,0,0); }
  /* ---- A1-W5 paradox ---- */
  else if(!strcmp(cell,"A1-60")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E05,tmp,1,0,0,1,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A1-61")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E05,tmp,1,0,1,1,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A1-62")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E05,tmp,1,0,6,1,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A1-63")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E05,tmp,1,0,7,1,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A1-64")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E05,tmp,1,0,64,1,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A1-65")){ exec_one(cell,0,1,E05,S7A,7,0,0,1,0,0,0,0,0,0);
    exec_one(cell,1,1,E05,S7A,7,0,1,1,0,0,0,0,0,0);
    exec_one(cell,2,1,E05,S7A,7,0,64,1,0,0,0,0,0,0); }
  /* ---- A1-W6 ---- */
  else if(!strcmp(cell,"A1-70")){ size_t ed=p_encsz(E05),dd=p_decsz(E05);
    printf("%s SIZE enc_scratch(E05)=%zu dec_scratch(E05)=%zu\n",cell,ed,dd); fflush(stdout);
    fill_fixture(F_PAT_ABCD,tmp,4096,0);
    exec_one(cell,0,0,E05,tmp,4096,0,8192,0,0,0,0,64,0,0);
    exec_one(cell,1,0,E05,tmp,4096,0,8192,0,1,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-71")){ exec_one(cell,0,1,E05,S6TRUNC,6,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A1-72")){ printf("%s SIZE enc E00=%zu E01=%zu E05=%zu E09=%zu | dec E00=%zu E01=%zu E05=%zu E09=%zu\n",cell,
      p_encsz(E00),p_encsz(E01),p_encsz(E05),p_encsz(E09),p_decsz(E00),p_decsz(E01),p_decsz(E05),p_decsz(E09)); fflush(stdout); }
  else if(!strcmp(cell,"A1-73")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E09,tmp,1,0,64,0,0,0,0,64,0,0); }
  /* ---- A2-W1 ---- */
  else if(!strcmp(cell,"A2-01")){ flen=SRCB; build_forge(FG_A3_C8ZERO,fg,&flen); exec_one(cell,0,1,E05,fg,flen,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A2-02")){ flen=SRCB; build_forge(FG_A4_C3VIOL,fg,&flen); exec_one(cell,0,1,E05,fg,flen,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A2-03")){ flen=SRCB; build_forge(FG_RAW16_TRUNC5,fg,&flen); exec_one(cell,0,1,E05,fg,flen,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A2-04")){ flen=SRCB; build_forge(FG_C14C15_DUAL,fg,&flen); exec_one(cell,0,1,E05,fg,flen,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A2-05")){ flen=SRCB; build_forge(FG_RESV_MODE3,fg,&flen); exec_one(cell,0,1,E05,fg,flen,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A2-06")){ flen=SRCB; build_forge(FG_RESV_HI,fg,&flen); exec_one(cell,0,1,E05,fg,flen,0,64,0,0,0,0,64,0,0); }
  /* ---- A2-W2 ---- */
  else if(!strcmp(cell,"A2-10")){ uint8_t z=0; exec_one(cell,0,1,E05,&z,0,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A2-11")){ uint8_t z=0; exec_one(cell,0,1,E05,&z,0,0,0,0,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A2-12")){ uint8_t z=0; exec_one(cell,0,0,E05,&z,0,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A2-13")){ uint8_t z=0; exec_one(cell,0,0,E05,&z,0,0,0,0,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A2-14")){ exec_one(cell,0,1,E05,S7A,7,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A2-15")){ size_t e=valid_stream(F_PAT_ABCD,4096,0,E05,stm,SRCB);
    printf("%s CTRL enclen=%zu\n",cell,e); fflush(stdout);
    exec_one(cell,0,1,E05,stm,e,0,8192,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A2-16")){ flen=SRCB; build_forge(FG_TAG00_DS0,fg,&flen); exec_one(cell,0,1,E05,fg,flen,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A2-17")){ flen=SRCB; build_forge(FG_TAG00_AB,fg,&flen); exec_one(cell,0,1,E05,fg,flen,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A2-18")){ flen=SRCB; build_forge(FG_TAG00_TRUNC,fg,&flen); exec_one(cell,0,1,E05,fg,flen,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A2-19")){ flen=SRCB; build_forge(FG_2BLK_RAWBADTAG,fg,&flen); exec_one(cell,0,1,E05,fg,flen,0,64,0,0,0,0,64,0,0); }
  /* ---- A2-W3 ---- */
  else if(!strcmp(cell,"A2-20")){ fill_fixture(F_PAT_ABCD,tmp,4096,0); exec_one(cell,0,0,E05,tmp,4096,0,8192,1,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A2-21")){ exec_one(cell,0,0,E05,NULL,0,1,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A2-22")){ fill_fixture(F_PAT_ABCD,tmp,4096,0);
    exec_one(cell,0,0,E05,tmp,4096,0,8192,0,0,0,0,64,0,0);
    exec_one(cell,1,0,E05,tmp,4096,0,8192,0,1,0,0,64,0,0); }
  else if(!strcmp(cell,"A2-23")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E05,tmp,1,0,64,0,0,0,0,64,0,0);
    exec_one(cell,1,1,E05,S7A,7,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A2-24")){ uint8_t bad[]={0x02,0xFF}; exec_one(cell,0,1,E05,bad,2,0,64,0,0,0,0,64,0,0);
    exec_one(cell,1,1,E05,S6TRUNC,6,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A2-25")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E05,tmp,1,0,0,1,0,0,0,0,0,0); }
  else if(!strcmp(cell,"A2-26")){ int fgs[]={FG_A3_C8ZERO,FG_A4_C3VIOL,FG_RAW16_TRUNC5,FG_C14C15_DUAL,FG_RESV_MODE3,FG_TAG00_DS0,FG_TAG00_TRUNC,FG_2BLK_RAWBADTAG,FG_C7_EDGE,FG_A3_C8ZERO,FG_A3_C8ZERO,FG_A3_C8ZERO};
    uint8_t bad[]={0x02,0xFF}; uint8_t frn[]={0x1f,0x8b,0x08,0x00,0x00,0x00,0x00,0x00,0x00,0x03};
    for(int i=0;i<9;i++){ flen=SRCB; build_forge(fgs[i],fg,&flen); exec_one(cell,i,1,E05,fg,flen,0,64,0,0,0,0,0,0,0); }
    exec_one(cell,9,1,E05,bad,2,0,64,0,0,0,0,0,0,0);
    exec_one(cell,10,1,E05,frn,10,0,64,0,0,0,0,0,0,0);
    { uint8_t z=0; exec_one(cell,11,1,E05,&z,0,0,64,0,0,0,0,0,0,0); } }
  else if(!strcmp(cell,"A2-27")){ fill_fixture(F_PAT_ABCD,tmp,4096,0);
    size_t E=setup_encode(tmp,4096,stm,SRCB,E05);
    printf("%s CTRL enclen=%zu\n",cell,E); fflush(stdout);
    for(size_t c=1;c<=10;c++)exec_one(cell,(int)c,0,E05,tmp,4096,0,c,0,0,0,0,0,0,0); }
  /* ---- A2-W4 ---- */
  else if(!strcmp(cell,"A2-30")){ flen=SRCB; build_forge(FG_TAG00_AB,fg,&flen);
    exec_overlap(cell,0,1,E05,fg,flen,64,8,8,8,0); }
  else if(!strcmp(cell,"A2-31")){ size_t e=valid_stream(F_PAT_ABCD,4096,0,E05,stm,SRCB);
    printf("%s CTRL enclen=%zu\n",cell,e); fflush(stdout);
    exec_overlap(cell,0,1,E05,stm,e,16384,0,1,4096,0); }
  else if(!strcmp(cell,"A2-32")){ size_t e=valid_stream(F_PAT_ABCD,4096,0,E05,stm,SRCB);
    printf("%s CTRL enclen=%zu\n",cell,e); fflush(stdout);
    exec_overlap(cell,0,1,E05,stm,e,2*1024*1024,0,1024*1024,4096,0);
    exec_overlap(cell,1,1,E05,stm,e,16384,0,2048,4096,0); }
  else if(!strcmp(cell,"A2-33")){ fill_fixture(F_PAT_ABCD,tmp,4096,0);
    exec_overlap(cell,0,0,E05,tmp,4096,16384,0,0,8192,0); }
  else if(!strcmp(cell,"A2-34")){ fill_fixture(F_PAT_ABCD,tmp,4096,0);
    exec_overlap(cell,0,0,E05,tmp,4096,16384,0,8192,8192,0); }
  else if(!strcmp(cell,"A2-35")){ fill_fixture(F_PAT_ABCD,tmp,4096,0); exec_thread(cell,0,E05,tmp,4096,8192,8,0,50); }
  else if(!strcmp(cell,"A2-36")){ size_t e=valid_stream(F_PAT_ABCD,4096,0,E05,stm,SRCB);
    printf("%s CTRL enclen=%zu\n",cell,e); fflush(stdout);
    exec_thread(cell,1,E05,stm,e,4096,8,0,50); }
  else if(!strcmp(cell,"A2-37")){ size_t e=valid_stream(F_PAT_ABCD,4096,0,E05,stm,SRCB);
    printf("%s CTRL enclen=%zu\n",cell,e); fflush(stdout);
    exec_thread(cell,1,E05,stm,e,4096,8,1,50); }
  else if(!strcmp(cell,"A2-38")){ for(int k=0;k<120;k++){ size_t L=build_garbage(k,tmp,SRCB); exec_one(cell,k,1,E05,tmp,L,0,4096,0,0,0,0,0,0,0); } }
  else if(!strcmp(cell,"A2-39")){ size_t e=valid_stream(F_PAT_ABCD,4096,0,E05,stm,SRCB);
    printf("%s CTRL enclen=%zu\n",cell,e); fflush(stdout);
    exec_one(cell,0,1,E05,stm,e,0,4101,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"A2-40")){ fill_fixture(F_PRNG,tmp,4101,4101u); exec_one(cell,0,0,E05,tmp,4101,0,8192,0,0,0,0,64,0,0);
    { size_t E=setup_encode(tmp,4101,stm,SRCB,E05); int nb=0,ep=0; uint32_t sum=0; int w=block_walk(stm,E,&nb,&sum,&ep);
      printf("%s WALK enclen=%zu nb=%d sum=%u endpos=%d w=%d\n",cell,E,nb,sum,ep,w); fflush(stdout); } }
  else if(!strcmp(cell,"A2-41")){ flen=SRCB; build_forge(FG_RAW4101,fg,&flen); exec_one(cell,0,1,E05,fg,flen,0,5000,0,0,0,0,64,0,0); }
  /* ---- A2-W5 ---- */
  else if(!strcmp(cell,"A2-50")){ tiny_size(cell,16384); }
  else if(!strcmp(cell,"A2-51")){ tiny_size(cell,24576); }
  else if(!strcmp(cell,"A2-52")){ tiny_size(cell,32768); }
  else if(!strcmp(cell,"A2-53")){ tiny_size(cell,40960); }
  else if(!strcmp(cell,"A2-54")){ tiny_size(cell,49152); }
  else if(!strcmp(cell,"A2-55")){ tiny_size(cell,57344); }
  else if(!strcmp(cell,"A2-56")){ tiny_size(cell,65536); }
  else if(!strcmp(cell,"A2-57")){ size_t grid[]={16384,20480,24576,28672,32768,36864,40960,45056,49152,53248,57344,61440,65536};
    for(int i=0;i<13;i++){ char sub[32]; snprintf(sub,32,"%s-G%d",cell,i); tiny_size(sub,grid[i]); } }
  /* ---- F follow-ups (post-deck; see FOLLOWUPS.md) ---- */
  else if(!strcmp(cell,"F1")){ size_t e=valid_stream(F_TEXT,32768,1001u,E05,stm,SRCB);
    uint8_t*inp=(uint8_t*)malloc(32768); fill_fixture(F_TEXT,inp,32768,1001u);
    printf("%s CTRL enclen=%zu inputfnv=%08x\n",cell,e,fnv(inp,32768)); fflush(stdout); free(inp);
    exec_one(cell,0,1,E05,stm,e,0,32768,0,1,0,0,64,0,0); }
  else if(!strcmp(cell,"F2")){ size_t e=valid_stream(F_PAT_ABCD,4096,0,E05,stm,SRCB);
    printf("%s CTRL enclen=%zu\n",cell,e); fflush(stdout);
    uint32_t fo=stm[7]|(stm[8]<<8);
    printf("%s CTRL fo=%u flags=%02x%02x\n",cell,fo,stm[fo+1],stm[fo]); fflush(stdout);
    exec_one(cell,2,1,E05,stm,e,0,4096,0,0,0,0,64,0,0);
    memcpy(fg,stm,e); fg[fo]|=0x00; fg[fo+1]|=0xF0;
    exec_one(cell,0,1,E05,fg,e,0,4096,0,0,0,0,64,0,0);
    memcpy(fg,stm,e); fg[fo]=(fg[fo]&~7)|3;
    exec_one(cell,1,1,E05,fg,e,0,4096,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"F3")){ uint8_t*cb=(uint8_t*)malloc(32);
    /* ds=32 bo=12 fo=12 region 'H',0x00,pad footer tok1 lit1 */
    uint8_t base[]={0x01,0x20,0x00,0x00,0x00,0x0c,0x00,0x0c,0x00,0x48,0x00,0x00,0x00,0x00,0x01,0x00,0x00,0x00,0x01,0x00,0x00,0x00};
    memcpy(cb,base,22);
    exec_one(cell,0,1,E05,cb,22,0,64,0,0,0,1,64,0,0);
    cb[22]=0xFF;
    exec_one(cell,1,1,E05,cb,23,0,64,0,0,0,0,64,0,0);
    free(cb); }
  else if(!strcmp(cell,"F4")){ flen=SRCB; build_forge(FG_RAW4101,tmp,&flen);
    exec_overlap(cell,0,1,E05,tmp,flen,16384,0,1,5000,0);
    exec_overlap(cell,1,1,E05,tmp,flen,16384,0,2048,5000,0);
    exec_overlap(cell,2,1,E05,tmp,flen,16384,0,4100,5000,0);
    exec_overlap(cell,3,1,E05,tmp,flen,16384,0,8192,5000,0); }
  else if(!strcmp(cell,"F5")){ fill_fixture(F_PRNG,tmp,16384,11u);
    exec_overlap(cell,0,0,E05,tmp,16384,32768,0,0,20480,0);
    exec_overlap(cell,1,0,E05,tmp,16384,65536,0,32768,20480,0); }
  else if(!strcmp(cell,"F6")){ size_t grid[]={57344,57856,58368,58880,59392,59904,60416,60928,61440};
    for(int i=0;i<9;i++){ size_t S=grid[i];
      uint8_t*src=(uint8_t*)malloc(S); uint8_t*dst=(uint8_t*)malloc(S+131072);
      fill_fixture(F_TEXT,src,S,1000u+S);
      size_t e=setup_encode(src,S,dst,S+65536,E05);
      int nb=0,ep=0; uint32_t sum=0; int w=block_walk(dst,e,&nb,&sum,&ep);
      uint32_t ds0=e>=5?(uint32_t)(dst[1]|(dst[2]<<8)|(dst[3]<<16)|(dst[4]<<24)):0;
      printf("%s BISECT S=%zu enclen=%zu nb=%d sum=%u ds0=%u w=%d tag0=%02x\n",cell,S,e,nb,sum,ds0,w,e>0?dst[0]:0); fflush(stdout);
      free(src); free(dst); } }
  else if(!strcmp(cell,"F7")){ uint8_t cb[]={0x01,0x20,0x00,0x00,0x00,0x0c,0x00,0x0c,0x00,0x48,0x20,0x00,0x00,0x00,0x01,0x00,0x00,0x00,0x01,0x00,0x00,0x00,0xFF};
    exec_one(cell,0,1,E05,cb,23,0,64,0,0,0,0,64,0,0); }
  else if(!strcmp(cell,"F9")){ uint8_t*rs=(uint8_t*)malloc(4107);
    rs[0]=0x00; rs[1]=0x05; rs[2]=0x10; rs[3]=0; rs[4]=0;
    for(int i=0;i<4101;i++)rs[5+i]=(uint8_t)(i&0xFF); rs[4106]=0xFF;
    exec_overlap(cell,0,1,E05,rs,4107,16384,0,6,100,0);
    exec_overlap(cell,1,1,E05,rs,4107,16384,0,1,100,0);
    exec_overlap(cell,2,1,E05,rs,4107,16384,0,8192,100,0);
    free(rs); }
  else if(!strcmp(cell,"F10")){ uint8_t*inp=(uint8_t*)malloc(16384); fill_fixture(F_PRNG,inp,16384,11u);
    uint32_t inpfnv=fnv(inp,16384);
    size_t pg=pgSZ(); size_t an=((32768+pg-1)/pg)*pg, dn=((65536+pg-1)/pg)*pg;
    shctl_t*ctl=(shctl_t*)shmap(sizeof(*ctl)); memset((void*)ctl,0,sizeof(*ctl));
    uint8_t*ar=(uint8_t*)shmap(an); uint8_t*d2=(uint8_t*)shmap(dn);
    memcpy(ar,inp,16384); memset(d2,0xA5,65536);
    pid_t c1=fork();
    if(c1==0){ errno=ERRMARK; size_t r=p_enc(ar,20480,ar,16384,NULL,E05); ctl->ret=r; ctl->errafter=errno; _exit(0); }
    int st1=0,s1=0; { pid_t w; do{w=waitpid(c1,&st1,0);}while(w<0&&errno==EINTR); }
    if(WIFSIGNALED(st1))s1=WTERMSIG(st1);
    size_t r1=s1?0:(size_t)ctl->ret;
    int nb=0,ep=0; uint32_t sum=0; int wres=-9;
    if(!s1&&r1>0)wres=block_walk(ar,r1,&nb,&sum,&ep);
    char hx[128]; if(r1>0)hexstr(hx,ar,r1,16);
    printf("%s PHASE1 inenc ret=%zu crash=%d walk nb=%d sum=%u endpos=%d w=%d head=%s\n",cell,r1,s1,nb,sum,ep,wres,r1>0?hx:"(none)"); fflush(stdout);
    size_t r2=0; int s2=0; uint32_t d2fn=0; int match=0;
    if(!s1&&r1>0){
      pid_t c2=fork();
      if(c2==0){ errno=ERRMARK; size_t r=p_dec(d2,65536,ar,r1,NULL,E05); ctl->ret=r; _exit(0); }
      int st2=0; { pid_t w; do{w=waitpid(c2,&st2,0);}while(w<0&&errno==EINTR); }
      if(WIFSIGNALED(st2))s2=WTERMSIG(st2); else r2=(size_t)ctl->ret;
      if(!s2&&r2>0){ d2fn=fnv(d2,r2); match=(r2==16384&&d2fn==inpfnv); }
      printf("%s PHASE2 dec ret=%zu crash=%d d2fnv=%08x inpfnv=%08x match=%d\n",cell,r2,s2,d2fn,inpfnv,match); fflush(stdout);
    }
    munmap(ar,an); munmap(d2,dn); munmap(ctl,sizeof(*ctl)); free(inp); }
  else if(!strcmp(cell,"F8")){ fill_fixture(F_ONE_A,tmp,1,0); exec_one(cell,0,0,E05,tmp,1,0,64,0,0,0,0,64,0,0);
    fill_fixture(F_PRNG,tmp,16384,11u); exec_one(cell,1,0,E05,tmp,16384,0,20480,0,0,0,0,64,0,0);
    fill_fixture(F_PRNG,tmp,4101,4101u); exec_one(cell,2,0,E05,tmp,4101,0,8192,0,0,0,0,64,0,0); }
  else { printf("%s UNKNOWN-CELL\n",cell); fflush(stdout); free(tmp); free(stm); free(fg); return 4; }
  free(tmp); free(stm); free(fg);
  if(heapfrag)free(heapfrag);
  return 0;
}

