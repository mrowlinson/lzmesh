#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
static uint32_t rd32le(uint8_t *p){ return (uint32_t)p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24); }
static uint16_t rd16le(uint8_t *p){ return (uint16_t)p[0]|((uint16_t)p[1]<<8); }
static void wr32le(uint8_t *p, uint32_t v){ p[0]=v&0xff; p[1]=(v>>8)&0xff; p[2]=(v>>16)&0xff; p[3]=(v>>24)&0xff; }
static void wr16le(uint8_t *p, uint16_t v){ p[0]=v&0xff; p[1]=(v>>8)&0xff; }
static size_t encb(uint8_t *d,size_t dc,uint8_t *s,size_t sc,int sel){ return compression_encode_buffer(d,dc,s,sc,NULL,(compression_algorithm)sel); }
static size_t decb(uint8_t *d,size_t dc,uint8_t *s,size_t sc,int sel){ return compression_decode_buffer(d,dc,s,sc,NULL,(compression_algorithm)sel); }
static void hex(uint8_t *b,size_t n){ for(size_t i=0;i<n;i++) printf("%02x%s",b[i],i+1<n?" ":""); printf("\n"); }

int main(int argc,char**argv){
    int tid=argc>1?atoi(argv[1]):0;
    // tid 20: C21 insertion 0x00 on A50B50 + buffer inspection
    if(tid==20){
        size_t n=100; uint8_t *in=malloc(n); memset(in,'A',50); memset(in+50,'B',50);
        size_t cap=n+8192; uint8_t *enc=malloc(cap); size_t e=encb(enc,cap,in,n,0xE05);
        printf("BASE A50B50 e=%zu: ",e); hex(enc,e);
        uint32_t ds=rd32le(enc+1); uint16_t bso=rd16le(enc+5), fo=rd16le(enc+7);
        uint8_t *f=enc+fo; printf(" ds=%u bso=%u fo=%u fl=0x%04x tc=%u lc=%u litc=%u dc=%u\n",
            ds,bso,fo,rd16le(f),rd16le(f+2),rd16le(f+4),rd16le(f+6),rd16le(f+8));
        // baseline decode
        { uint8_t *d=malloc(1000); memset(d,0xCC,1000); size_t r=decb(d,1000,enc,e,0xE05);
          printf("base cap1000 -> %zu match=%d\n",r,r==n&&memcmp(d,in,n)==0); free(d); }
        // insertion: new enc len e+1
        // layout: [0..8] hdr, [9..9+5] old byte_region (5), footer 10, END 1
        // new byte_region: lit2 tok2 + 00 + len1 = 6 bytes
        size_t ne=e+1; uint8_t *neenc=malloc(ne);
        memcpy(neenc,enc,9); // hdr
        // byte_region: copy lit2+tok2 (4 bytes), insert 00, copy len1 (1 byte)
        memcpy(neenc+9, enc+9, 4);
        neenc[9+4]=0x00;
        memcpy(neenc+9+5, enc+9+4, 1);
        // footer: copy 10 bytes, tc 2->3
        memcpy(neenc+9+6, enc+fo, 10);
        wr16le(neenc+9+6+2, 3);
        // END
        neenc[9+6+10]=0xFF;
        // hdr bso/fo +1
        wr16le(neenc+5, bso+1); wr16le(neenc+7, fo+1);
        printf("FORGED (insert 00, tc2->3) ne=%zu: ",ne); hex(neenc,ne);
        { uint8_t *ff=neenc+fo+1; printf(" forged ds=%u bso=%u fo=%u tc=%u lc=%u litc=%u\n",
            rd32le(neenc+1),rd16le(neenc+5),rd16le(neenc+7),rd16le(ff+2),rd16le(ff+4),rd16le(ff+6)); }
        // decode with guard
        for(int trial=0;trial<3;trial++){
            size_t dc=trial==0?1000:(trial==1?100:50);
            uint8_t *d=malloc(1000); memset(d,0xCC,1000);
            size_t r=decb(d,dc,neenc,ne,0xE05);
            printf("forged cap%zu -> ret=%zu dec[0]=%02x dec[49]=%02x dec[50]=%02x dec[99]=%02x dec[100]=%02x dec[101]=%02x dec[102]=%02x\n",
                dc,r,dc>0?d[0]:0,dc>49?d[49]:0,dc>50?d[50]:0,dc>99?d[99]:0,d[100],d[101],d[102]);
            // prefix check
            if(r>0&&r<=n){ int ok=memcmp(d,in,r==n?n:r)==0; printf("  prefix_match=%d (r=%zu)\n",ok,r); }
            free(d);
        }
        free(in); free(enc); free(neenc); return 0;
    }
    // tid 21: leftover +1 with truncated cap (should skip C18-21 per spec)
    if(tid==21){
        // A100 base
        size_t n=100; uint8_t *in=malloc(n); memset(in,'A',n);
        size_t cap=n+8192; uint8_t *enc=malloc(cap); size_t e=encb(enc,cap,in,n,0xE05);
        uint16_t fo=rd16le(enc+7);
        printf("BASE A100 e=%zu\n",e);
        // litc+1, lc+1, tc+1 each with cap50 (truncated) and cap1000 (not)
        struct { const char *nm; int foff; int delta; } fs[]={
            {"litc+1",6,1},{"lc+1",4,1},{"tc+1",2,1},{NULL,0,0}};
        for(int i=0;fs[i].nm;i++){
            uint8_t *fe=malloc(e); memcpy(fe,enc,e);
            wr16le(fe+fo+fs[i].foff, rd16le(fe+fo+fs[i].foff)+fs[i].delta);
            for(int t=0;t<2;t++){
                size_t dc=t==0?50:1000;
                uint8_t *d=malloc(1000); memset(d,0xCC,1000);
                size_t r=decb(d,dc,fe,e,0xE05);
                int pre=(r>0&&r<=n)?(memcmp(d,in,r)==0):0;
                printf("%s cap%zu -> ret=%zu prefix=%d\n",fs[i].nm,dc,r,pre);
                free(d);
            }
            free(fe);
        }
        // ds+1 with truncated cap (cap100 < ds101)
        { uint8_t *fe=malloc(e); memcpy(fe,enc,e); wr32le(fe+1,101);
          for(int t=0;t<3;t++){ size_t dc=t==0?50:(t==1?100:1000);
            uint8_t *d=malloc(1100); memset(d,0xCC,1100); size_t r=decb(d,dc,fe,e,0xE05);
            int pre=(r>0&&r<=n)?(memcmp(d,in,r)==0):0;
            printf("ds101 cap%zu -> ret=%zu prefix=%d\n",dc,r,pre); free(d); }
          free(fe); }
        free(in); free(enc); return 0;
    }
    // tid 22: AB10k dc+1 with truncated cap + ds-1 details
    if(tid==22){
        size_t n=10000; uint8_t *in=malloc(n); for(size_t i=0;i<n;i++) in[i]="AB"[i%2];
        size_t cap=n+8192; uint8_t *enc=malloc(cap); size_t e=encb(enc,cap,in,n,0xE05);
        uint16_t fo=rd16le(enc+7);
        printf("BASE AB10k e=%zu\n",e);
        uint8_t *fe=malloc(e); memcpy(fe,enc,e); wr16le(fe+fo+8,2);
        for(int t=0;t<3;t++){ size_t dc=t==0?5000:(t==1?9999:20000);
            uint8_t *d=malloc(20000); memset(d,0xCC,20000); size_t r=decb(d,dc,fe,e,0xE05);
            int pre=(r>0&&r<=n)?(memcmp(d,in,r)==0):0;
            printf("dc+1 cap%zu -> ret=%zu prefix=%d\n",dc,r,pre); free(d); }
        free(fe);
        // ds-1 content check
        { uint8_t *fd=malloc(e); memcpy(fd,enc,e); wr32le(fd+1,9999);
          uint8_t *d=malloc(20000); memset(d,0xCC,20000); size_t r=decb(d,20000,fd,e,0xE05);
          printf("ds9999 cap20000 -> ret=%zu prefix9999=%d d[9999]=%02x (expect CC if clamped)\n",
            r, (r==9999&&memcmp(d,in,9999)==0), d[9999]);
          free(d); free(fd); }
        free(in); free(enc); return 0;
    }
    printf("unknown\n"); return 1;
}
