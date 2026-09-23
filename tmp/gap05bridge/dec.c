// dec.c — own dlopen/decode harness. explicit scratch, MOK check.
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static void hd(uint8_t*b,size_t n){for(size_t i=0;i<n;i++)printf("%02x%s",b[i],(i+1)%16?" ":"\n");}
int main(int a,char**v){
 if(a<3){fprintf(stderr,"usage: dec stream.bin expected.bin [scratchdump.bin]\n");return 2;}
 FILE*f=fopen(v[1],"rb");fseek(f,0,SEEK_END);long sn=ftell(f);fseek(f,0,SEEK_SET);
 uint8_t*src=malloc(sn);fread(src,1,sn,f);fclose(f);
 FILE*g=fopen(v[2],"rb");fseek(g,0,SEEK_END);long en=ftell(g);fseek(g,0,SEEK_SET);
 uint8_t*exp=malloc(en?en:1);if(en)fread(exp,1,en,g);fclose(g);
 size_t ds=compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
 uint8_t*scr=calloc(1,ds);
 size_t cap=en?en:1; uint8_t*dst=calloc(1,cap+64);
 memset(dst,0xA5,cap+64);
 size_t r=compression_decode_buffer(dst,cap,src,sn,scr,COMPRESSION_LZMESH);
 int mok=(r==(size_t)en&&memcmp(dst,exp,en)==0);
 printf("ret=%zu exp=%ld mok=%s ds=%zu\n",r,en,mok?"PASS":"FAIL",ds);
 printf("src_head: ");hd(src,sn<32?sn:32);
 printf("dst_head: ");hd(dst,(r<32?r:32));
 if(a>3){FILE*o=fopen(v[3],"wb");fwrite(scr,1,ds,o);fclose(o);printf("scratch_dump=%s\n",v[3]);}
 free(src);free(exp);free(scr);free(dst);
 return 0;
}
