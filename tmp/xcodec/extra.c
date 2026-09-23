/* extra.c — foreign headers, determinism, RUN/TEXT sweep */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define ALG5 ((compression_algorithm)0xE05)
static uint32_t xs(uint32_t*s){uint32_t x=*s;x^=x<<13;x^=x>>17;x^=x<<5;*s=x;return x;}
static uint32_t r32(const uint8_t*p){return p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);}
static void w32(uint8_t*p,uint32_t v){p[0]=v&0xff;p[1]=(v>>8)&0xff;p[2]=(v>>16)&0xff;p[3]=(v>>24)&0xff;}
static void gen_alpha(uint8_t*d,size_t n,int a,uint32_t s){uint32_t st=s;for(size_t i=0;i<n;i++){uint32_t v=xs(&st);d[i]=(a>=256)?(uint8_t)(v>>9):(uint8_t)((v>>7)%a);}}
static void gen_text(uint8_t*d,size_t n){static const char*s="The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs! ";size_t sl=strlen(s);for(size_t i=0;i<n;i++)d[i]=s[i%sl];}
int main(void){
    printf("# FOREIGN payload first bytes (why LZMESH rejects? tag must be 00/01/FF)\n");
    {
        size_t sn=4096;uint8_t*src=malloc(sn);gen_text(src,sn);
        compression_algorithm algs[]={(compression_algorithm)0x205,(compression_algorithm)0x801,(compression_algorithm)0x100,(compression_algorithm)0x306};
        const char*names[]={"ZLIB","LZFSE","LZ4","LZMA"};
        for(int i=0;i<4;i++){
            size_t cap=sn+100000;uint8_t*enc=malloc(cap);
            size_t en=compression_encode_buffer(enc,cap,src,sn,NULL,algs[i]);
            printf("FOREIGN %s sn=%zu en=%zu first8:",names[i],sn,en);
            for(size_t k=0;k<8&&k<en;k++)printf(" %02x",enc[k]);
            printf(" tag0=%02x valid_LZMESH_tag=%d\n",en?enc[0]:0xEE,(en&&(enc[0]==0||enc[0]==1||enc[0]==0xFF)));
            free(enc);
        }
        free(src);
    }
    printf("# DETERMINISM: same forged plus twice (ALPHA16-8K +1, MIXED-256K +1)\n");
    {
        /* ALPHA16-8K +1 */
        size_t sn=8192;uint8_t*src=malloc(sn);gen_alpha(src,sn,16,0x12345678u);
        size_t cap=sn+300000;uint8_t*enc=malloc(cap);size_t en=compression_encode_buffer(enc,cap,src,sn,NULL,ALG5);
        uint32_t t=r32(enc+1);
        for(int rep=0;rep<3;rep++){
            uint8_t*mut=malloc(en);memcpy(mut,enc,en);w32(mut+1,t+1);
            size_t dc=sn+4096;uint8_t*dec=malloc(dc);memset(dec,0xEE,dc);
            size_t dr=compression_decode_buffer(dec,dc,mut,en,NULL,ALG5);
            printf("DET ALPHA16-8K-plus1 rep%d ret=%zu extra=",rep,dr);
            if(dr>sn)for(size_t k=sn;k<dr;k++)printf("%02x%s",dec[k],(k+1==dr)?"":" ");
            else printf("(none)");
            printf(" tail8=");if(dr>=8)for(size_t k=dr-8;k<dr;k++)printf("%02x%s",dec[k],(k+1==dr)?"":" ");
            printf("\n");
            free(dec);free(mut);
        }
        free(src);free(enc);
    }
    {
        size_t sn=262144;uint8_t*src=malloc(sn);
        static const char*st_="The quick brown fox jumps over the lazy dog. Pack my box! ";size_t sl=strlen(st_);uint32_t s2=0x9e3779b9u;
        for(size_t i=0;i<sn;i++){size_t seg=(i/32768)%2;if(seg==0)src[i]=st_[i%sl];else src[i]=(uint8_t)(xs(&s2)>>9);}
        size_t cap=sn+300000;uint8_t*enc=malloc(cap);size_t en=compression_encode_buffer(enc,cap,src,sn,NULL,ALG5);
        uint32_t t=r32(enc+1);
        for(int rep=0;rep<3;rep++){
            uint8_t*mut=malloc(en);memcpy(mut,enc,en);w32(mut+1,t+1);
            size_t dc=sn+4096;uint8_t*dec=malloc(dc);memset(dec,0xEE,dc);
            size_t dr=compression_decode_buffer(dec,dc,mut,en,NULL,ALG5);
            printf("DET MIXED-256K-plus1 rep%d ret=%zu ncorr=",rep,dr);
            size_t nc=0;if(dr>0){size_t cm=dr<sn?dr:sn;while(nc<cm&&dec[nc]==src[nc])nc++;}
            printf("%zu extra=",nc);
            if(dr>sn)for(size_t k=sn;k<dr&&k<sn+8;k++)printf("%02x%s",dec[k]," ");
            else printf("(none)");
            printf("\n");
            free(dec);free(mut);
        }
        free(src);free(enc);
    }
    printf("# SWEEP RUN4K/TEXT4K/PERIOD4K narrow vs wide?\n");
    {
        long deltas[]={-10,-5,-3,-2,-1,1,2,3,5,10};
        struct{const char*n;int k;}cs[]={{"RUN4K",0},{"TEXT4K",1},{"PERIOD4K",2}};
        for(int ci=0;ci<3;ci++){
            size_t sn=4096;uint8_t*src=malloc(sn);
            if(cs[ci].k==0)memset(src,'A',sn);
            else if(cs[ci].k==1)gen_text(src,sn);
            else{static const uint8_t pat[16]={'A','B','c','d','1','2','3','4','!','@','#','$','x','Y','z','9'};for(size_t i=0;i<sn;i++)src[i]=pat[i%16];}
            size_t cap=sn+300000;uint8_t*enc=malloc(cap);size_t en=compression_encode_buffer(enc,cap,src,sn,NULL,ALG5);
            uint32_t t=r32(enc+1);
            uint16_t bo=enc[5]|(enc[6]<<8),fo=enc[7]|(enc[8]<<8);
            uint8_t*f=enc+fo;uint16_t fl=f[0]|(f[1]<<8),tc=f[2]|(f[3]<<8),lc=f[4]|(f[5]<<8),lic=f[6]|(f[7]<<8),dc=f[8]|(f[9]<<8);
            printf("SW-SETUP %s en=%zu ds0=%u flags=0x%04x tc=%u lc=%u lic=%u dc=%u\n",cs[ci].n,en,t,fl,tc,lc,lic,dc);
            for(int i=0;i<10;i++){
                long d=deltas[i];uint32_t fv=(uint32_t)((long)t+d);
                uint8_t*mut=malloc(en);memcpy(mut,enc,en);w32(mut+1,fv);
                size_t dc2=sn+4096+1024;uint8_t*dec=malloc(dc2);
                size_t dr=compression_decode_buffer(dec,dc2,mut,en,NULL,ALG5);
                printf("SW %s delta=%ld ret=%zu\n",cs[ci].n,d,dr);
                free(dec);free(mut);
            }
            free(src);free(enc);
        }
    }
    return 0;
}
