// dec2.c — scratch-reuse probe. A/scratch dump; B/same-scratch dump; B/fresh dump.
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint8_t*rd(const char*p,long*n){FILE*f=fopen(p,"rb");fseek(f,0,SEEK_END);*n=ftell(f);fseek(f,0,SEEK_SET);uint8_t*b=malloc(*n?*n:1);if(*n)fread(b,1,*n,f);fclose(f);return b;}
int main(int a,char**v){
 if(a<7){fprintf(stderr,"usage: dec2 A.bin A.exp B.bin B.exp S1 S2 S3\n");return 2;}
 long an,aen,bn,ben; uint8_t*A=rd(v[1],&an),*Ae=rd(v[2],&aen),*B=rd(v[3],&bn),*Be=rd(v[4],&ben);
 size_t ds=compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
 uint8_t*S=calloc(1,ds);
 uint8_t*da=calloc(1,aen+64),*db=calloc(1,ben+64);
 size_t ra=compression_decode_buffer(da,aen,A,an,S,COMPRESSION_LZMESH);
 FILE*o=fopen(v[5],"wb");fwrite(S,1,ds,o);fclose(o);
 size_t rb=compression_decode_buffer(db,ben,B,bn,S,COMPRESSION_LZMESH);
 o=fopen(v[6],"wb");fwrite(S,1,ds,o);fclose(o);
 memset(S,0,ds);
 size_t rb2=compression_decode_buffer(db,ben,B,bn,S,COMPRESSION_LZMESH);
 o=fopen(v[7],"wb");fwrite(S,1,ds,o);fclose(o);
 printf("ra=%zu/%ld rb_reuse=%zu/%ld rb_fresh=%zu/%ld ds=%zu\n",ra,aen,rb,ben,rb2,ben,ds);
 return 0;
}
