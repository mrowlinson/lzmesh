// GAP07B9 Apple cross-check harness. Own code. dlopen only, no link-time -lcompression.
// Usage: gap07b9_harness <celldir>  -- reads <celldir>/<CID>.bin, writes <celldir>/meas/<CID>.json
// Block walk per S2.8; token parse for all-RAW micro-blocks per S3.9/S3.10/S2.5.
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dirent.h>
#include <sys/stat.h>

typedef int compression_algorithm;
typedef size_t (*enc_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,compression_algorithm);
typedef size_t (*dec_fn)(uint8_t*,size_t,const uint8_t*,size_t,void*,compression_algorithm);

static uint16_t u16(const uint8_t*p){return (uint16_t)(p[0]|(p[1]<<8));}
static uint32_t u32(const uint8_t*p){return (uint32_t)(p[0]|(p[1]<<8)|(p[2]<<16)|(p[3]<<24));}

int main(int argc,char**argv){
    if(argc!=2){fprintf(stderr,"usage: %s <celldir>\n",argv[0]);return 2;}
    const char*cd=argv[1];
    void*h=dlopen("/usr/lib/libcompression.dylib",RTLD_NOW);
    if(!h){fprintf(stderr,"dlopen fail %s\n",dlerror());return 3;}
    enc_fn enc=(enc_fn)dlsym(h,"compression_encode_buffer");
    dec_fn dec=(dec_fn)dlsym(h,"compression_decode_buffer");
    if(!enc||!dec){fprintf(stderr,"dlsym fail\n");return 3;}
    char mp[1024]; snprintf(mp,sizeof mp,"%s/meas",cd); mkdir(mp,0755);
    // iterate CID.bin files
    const char*ids[]={"P01","P02","P03","P04","P05","P06","P07","P08","P09","P10","P11","P12","P13","P14","P15","P16",
      "V01","V02","V03","V04","V05","V06","V07","V08","V09","V10","V11","V12","V13","V14","V15","V16",
      "S01","S02","S03","S04","S05","S06","S07","S08","S09","S10","S11","S12","S13","S14","S15","S16",
      "C01","C02","C03","C04","C05","C06","C07","C08","C09","C10","C11","C12","C13","C14","C15","C16",
      "K01","K02","K03","K04","K05","K06","K07","K08","M01","M02","M03","M04",0};
    for(int ii=0;ids[ii];ii++){
        const char*C=ids[ii];
        char ip[1024]; snprintf(ip,sizeof ip,"%s/%s.bin",cd,C);
        FILE*f=fopen(ip,"rb"); if(!f){fprintf(stderr,"missing %s\n",ip);return 4;}
        fseek(f,0,SEEK_END); long nl=ftell(f); fseek(f,0,SEEK_SET);
        uint8_t*in=malloc(nl?nl:1); if(fread(in,1,nl,f)!=(size_t)nl){fclose(f);return 4;} fclose(f);
        size_t ecap=(size_t)nl+70000+1024; uint8_t*encb=malloc(ecap);
        size_t dcap=(size_t)nl+1024; uint8_t*decb=malloc(dcap?dcap:1);
        size_t e=enc(encb,ecap,in,nl,0,0xE05);
        size_t d=0; int mok=0;
        if(e>0){ d=dec(decb,dcap,encb,e,0,0xE05); mok=(d==(size_t)nl&&memcmp(in,decb,nl)==0); }
        // block walk
        char walk[4096]; walk[0]=0; size_t wl=0;
        size_t pos=0; int nb=0; int walkok=1; size_t dsum=0;
        // token parse for single compressed all-RAW micro block
        char tokbuf[2048]; tokbuf[0]=0;
        while(pos<e){
            uint8_t tag=encb[pos];
            if(tag==0xFF){ wl+=snprintf(walk+wl,sizeof(walk)-wl,"END@%zu ",pos); dsum+=0; pos++; break;}
            else if(tag==0x00){ if(pos+5>e){walkok=0;break;} uint32_t ds=u32(encb+pos+1);
                wl+=snprintf(walk+wl,sizeof(walk)-wl,"R%u ",ds); dsum+=ds; pos+=5+ds; nb++; }
            else if(tag==0x01){ if(pos+9>e){walkok=0;break;} uint32_t ds=u32(encb+pos+1);
                uint16_t bo=u16(encb+pos+5), fo=u16(encb+pos+7);
                wl+=snprintf(walk+wl,sizeof(walk)-wl,"C%u[bo%u,fo%u] ",ds,bo,fo); dsum+=ds;
                // try token parse if single-block candidate (defer: parse if nb==0 and ds==(uint32_t)nl)
                if(nb==0 && ds==(uint32_t)nl){
                    // footer at pos+fo
                    if(pos+fo+10<=e){
                        uint16_t fl=u16(encb+pos+fo), tc=u16(encb+pos+fo+2), lc=u16(encb+pos+fo+4),
                                 lic=u16(encb+pos+fo+6), dc=u16(encb+pos+fo+8);
                        int m0=(fl>>0)&7,m1=(fl>>3)&7,m2=(fl>>6)&7,m3=(fl>>9)&7;
                        size_t tbl=snprintf(tokbuf,sizeof tokbuf,"fl=%04x tc=%u lc=%u lic=%u dc=%u m=%d%d%d%d ",
                            fl,tc,lc,lic,dc,m0,m1,m2,m3);
                        // dist-symbol readout: byte-region cursor in substream order
                        {
                            size_t pay[4]; int md[4]={m0,m1,m2,m3}; unsigned cc[4]={lic,tc,lc,dc};
                            for(int k=0;k<4;k++) pay[k]= md[k]==0?cc[k]:(md[k]==1?1:0);
                            size_t dcurs=pos+9+pay[0]+pay[1]+pay[2];
                            if((md[3]==0&&dcurs+dc<=pos+bo)||(md[3]==1&&dcurs+1<=pos+bo)){
                                unsigned nd = md[3]==1?1:dc; if(nd>40) nd=40;
                                tbl+=snprintf(tokbuf+tbl,sizeof(tokbuf)-tbl,"dsym=[");
                                for(unsigned q=0;q<nd;q++){ unsigned s=encb[dcurs+q];
                                    tbl+=snprintf(tokbuf+tbl,sizeof(tokbuf)-tbl,"%02x(sb%u)%s",s,s>>3,q+1<nd?",":""); }
                                tbl+=snprintf(tokbuf+tbl,sizeof(tokbuf)-tbl,"] ");
                            } else tbl+=snprintf(tokbuf+tbl,sizeof(tokbuf)-tbl,"dsym=NA ");
                        }
                        if(m1==0&&m2==0&&tc<=64){
                            // byte region cursor (mode-aware payloads)
                            size_t cur=pos+9;
                            cur+=(m0==0?lic:(m0==1?1:0));
                            // tokens RAW
                            size_t tstart=cur; cur+=tc;
                            size_t lstart=cur; cur+=lc;
                            // distances RAW: symbol bytes only (suffix pass needs lanes; skip if dc==0 or sb==0)
                            size_t dstart=cur; (void)dstart;
                            if(cur<=pos+bo){
                                // empty bitstream: suffix must be empty => all sb==0 required for full parse
                                tbl+=snprintf(tokbuf+tbl,sizeof(tokbuf)-tbl,"toks=[");
                                size_t lcur=lstart;
                                for(unsigned ti=0;ti<tc;ti++){
                                    uint8_t t=encb[tstart+ti];
                                    int ls=(t>>6)&3, nd=(t>>5)&1;
                                    int ri=0,lm=0,lim=7;
                                    if(nd){lim=31; lm=t&31;} else {ri=(t>>3)&3; lm=t&7;}
                                    int lit=ls, mc=lm;
                                    if(ls==3){ if(lcur>=lstart+lc){tbl+=snprintf(tokbuf+tbl,sizeof(tokbuf)-tbl,"!LC ");break;}
                                        unsigned ex=encb[lcur++]; if(ex==255){ if(lcur+4>lstart+lc){tbl+=snprintf(tokbuf+tbl,sizeof(tokbuf)-tbl,"!LC4 ");break;} ex=u32(encb+lcur); lcur+=4;} lit=3+ex; }
                                    if(lm==lim){ if(lcur>=lstart+lc){tbl+=snprintf(tokbuf+tbl,sizeof(tokbuf)-tbl,"!LC ");break;}
                                        unsigned ex=encb[lcur++]; if(ex==255){ if(lcur+4>lstart+lc){tbl+=snprintf(tokbuf+tbl,sizeof(tokbuf)-tbl,"!LC4 ");break;} ex=u32(encb+lcur); lcur+=4;} mc=lim+ex; }
                                    tbl+=snprintf(tokbuf+tbl,sizeof(tokbuf)-tbl,"(lit%d,mlen%d,%s%d)",lit,mc+2,nd?"new":"rep",nd?-1:ri);
                                }
                                tbl+=snprintf(tokbuf+tbl,sizeof(tokbuf)-tbl,"lend=%d]",(int)(lcur-(lstart+lc)));
                            }
                        }
                    }
                }
                pos+=fo+10; nb++; }
            else {walkok=0; wl+=snprintf(walk+wl,sizeof(walk)-wl,"BADTAG%02x@%zu ",tag,pos); break;}
            if(nb>200){walkok=0;break;}
        }
        int exact=(walkok&&pos==e&&dsum==(size_t)nl);
        char op[1024]; snprintf(op,sizeof op,"%s/meas/%s.json",cd,C);
        FILE*o=fopen(op,"w");
        fprintf(o,"{\"cid\":\"%s\",\"n\":%ld,\"enc\":%zu,\"dec\":%zu,\"mok\":%d,\"nblocks\":%d,\"walkok\":%d,\"exact\":%d,\"walk\":\"%s\",\"tok\":\"%s\"}\n",
            C,nl,e,d,mok,nb,walkok,exact,walk,tokbuf);
        fclose(o);
        printf("%s n=%ld enc=%zu dec=%zu mok=%d nb=%d exact=%d %s %s\n",C,nl,e,d,mok,nb,exact,walk,tokbuf);
        free(in); free(encb); free(decb);
    }
    dlclose(h);
    return 0;
}
