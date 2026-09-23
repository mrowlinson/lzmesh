#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint16_t rd16(const uint8_t *p){ return (uint16_t)(p[0]|(p[1]<<8)); }
static uint32_t rd32(const uint8_t *p){ return (uint32_t)(p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24)); }
static void wr32(uint8_t *p, uint32_t v){ p[0]=v&0xff; p[1]=(v>>8)&0xff; p[2]=(v>>16)&0xff; p[3]=(v>>24)&0xff; }
static uint8_t* load(const char *fn,size_t *n){ FILE *f=fopen(fn,"rb"); fseek(f,0,SEEK_END); long s=ftell(f); fseek(f,0,SEEK_SET); uint8_t *b=malloc(s); if(fread(b,1,s,f)!=(size_t)s) return 0; fclose(f); *n=s; return b; }
int main(void){
    /* F-zeros f2=16: test dec 15,16,17,18 */
    size_t el; uint8_t *enc=load("encode-F-zeros-10K.bin",&el);
    uint16_t f2=rd16(enc+7); printf("F-zeros f2=%u\n",f2);
    uint32_t t[]={15,16,17,18,100};
    for(size_t i=0;i<5;i++){ uint8_t *b=malloc(el);memcpy(b,enc,el); wr32(b+1,t[i]);
        uint8_t *d=malloc(10000); size_t r=compression_decode_buffer(d,10000,b,el,NULL,0xE05);
        printf("DEC-%u (f2=%u, f2<dec=%d) ret=%zu %s\n",t[i],f2,f2<t[i],r,r==0?"REJECT":"ACCEPT"); free(b);free(d); }
    free(enc);
    /* F-alpha16 first blk f2=5716: test dec 5715,5716,5717 */
    enc=load("encode-F-alpha16-20K.bin",&el);
    f2=rd16(enc+7); uint32_t td=rd32(enc+1); printf("F-alpha16 blk0 f2=%u true_dec=%u\n",f2,td);
    uint32_t t2[]={5715,5716,5717,5718,9899,9900};
    for(size_t i=0;i<6;i++){ uint8_t *b=malloc(el);memcpy(b,enc,el); wr32(b+1,t2[i]);
        uint8_t *d=malloc(20000); size_t r=compression_decode_buffer(d,20000,b,el,NULL,0xE05);
        printf("DEC-%u (f2<dec=%d) ret=%zu %s\n",t2[i],f2<t2[i],r,r==0?"REJECT":"ACCEPT"); free(b);free(d); }
    free(enc);
    return 0;
}
