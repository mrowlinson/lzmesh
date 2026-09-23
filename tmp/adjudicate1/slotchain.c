#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint16_t u16le(uint8_t*p){return p[0]|p[1]<<8;}
static size_t trial(size_t Ln,size_t Lf,size_t Dn,size_t Df,int killfar){
    size_t fillB=Dn-Ln, fillA=Df-Lf-Ln-fillB;
    size_t n=Lf+fillA+Ln+fillB+Lf+32;
    uint8_t *in=malloc(n),*enc=malloc(n+1000);
    size_t pos=0;
    for(size_t i=0;i<Ln;i++) in[pos++]='N';
    if(killfar){for(size_t i=Ln;i<Lf;i++) in[pos++]='q'+(i%5);}
    else{for(size_t i=Ln;i<Lf;i++) in[pos++]='F';}
    for(size_t i=0;i<fillA;i++) in[pos++]='a'+(i%26);
    for(size_t i=0;i<Ln;i++) in[pos++]='N';
    for(size_t i=0;i<fillB;i++) in[pos++]='0'+(i%10);
    for(size_t i=0;i<Ln;i++) in[pos++]='N';
    for(size_t i=Ln;i<Lf;i++) in[pos++]='F';
    for(int i=0;i<32;i++) in[pos++]='Z';
    size_t e=compression_encode_buffer(enc,n+1000,in,n,NULL,(compression_algorithm)0xE05);
    uint16_t fo=u16le(enc+7);
    printf("Ln=%zu Lf=%zu killfar=%d e=%zu tok=%u dis=%u\n",Ln,Lf,killfar,e,u16le(enc+fo+2),u16le(enc+fo+8));
    free(in);free(enc);
    return e;
}
int main(void){
    trial(6,30,1000,5000,0); trial(6,30,1000,5000,1);
    trial(4,30,1000,5000,0); trial(4,30,1000,5000,1);
    return 0;
}
