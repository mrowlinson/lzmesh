// printconsts: emit public compression_algorithm values (via compiler, not by reading headers)
#include <compression.h>
#include <stdio.h>
int main(void) {
    printf("ZLIB=0x%x LZFSE=0x%x LZMA=0x%x LZ4=0x%x BROTLI=0x%x LZBITMAP=0x%x\n",
           COMPRESSION_ZLIB, COMPRESSION_LZFSE, COMPRESSION_LZMA,
           COMPRESSION_LZ4, COMPRESSION_BROTLI, COMPRESSION_LZBITMAP);
#ifdef COMPRESSION_LZMESH
    printf("LZMESH=0x%x\n", COMPRESSION_LZMESH);
#else
    printf("LZMESH=UNDEF\n");
#endif
#ifdef COMPRESSION_LZRAVEN
    printf("LZRAVEN=0x%x\n", COMPRESSION_LZRAVEN);
#else
    printf("LZRAVEN=UNDEF\n");
#endif
    return 0;
}
