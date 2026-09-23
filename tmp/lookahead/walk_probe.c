#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint16_t rd16(const uint8_t *p){ return (uint16_t)(p[0]|(p[1]<<8)); }
static uint32_t rd32(const uint8_t *p){ return (uint32_t)(p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24)); }

// Own framing walk. Returns 0 on structural error, else pos of END marker.
static int walk(const uint8_t *s, size_t n, size_t *endpos, size_t *sumdec, int verbose){
  size_t pos=0; size_t sum=0;
  while(1){
    if(pos>=n){ if(verbose) printf("walk: pos %zu >= n %zu, no END\n",pos,n); return 0; }
    uint8_t tag=s[pos];
    if(tag==0xFF){ *endpos=pos; *sumdec=sum; return 1; }
    else if(tag==0x00){
      if(pos+5>n){ if(verbose) printf("walk: raw hdr trunc at %zu\n",pos); return 0; }
      uint32_t ds=rd32(s+pos+1);
      if(verbose) printf("  blk@%zu RAW dec=%u len=%u\n",pos,ds,5+ds);
      if(ds==0){ if(verbose) printf("walk: raw dec 0\n"); return 0; }
      if(pos+5+(size_t)ds>n){ if(verbose) printf("walk: raw overrun\n"); return 0; }
      sum+=ds; pos+=5+(size_t)ds;
    } else if(tag==0x01){
      if(pos+9>n){ if(verbose) printf("walk: comp hdr trunc at %zu\n",pos); return 0; }
      uint32_t ds=rd32(s+pos+1);
      uint16_t bo=rd16(s+pos+5), fo=rd16(s+pos+7);
      size_t blen=(size_t)fo+10;
      if(verbose) printf("  blk@%zu COMP dec=%u bo=%u fo=%u blen=%zu rem=%zu\n",pos,ds,bo,fo,blen,n-pos);
      if(ds==0||bo<9||bo>fo){ if(verbose) printf("walk: comp constraint fail\n"); return 0; }
      if(pos+blen>n){ if(verbose) printf("walk: comp overrun: pos %zu + blen %zu > n %zu\n",pos,blen,n); return 0; }
      // footer peek
      if(pos+fo+10<=n){
        uint16_t fl=rd16(s+pos+fo), tc=rd16(s+pos+fo+2), lc=rd16(s+pos+fo+4),
                 litc=rd16(s+pos+fo+6), dc=rd16(s+pos+fo+8);
        size_t rs=(size_t)fo-(size_t)bo;
        if(verbose) printf("    flags=0x%04x modes L=%u T=%u N=%u D=%u tc=%u lc=%u litc=%u dc=%u rs=%zu\n",
          fl, fl&7,(fl>>3)&7,(fl>>6)&7,(fl>>9)&7, tc,lc,litc,dc,rs);
        if(rs>0){
          uint8_t last=s[pos+fo-1];
          unsigned ib=last>>3;
          size_t isz = ib==0?0:((7u*ib+12)/8);
          if(isz<4) isz=4;
          if(verbose) printf("    bitstream: last=0x%02x ib=%u isz=%zu payload=%zd\n",last,ib,isz,(ssize_t)rs-(ssize_t)isz);
        } else {
          if(verbose) printf("    bitstream: EMPTY\n");
        }
      }
      sum+=ds; pos+=blen;
    } else { if(verbose) printf("walk: bad tag 0x%02x at %zu\n",tag,pos); return 0; }
  }
}

static void gen_pattern(uint8_t *b, size_t n, int kind){
  size_t i;
  switch(kind){
    case 0: memset(b,'A',n); break;
    case 1: for(i=0;i<n;i++) b[i]=(i&1)?'B':'A'; break;
    case 2: { const char *t="The quick brown fox jumps over the lazy dog. "; size_t tl=strlen(t);
              for(i=0;i<n;i++) b[i]=t[i%tl]; break; }
    case 3: { unsigned s=12345; for(i=0;i<n;i++){ s=s*1103515245+12345; b[i]=(s>>16)&0xFF; } break; }
    case 4: { unsigned s=999; for(i=0;i<n;i++){ s=s*1103515245+12345; b[i]='a'+((s>>16)%26); } break; }
    case 5: for(i=0;i<n;i++) b[i]=(uint8_t)(i&0xFF); break;
    default: memset(b,'x',n); break;
  }
}

int main(int argc, char **argv){
  printf("dec_scratch=%zu enc_scratch=%zu\n",
    compression_decode_scratch_buffer_size(COMPRESSION_LZMESH),
    compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
  int kinds[]={0,1,2,3,4,5};
  size_t sizes[]={22,100,1000,10000,60000,200000};
  for(unsigned ki=0;ki<sizeof(kinds)/sizeof(kinds[0]);ki++){
    for(unsigned si=0;si<sizeof(sizes)/sizeof(sizes[0]);si++){
      int k=kinds[ki]; size_t n=sizes[si];
      uint8_t *in=malloc(n), *enc=malloc(n+1024+65536), *dec=malloc(n? n:1);
      gen_pattern(in,n,k);
      size_t e=compression_encode_buffer(enc,n+1024+65536,in,n,NULL,COMPRESSION_LZMESH);
      if(e==0){ printf("kind=%d n=%zu enc=0 FAIL\n",k,n); free(in);free(enc);free(dec); continue; }
      size_t d=compression_decode_buffer(dec,n,enc,e,NULL,COMPRESSION_LZMESH);
      int ok=(d==n&&memcmp(in,dec,n)==0);
      size_t endpos=0,sum=0;
      printf("=== kind=%d n=%zu enc=%zu dec=%zu ok=%d\n",k,n,e,d,ok);
      int w=walk(enc,e,&endpos,&sum,1);
      printf("  walk=%d endpos=%zu sum=%zu exact=%d\n",w,endpos,sum,(w&&endpos+1==e&&sum==n));
      free(in);free(enc);free(dec);
    }
  }
  return 0;
}
