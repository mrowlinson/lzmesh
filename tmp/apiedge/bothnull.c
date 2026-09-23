#include <compression.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#define E05 ((compression_algorithm)0xE05)
int main(int argc,char**argv){
    const char*m=argv[1];
    size_t r=9999;
    if(strcmp(m,"enc_both_null_0")==0) r=compression_encode_buffer(NULL,0,NULL,0,NULL,E05);
    else if(strcmp(m,"enc_both_null_big")==0) r=compression_encode_buffer(NULL,65536,NULL,4096,NULL,E05);
    else if(strcmp(m,"enc_dstnull_srcnull_s0_dbig")==0) r=compression_encode_buffer(NULL,65536,NULL,0,NULL,E05);
    else if(strcmp(m,"dec_both_null_0")==0) r=compression_decode_buffer(NULL,0,NULL,0,NULL,E05);
    else if(strcmp(m,"dec_both_null_big")==0) r=compression_decode_buffer(NULL,65536,NULL,27,NULL,E05);
    else if(strcmp(m,"dec_dstnull_srcnull_s0_dbig")==0) r=compression_decode_buffer(NULL,65536,NULL,0,NULL,E05);
    else return 2;
    printf("CASE=%s RET=%zu\n",m,r);
    return 0;
}
