#include <compression.h>
#include <stdio.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
int main(void){
    printf("dec_scratch_E05=%zu\n", compression_decode_scratch_buffer_size(COMPRESSION_LZMESH));
    printf("enc_scratch_E05=%zu\n", compression_encode_scratch_buffer_size(COMPRESSION_LZMESH));
    return 0;
}
