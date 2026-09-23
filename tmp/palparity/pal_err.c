/* pal_err.c — error semantics + reserved bits + wide selector sweep.
 * Same dual-build discipline as pal_probe.c: raw numeric selectors only.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef PROBE_TAG
#define PROBE_TAG "unknown"
#endif

static uint32_t xs_state = 0x12345678u;
static uint32_t xs_next(void) {
    uint32_t x = xs_state;
    x ^= x << 13; x ^= x >> 17; x ^= x << 5;
    xs_state = x; return x;
}
static uint64_t fnv(const uint8_t *b, size_t n){
    uint64_t h=14695981039346656037ull;
    for(size_t i=0;i<n;i++){h^=b[i];h*=1099511628211ull;}
    return h;
}
static void gen_text(uint8_t *b, size_t n) {
    const char *s="The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs! ";
    size_t sl=strlen(s), o=0;
    while(o<n){ size_t c=sl; if(c>n-o)c=n-o; memcpy(b+o,s,c); o+=c; }
}

/* decode helper: returns got; prefix_ok compares first min(got,n) bytes */
static size_t trydec(uint8_t *dst, size_t cap, uint8_t *src, size_t slen,
                     unsigned sel, uint8_t *ref, size_t refn, int *pre) {
    size_t d = compression_decode_buffer(dst, cap, src, slen, NULL,
                                         (compression_algorithm)sel);
    size_t m = d < refn ? d : refn;
    m = m < cap ? m : cap;
    *pre = (m==0) || (memcmp(dst, ref, m)==0);
    return d;
}

int main(void) {
    printf("PROBE tag=%s\n", PROBE_TAG);
    uint8_t *in = malloc(65536+64);
    gen_text(in, 65536);
    uint8_t *enc = malloc(65536+65536+1024);
    size_t E = compression_encode_buffer(enc, 65536+65536+1024, in, 65536,
                                         NULL, (compression_algorithm)0xE05);
    printf("BASELINE in=65536 enc=%zu fnv=%016llx\n", E,
           (unsigned long long)fnv(enc,E));
    uint8_t *dec = malloc(65536+64);

    /* 1. truncation at 8 cut points */
    size_t cuts[8] = {1, 5, 9, 16, 32, 64, 0, 0};
    cuts[6] = E/2; cuts[7] = E-1;
    for (int i=0;i<8;i++){
        int pre=0;
        size_t d = trydec(dec, 65536, enc, cuts[i], 0xE05, in, 65536, &pre);
        printf("TRUNC cut=%zu got=%zu prefix_ok=%d\n", cuts[i], d, pre);
    }

    /* 2. bad tags */
    uint8_t bad[8] = {0,0,0,0,0,0,0,0};
    unsigned tags[] = {0x02,0x03,0x7F,0x80,0xFE};
    for (unsigned i=0;i<sizeof(tags)/sizeof(tags[0]);i++){
        bad[0]=(uint8_t)tags[i]; bad[5]=0xFF;
        int pre=0;
        size_t d = trydec(dec, 64, bad, 6, 0xE05, in, 0, &pre);
        printf("BADTAG tag=0x%02x got=%zu\n", tags[i], d);
    }

    /* 3. undersized destination */
    {
        size_t caps[] = {1, 100, 32768, 65535, 65536, 65537};
        for (unsigned i=0;i<sizeof(caps)/sizeof(caps[0]);i++){
            memset(dec, 0xAA, 65536+64);
            int pre=0;
            size_t d = trydec(dec, caps[i], enc, E, 0xE05, in, 65536, &pre);
            printf("SHORTCAP cap=%zu got=%zu prefix_ok=%d\n", caps[i], d, pre);
        }
    }

    /* 4. foreign payloads decoded as E05 */
    {
        uint8_t *fpay = malloc(70000);
        unsigned fals[] = {0x100,0x205,0x402,0x501};
        const char *fn[] = {"lzfse","zlib","lz4","lzma"};
        for (unsigned i=0;i<4;i++){
            size_t fe = compression_encode_buffer(fpay, 70000, in, 65536,
                        NULL, (compression_algorithm)fals[i]);
            int pre=0; size_t d=0;
            if (fe>0) d = trydec(dec, 65536, fpay, fe, 0xE05, in, 65536, &pre);
            printf("FOREIGN as=E05 from=%s enc=%zu got=%zu\n", fn[i], fe, d);
        }
        /* reverse: E05 payload decoded as foreign */
        for (unsigned i=0;i<4;i++){
            int pre=0;
            size_t d = trydec(dec, 65536, enc, E, fals[i], in, 65536, &pre);
            printf("FOREIGN as=%s from=E05 got=%zu prefix_ok=%d\n", fn[i], d, pre);
        }
        free(fpay);
    }

    /* 5. single-bit corruption at 3 offsets */
    {
        size_t offs[3] = {10, 64, 100};
        for (int i=0;i<3;i++){
            uint8_t *mut = malloc(E);
            memcpy(mut, enc, E);
            mut[offs[i]%E] ^= 0x01;
            memset(dec,0,65536);
            int pre=0;
            size_t d = trydec(dec, 65536, mut, E, 0xE05, in, 65536, &pre);
            size_t good = 0;
            if (d==65536){ while(good<65536 && dec[good]==in[good]) good++; }
            printf("CORRUPT off=%zu got=%zu good_prefix=%zu\n", offs[i]%E, d, good);
            free(mut);
        }
    }

    /* 6. forged decoded_size on c01 shape: 00 01 00 00 00 41 ff */
    {
        uint8_t t[7] = {0x00,0x01,0x00,0x00,0x00,0x41,0xFF};
        uint8_t one[8]; uint8_t refA[1]={'A'};
        uint32_t vals[] = {0,1,2,7,0xFFFFFFFFu,0x80000001u};
        for (unsigned i=0;i<sizeof(vals)/sizeof(vals[0]);i++){
            t[1]=vals[i]&0xff; t[2]=(vals[i]>>8)&0xff;
            t[3]=(vals[i]>>16)&0xff; t[4]=(vals[i]>>24)&0xff;
            int pre=0;
            size_t d = trydec(one, 8, t, 7, 0xE05, refA, 1, &pre);
            printf("FORGED u32=0x%08x got=%zu\n", vals[i], d);
        }
    }

    /* 7. reserved footer bits + mode values on c05 run1k payload */
    {
        /* capture our own run1k payload */
        uint8_t *rin = malloc(1024); memset(rin,'A',1024);
        uint8_t *renc = malloc(1<<20);
        size_t re = compression_encode_buffer(renc, 1<<20, rin, 1024,
                        NULL, (compression_algorithm)0xE05);
        uint8_t *rdec = malloc(1024);
        printf("RESBASE enc=%zu fnv=%016llx\n", re,
               (unsigned long long)fnv(renc,re));
        /* footer at u16 @7 */
        size_t fo = (size_t)(renc[7]|(renc[8]<<8));
        /* flags high reserved bits */
        uint16_t orb[] = {0x1000,0x2000,0x4000,0x8000,0xF000};
        for (unsigned i=0;i<sizeof(orb)/sizeof(orb[0]);i++){
            uint8_t *mut = malloc(re); memcpy(mut, renc, re);
            uint16_t f = (uint16_t)(mut[fo]|(mut[fo+1]<<8));
            f |= orb[i]; mut[fo]=f&0xff; mut[fo+1]=f>>8;
            int pre=0;
            size_t d = trydec(rdec, 1024, mut, re, 0xE05, rin, 1024, &pre);
            printf("RESFLAG or=0x%04x got=%zu prefix_ok=%d\n", orb[i], d, pre);
            free(mut);
        }
        /* mode values 3..7 in each substream slot (bits 2:0,5:3,8:6,11:9) */
        for (int slot=0; slot<4; slot++){
            for (int mv=3; mv<=7; mv++){
                uint8_t *mut = malloc(re); memcpy(mut, renc, re);
                uint16_t f = (uint16_t)(mut[fo]|(mut[fo+1]<<8));
                f &= (uint16_t)~(7u<<(slot*3));
                f |= (uint16_t)((mv&7)<<(slot*3));
                mut[fo]=f&0xff; mut[fo+1]=f>>8;
                int pre=0;
                size_t d = trydec(rdec, 1024, mut, re, 0xE05, rin, 1024, &pre);
                printf("RESMODE slot=%d val=%d got=%zu\n", slot, mv, d);
                free(mut);
            }
        }
        /* header bit31 on compressed block */
        {
            uint8_t *mut = malloc(re); memcpy(mut, renc, re);
            mut[4] |= 0x80;
            int pre=0;
            size_t d = trydec(rdec, 1024, mut, re, 0xE05, rin, 1024, &pre);
            printf("RESBIT31 got=%zu\n", d);
            free(mut);
        }
        free(rin); free(renc); free(rdec);
    }

    /* 7b. same reserved tests on a HUFFMAN-mode block (c08 text payload) */
    {
        size_t hfo = (size_t)(enc[7]|(enc[8]<<8));
        uint16_t hf = (uint16_t)(enc[hfo]|(enc[hfo+1]<<8));
        printf("RESBASE2 enc=%zu fo=%zu flags=0x%04x\n", E, hfo, hf);
        uint16_t orb[] = {0x1000,0xF000};
        for (unsigned i=0;i<sizeof(orb)/sizeof(orb[0]);i++){
            uint8_t *mut = malloc(E); memcpy(mut, enc, E);
            uint16_t f = (uint16_t)(mut[hfo]|(mut[hfo+1]<<8));
            f |= orb[i]; mut[hfo]=f&0xff; mut[hfo+1]=f>>8;
            int pre=0;
            size_t d = trydec(dec, 65536, mut, E, 0xE05, in, 65536, &pre);
            printf("RES2FLAG or=0x%04x got=%zu prefix_ok=%d\n", orb[i], d, pre);
            free(mut);
        }
        for (int slot=0; slot<4; slot++){
            uint8_t *mut = malloc(E); memcpy(mut, enc, E);
            uint16_t f = (uint16_t)(mut[hfo]|(mut[hfo+1]<<8));
            f &= (uint16_t)~(7u<<(slot*3));
            f |= (uint16_t)(5u<<(slot*3));
            mut[hfo]=f&0xff; mut[hfo+1]=f>>8;
            int pre=0;
            size_t d = trydec(dec, 65536, mut, E, 0xE05, in, 65536, &pre);
            printf("RES2MODE slot=%d val=5 got=%zu\n", slot, d);
            free(mut);
        }
        /* zero token_count */
        {
            uint8_t *mut = malloc(E); memcpy(mut, enc, E);
            mut[hfo+2]=0; mut[hfo+3]=0;
            int pre=0;
            size_t d = trydec(dec, 65536, mut, E, 0xE05, in, 65536, &pre);
            printf("RES2TOK0 got=%zu\n", d);
            free(mut);
        }
    }

    /* 8. decode selector ignored? decode E05 payload under other selectors */
    {
        unsigned dsel[] = {0xE00,0xE01,0xE05,0xE09,0x100,0x000};
        for (unsigned i=0;i<sizeof(dsel)/sizeof(dsel[0]);i++){
            int pre=0;
            size_t d = trydec(dec, 65536, enc, E, dsel[i], in, 65536, &pre);
            printf("DECSEL sel=0x%x got=%zu prefix_ok=%d\n", dsel[i], d, pre);
        }
    }

    /* 9. wide selector sweep */
    {
        unsigned sels[] = {0x000,0x100,0x101,0x201,0x202,0x203,0x204,0x205,
            0x301,0x402,0x403,0x404,0x405,0x501,0x601,0x602,0x603,0x604,
            0x701,0x702,0x703,0xD00,0xD01,0xD05,0xD09,0xE00,0xE01,0xE05,
            0xE09,0xE10,0xE1F,0xF00,0xFFF,0x1000};
        uint8_t *senc = malloc(8192);
        for (unsigned i=0;i<sizeof(sels)/sizeof(sels[0]);i++){
            size_t es = compression_encode_scratch_buffer_size((compression_algorithm)sels[i]);
            size_t ds = compression_decode_scratch_buffer_size((compression_algorithm)sels[i]);
            size_t e = compression_encode_buffer(senc, 8192, in, 1024,
                            NULL, (compression_algorithm)sels[i]);
            printf("WIDE sel=0x%x enc_scratch=%zu dec_scratch=%zu enc1k=%zu\n",
                   sels[i], es, ds, e);
        }
        free(senc);
    }

    /* 10. empty-stream decode + zero-capacity */
    {
        uint8_t ff[1]={0xFF}; uint8_t z=0xAA;
        int pre=0;
        size_t d = trydec(&z, 1, ff, 1, 0xE05, in, 0, &pre);
        printf("EMPTY dec_ff_cap1 got=%zu\n", d);
        d = compression_decode_buffer(NULL, 0, enc, E, NULL, (compression_algorithm)0xE05);
        printf("EMPTY dec_nullcap0 got=%zu\n", d);
    }

    free(in); free(enc); free(dec);
    printf("DONE tag=%s\n", PROBE_TAG);
    return 0;
}
