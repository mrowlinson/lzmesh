// hunt ib=2,3: small compressible blocks with ~10 matches at medium distances
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint64_t rs=0;
static uint64_t xr(void){uint64_t x=rs;x^=x>>12;x^=x<<25;x^=x>>27;rs=x;return x*0x2545F4914F6CDD1DULL;}
static inline uint16_t r16(const uint8_t*p){return p[0]|(p[1]<<8);}
static inline uint32_t r32(const uint8_t*p){return p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24);}
extern int dummy;
