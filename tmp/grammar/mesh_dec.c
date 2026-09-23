/* mesh_dec.c — decode forged streams, report return + hash.
 * usage: ./mesh_dec <infile> <expected_len>
 * prints dec_len + first/last bytes hash + match vs original (if _d32k.bin? no, generic: just dec_len and sha of output)
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: %s <enc> <explen>\n", argv[0]); return 2; }
    FILE *f=fopen(argv[1],"rb");
    if(!f){perror("fopen");return 1;}
    fseek(f,0,SEEK_END); long elen=ftell(f); fseek(f,0,SEEK_SET);
    uint8_t *enc=malloc(elen); fread(enc,1,elen,f); fclose(f);
    long explen=atol(argv[2]);
    uint8_t *dec=malloc(explen?explen:1);
    size_t d=compression_decode_buffer(dec,explen,enc,elen,NULL,(compression_algorithm)0xE05);
    // simple hash: FNV-1a 64
    unsigned long long h=1469598103934665603ULL;
    for(size_t i=0;i<d;i++){h^=dec[i]; h*=1099511628211ULL;}
    printf("dec=%zu expected=%ld hash=%016llx\n",d,explen,h);
    if(d>0){
        printf("first16=");
        for(size_t i=0;i<d&&i<16;i++) printf("%02x",dec[i]);
        printf("\n");
    }
    free(enc); free(dec);
    return 0;
}
