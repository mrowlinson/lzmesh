/* modesel encdump — own clean-room harness, no spec-code reuse.
 * Encodes input file with given selector, walks framing+footer itself.
 * Usage: ./encdump <selector_hex> <input_file>
 * Output: human+machine lines to stdout.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif

static uint32_t rd32le(const uint8_t *p){return ((uint32_t)p[0])|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);}
static uint16_t rd16le(const uint8_t *p){return (uint16_t)p[0]|((uint16_t)p[1]<<8);}

static const char* modename(int m){
  switch(m){case 0:return "RAW";case 1:return "REPEAT";case 2:return "HUFFMAN";default:return "RESV";}
}

int main(int argc, char **argv){
  if(argc<3){fprintf(stderr,"usage: %s <selector_hex> <input_file>\n",argv[0]);return 2;}
  unsigned sel=0; if(sscanf(argv[1],"%x",&sel)!=1){fprintf(stderr,"bad selector\n");return 2;}
  const char *inpath=argv[2];
  FILE *f=fopen(inpath,"rb"); if(!f){perror("fopen in");return 2;}
  fseek(f,0,SEEK_END); long inlen=ftell(f); fseek(f,0,SEEK_SET);
  if(inlen<0) inlen=0;
  uint8_t *inbuf=(uint8_t*)malloc(inlen>0?inlen:1);
  if(inlen>0 && fread(inbuf,1,inlen,f)!=(size_t)inlen){perror("fread");return 2;}
  fclose(f);
  size_t dstcap=(size_t)inlen+70000; if(dstcap<70000) dstcap=70000;
  uint8_t *enc=(uint8_t*)malloc(dstcap);
  size_t e=compression_encode_buffer(enc,dstcap,inbuf,(size_t)inlen,NULL,(compression_algorithm)sel);
  printf("INPUT bytes=%ld selector=0x%x ENC bytes=%zu\n",(long)inlen,sel,e);
  if(e==0){printf("ENCODE_FAIL\n");return 0;}
  // walk
  size_t pos=0; int bi=0; size_t sum_raw=0;
  size_t total_blocks=0;
  while(pos<e){
    uint8_t tag=enc[pos];
    if(tag==0xFF){
      printf("BLOCK end pos=%zu terminator_lands_final=%d\n",pos,(pos==e-1));
      pos+=1; break;
    } else if(tag==0x00){
      if(pos+5>e){printf("TRUNC raw header at %zu\n",pos);break;}
      uint32_t ds=rd32le(enc+pos+1);
      printf("BLOCK %d RAW pos=%zu decoded_size=%u total_len=%u\n",bi,pos,ds,5+ds);
      sum_raw+=ds; total_blocks++;
      pos+=5+(size_t)ds; bi++;
    } else if(tag==0x01){
      if(pos+9>e){printf("TRUNC comp header at %zu\n",pos);break;}
      uint32_t ds=rd32le(enc+pos+1);
      uint16_t bso=rd16le(enc+pos+5);
      uint16_t fso=rd16le(enc+pos+7);
      printf("BLOCK %d COMP pos=%zu decoded_size=%u bitstream_off=%u footer_off=%u total_len=%u\n",
        bi,pos,ds,bso,fso,(unsigned)fso+10);
      // constraint checks (own walk verification)
      size_t remaining=e-pos;
      int c1=remaining>=9, c4=bso>=9, c5=bso<=fso, c6=fso<ds, c7=(fso+10<remaining);
      printf("  C1=%d C4=%d C5=%d C6=%d C7=%d remaining=%zu\n",c1,c4,c5,c6,c7,remaining);
      if(pos+fso+10>e){printf("  TRUNC footer\n");break;}
      const uint8_t *foot=enc+pos+fso;
      uint16_t flags=rd16le(foot+0);
      uint16_t tokc=rd16le(foot+2);
      uint16_t lenc=rd16le(foot+4);
      uint16_t litc=rd16le(foot+6);
      uint16_t disc=rd16le(foot+8);
      int m0=flags&7, m1=(flags>>3)&7, m2=(flags>>6)&7, m3=(flags>>9)&7, resv=(flags>>12)&15;
      printf("  FOOTER flags=0x%04x lit_mode=%d/%s tok_mode=%d/%s len_mode=%d/%s dis_mode=%d/%s resv=%d\n",
        flags,m0,modename(m0),m1,modename(m1),m2,modename(m2),m3,modename(m3),resv);
      printf("  COUNTS tok=%u len=%u lit=%u dis=%u\n",tokc,lenc,litc,disc);
      int c8=tokc!=0, c9=tokc<=ds, c10=lenc<=ds, c11=litc<=ds, c12=disc<=tokc;
      printf("  C8=%d C9=%d C10=%d C11=%d C12=%d\n",c8,c9,c10,c11,c12);
      size_t byteregion_len=(bso>=9)?(size_t)(bso-9):0;
      size_t bitregion_len=(fso>=bso)?(size_t)(fso-bso):0;
      printf("  BYTEREGION len=%zu BITREGION len=%zu\n",byteregion_len,bitregion_len);
      // byte region cursor in substream order 0,1,2,3 for RAW/REPEAT
      size_t cur=pos+9;
      size_t bend=pos+bso;
      int modes[4]={m0,m1,m2,m3};
      uint16_t counts[4]={litc,tokc,lenc,disc};
      const char *names[4]={"lit","tok","len","dis"};
      for(int s=0;s<4;s++){
        if(modes[s]==0){ // RAW
          printf("  SUB %s RAW count=%u cursor_avail=%zu ",names[s],counts[s],(cur<=bend?bend-cur:0));
          if(cur+counts[s]<=bend){
            // distinct count
            int seen[256]={0}; int nd=0;
            for(unsigned i=0;i<counts[s];i++){if(!seen[enc[cur+i]]){seen[enc[cur+i]]=1;nd++;}}
            printf("distinct=%d firstbytes=",nd);
            for(unsigned i=0;i<counts[s]&&i<16;i++) printf("%02x",enc[cur+i]);
            if(counts[s]>16) printf("...");
            printf("\n");
          } else printf("OVERRUN\n");
          cur+=counts[s];
        } else if(modes[s]==1){ // REPEAT
          printf("  SUB %s REPEAT count=%u cursor_avail=%zu ",names[s],counts[s],(cur<=bend?bend-cur:0));
          if(cur+1<=bend){printf("byte=%02x\n",enc[cur]);} else printf("OVERRUN\n");
          cur+=1;
        } else if(modes[s]==2){
          printf("  SUB %s HUFFMAN count=%u (lanes)\n",names[s],counts[s]);
        } else {
          printf("  SUB %s RESV%d count=%u\n",names[s],modes[s],counts[s]);
        }
      }
      printf("  CURSOR end=%zu bend=%zu match=%d\n",cur,bend,(cur==bend));
      // bitstream index parse (own): index_bits=top5 of last byte
      if(bitregion_len>0){
        uint8_t last=enc[pos+fso-1];
        unsigned ib=last>>3;
        printf("  BITSTREAM lastbyte=0x%02x index_bits=%u\n",last,ib);
        if(ib>=1&&ib<=23){
          size_t index_size=(7*ib+12)/8; if(index_size<4) index_size=4;
          printf("  BITSTREAM index_size=%zu payload=%zu\n",index_size,
            bitregion_len>=index_size?bitregion_len-index_size:0);
        }
      } else {
        printf("  BITSTREAM empty\n");
      }
      // hex dump footer + nearby
      printf("  FOOTHEX");
      for(int i=0;i<10;i++) printf(" %02x",foot[i]);
      printf("\n");
      sum_raw+=ds; total_blocks++;
      pos+=fso+10; bi++;
    } else {
      printf("BADTAG 0x%02x at %zu\n",tag,pos); break;
    }
  }
  printf("WALK end_pos=%zu enc_size=%zu exact=%d sum_raw=%zu input=%ld sum_match=%d blocks=%zu\n",
    pos,e,(pos==e),sum_raw,(long)inlen,(sum_raw==(size_t)inlen),total_blocks);
  // decode check
  uint8_t *dec=(uint8_t*)malloc(inlen>0?inlen:1);
  size_t d=compression_decode_buffer(dec,inlen>0?inlen:1,enc,e,NULL,(compression_algorithm)sel);
  int match=(d==(size_t)inlen)&&(inlen==0||memcmp(inbuf,dec,inlen)==0);
  printf("DECODE bytes=%zu match=%d\n",d,match);
  return 0;
}
