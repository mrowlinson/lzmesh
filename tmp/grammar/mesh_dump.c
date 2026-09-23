/* mesh_dump.c — decode to file for inspection. usage: ./mesh_dump <enc> <explen> <out> */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){
    if(argc!=4){fprintf(stderr,"usage\n");return 2;}
    FILE*f=fopen(argv[1],"rb");fseek(f,0,SEEK_END);long el=ftell(f);fseek(f,0,SEEK_SET);
    uint8_t*e=malloc(el);fread(e,1,el,f);fclose(f);
    long xl=atol(argv[2]);uint8_t*d=malloc(xl?xl:1);
    size_t r=compression_decode_buffer(d,xl,e,el,NULL,(compression_algorithm)0xE05);
    printf("dec=%zu\n",r);
    if(r>0){FILE*o=fopen(argv[3],"wb");fwrite(d,1,r,o);fclose(o);}
    free(e);free(d);return 0;
}
