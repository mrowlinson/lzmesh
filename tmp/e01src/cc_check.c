#include <compression.h>
#include <stdio.h>
int main(void){
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
 printf("dec=%zu enc=%zu\n", compression_decode_scratch_buffer_size(COMPRESSION_LZMESH), compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
 return 0;
}
