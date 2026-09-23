// enc.c — own encode harness. explicit scratch dump, round-trip check optional.
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int a,char**v){
 if(a<4){fprintf(stderr,"usage: enc in.bin out.bin sel_hex [scrdump.bin] [nulls:0/1]\n");return 2;}
 FILE*f=fopen(v[1],"rb");fseek(f,0,SEEK_END);long n=ftell(f);fseek(f,0,SEEK_SET);
 uint8_t*in=malloc(n?n:1);if(n)fread(in,1,n,f);fclose(f);
 unsigned sel=0; sscanf(v[3],"%x",&sel);
 size_t es=compression_encode_scratch_buffer_size((compression_algorithm)sel);
 int nulls=(a>5)?atoi(v[5]):0;
 uint8_t*scr=nulls?NULL:calloc(1,es);
 size_t cap=n+1024*1024; uint8_t*out=malloc(cap);
 size_t r=compression_encode_buffer(out,cap,in,n,scr,(compression_algorithm)sel);
 printf("enclen=%zu inlen=%ld sel=0x%x es=%zu nulls=%d\n",r,n,sel,es,nulls);
 FILE*g=fopen(v[2],"wb");fwrite(out,1,r,g);fclose(g);
 if(a>4&&!nulls){FILE*o=fopen(v[4],"wb");fwrite(scr,1,es,o);fclose(o);printf("scratch_dump=%s\n",v[4]);}
 free(in);free(out);if(scr)free(scr);
 return 0;
}
