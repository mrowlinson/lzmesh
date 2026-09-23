/* enc.c — own harness, live host codec 0xE05. encode file->file, verify decode. */
#include <compression.h>
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static void *xmalloc(size_t n){ void *p=malloc(n?n:1); if(!p){fprintf(stderr,"oom %zu\n",n); exit(2);} return p; }
static uint8_t *read_file(const char *path, size_t *out_len){
    FILE *f=fopen(path,"rb"); if(!f){perror(path); exit(2);}
    fseek(f,0,SEEK_END); long n=ftell(f); fseek(f,0,SEEK_SET);
    if(n<0) n=0;
    uint8_t *b=xmalloc((size_t)n?n:1);
    if(n>0 && fread(b,1,(size_t)n,f)!=(size_t)n){perror("fread"); exit(2);}
    fclose(f); *out_len=(size_t)n; return b;
}
static void write_file(const char *path, uint8_t *b, size_t n){
    FILE *f=fopen(path,"wb"); if(!f){perror(path); exit(2);}
    if(n>0 && fwrite(b,1,n,f)!=n){perror("fwrite"); exit(2);}
    fclose(f);
}
int main(int argc, char **argv){
    if(argc!=3){fprintf(stderr,"usage: %s in out\n",argv[0]); return 2;}
    size_t in_len=0; uint8_t *in=read_file(argv[1],&in_len);
    size_t enc_scratch_sz = compression_encode_scratch_buffer_size(COMPRESSION_LZMESH);
    size_t dec_scratch_sz = compression_decode_scratch_buffer_size(COMPRESSION_LZMESH);
    void *enc_scratch = enc_scratch_sz? xmalloc(enc_scratch_sz):NULL;
    /* dst bound: input + slack for multi-block headers. 64k blocks => ~5*B overhead; be generous. */
    size_t dst_cap = in_len + 131072;
    if(dst_cap < 65536) dst_cap = 65536;
    uint8_t *enc = xmalloc(dst_cap);
    size_t e = compression_encode_buffer(enc, dst_cap, in, in_len, enc_scratch, COMPRESSION_LZMESH);
    if(e==0 && in_len!=0){ fprintf(stderr,"encode failed in_len=%zu\n",in_len); return 1; }
    /* empty input must still produce 1 byte; encode returning 0 there would be fail */
    if(in_len==0 && e==0){ fprintf(stderr,"encode empty returned 0\n"); return 1; }
    write_file(argv[2], enc, e);
    /* verify decode round-trip */
    void *dec_scratch = dec_scratch_sz? xmalloc(dec_scratch_sz):NULL;
    uint8_t *dec = xmalloc(in_len?in_len:1);
    size_t d = 0;
    if(in_len>0){
        d = compression_decode_buffer(dec, in_len, enc, e, dec_scratch, COMPRESSION_LZMESH);
    } else {
        /* decode empty: dst cap 1, expect 0 */
        uint8_t dummy=0xAA;
        d = compression_decode_buffer(&dummy, 0, enc, e, dec_scratch, COMPRESSION_LZMESH);
    }
    int match = (d==in_len) && (in_len==0 || memcmp(in,dec,in_len)==0);
    printf("%zu %zu %zu %d %zu %zu\n", in_len, e, d, match, enc_scratch_sz, dec_scratch_sz);
    return match?0:1;
}
