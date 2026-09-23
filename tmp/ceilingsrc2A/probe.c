#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef size_t (*dec_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,int);
static void w16(uint8_t*p,uint32_t v){p[0]=v&255;p[1]=(v>>8)&255;}
static void w32(uint8_t*p,uint32_t v){p[0]=v&255;p[1]=(v>>8)&255;p[2]=(v>>16)&255;p[3]=(v>>24)&255;}
int main(int argc,char**argv){
 if(argc!=3){fprintf(stderr,"usage: probe R L\n");return 2;}
 long R=atol(argv[1]),L=atol(argv[2]);
 if(R<4||L<2||R>100000||L>100000){fprintf(stderr,"bad R/L\n");return 2;}
 long litc=R+1, ds=R+L+1, mcode=L-2;
 int len_short=(mcode<31)?(int)mcode:31;
 int token=(3<<6)|(1<<5)|len_short;
 long lit_need=R-3; int lit_bytes;
 if(R<3) lit_bytes=0; else if(lit_need==255||lit_need>255) lit_bytes=5; else lit_bytes=1;
 long mextra=mcode-31; int mat_bytes;
 if(mcode<31) mat_bytes=0; else if(mextra==255||mextra>255) mat_bytes=5; else mat_bytes=1;
 int lc=lit_bytes+mat_bytes;
 int brlen=1+1+lc+1;
 int bsoff=9+brlen, foff=bsoff;
 int blocklen=foff+10, srclen=blocklen+1;
 uint8_t*src=(uint8_t*)calloc(1,srclen);
 src[0]=0x01; w32(src+1,(uint32_t)ds); w16(src+5,(uint32_t)bsoff); w16(src+7,(uint32_t)foff);
 int o=9; src[o++]=0x41; src[o++]=(uint8_t)token;
 if(lit_bytes==1) src[o++]=(uint8_t)lit_need;
 else if(lit_bytes==5){src[o++]=0xFF;w32(src+o,(uint32_t)lit_need);o+=4;}
 if(mat_bytes==1) src[o++]=(uint8_t)mextra;
 else if(mat_bytes==5){src[o++]=0xFF;w32(src+o,(uint32_t)mextra);o+=4;}
 src[o++]=0x00;
 w16(src+foff,0x0009); w16(src+foff+2,1); w16(src+foff+4,(uint32_t)lc);
 w16(src+foff+6,(uint32_t)litc); w16(src+foff+8,1);
 src[blocklen]=0xFF;
 uint8_t*dst=(uint8_t*)malloc(ds?ds:1);
 memset(dst,0xCC,ds);
 const char*env=getenv("TARGET_DYLIB");
 const char*tryv[5]; int nt=0;
 if(env&&env[0]) tryv[nt++]=env;
 tryv[nt++]="/usr/lib/libcompression.dylib";
 tryv[nt++]="libcompression.dylib";
 tryv[nt++]="/System/Library/Frameworks/Compression.framework/Compression";
 void*h=NULL; const char*used=NULL; char eb[512]={0};
 for(int i=0;i<nt;i++){h=dlopen(tryv[i],RTLD_NOW);if(h){used=tryv[i];break;}const char*e=dlerror();if(e&&!eb[0])snprintf(eb,sizeof eb,"%s",e);}
 if(!h){printf("R=%ld L=%ld ERROR dlopen_fail %s\n",R,L,eb);return 1;}
 dec_fn dec=(dec_fn)dlsym(h,"compression_decode_buffer");
 if(!dec){printf("R=%ld L=%ld ERROR dlsym_fail\n",R,L);return 1;}
 size_t ret=dec(dst,(size_t)ds,src,(size_t)srclen,NULL,0xE05);
 int allA=1;
 if(ret==(size_t)ds){for(long i=0;i<ds;i++)if(dst[i]!=0x41){allA=0;break;}}else allA=0;
 const char*meas="OTHER";
 if(ret==(size_t)ds&&allA) meas="ACCEPT"; else if(ret==0) meas="REJECT";
 printf("R=%ld L=%ld litc=%ld lc=%d ds=%ld tok=0x%02x foff=%d bsoff=%d srclen=%d ret=%zu meas=%s bytes_ok=%d dylib=%s\n",
  R,L,litc,lc,ds,token,foff,bsoff,srclen,ret,meas,allA,used);
 return 0;
}
