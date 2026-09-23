#include <compression.h>
#include <stdio.h>
int main(void) {
#ifdef COMPRESSION_LZMESH
    printf("IFDEF-DEFINED %d\n", (int)COMPRESSION_LZMESH);
#else
    printf("IFDEF-UNDEF\n");
#endif
    /* usability: reference the enumerator directly (no fallback define in this file) */
    printf("USE %d\n", (int)COMPRESSION_LZMESH);
    return 0;
}
