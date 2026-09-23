#include <compression.h>
#include <stdio.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(void){
  printf("enc_sz=%zu dec_sz=%zu\n",
    compression_encode_scratch_buffer_size(COMPRESSION_LZMESH),
    compression_decode_scratch_buffer_size(COMPRESSION_LZMESH));
  return 0;
}
