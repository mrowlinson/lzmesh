#include <compression.h>
#include <stdio.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(void){
 printf("dec_scratch e05=%zu\n", compression_decode_scratch_buffer_size(COMPRESSION_LZMESH));
 printf("enc_scratch e05=%zu\n", compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
 for(unsigned a=0xE00;a<=0xE0F;a++){
   char in[64]; char out[1024];
   __builtin_memset(in,'A',sizeof in);
   size_t e=compression_encode_buffer((uint8_t*)out,sizeof out,(uint8_t*)in,sizeof in,NULL,(compression_algorithm)a);
   printf("enc %x -> %zu\n",a,e);
 }
 return 0;
}
