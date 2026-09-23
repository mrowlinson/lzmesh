#!/usr/bin/env python3
# tokdump.py — token-level dump for RAW/REPEAT-only COMP blocks. footer counts + R/L per token.
# usage: python3 tokdump.py file.lz
import sys, struct
def u32(b,o): return struct.unpack_from('<I',b,o)[0]
def u16(b,o): return struct.unpack_from('<H',b,o)[0]
def decode_len(short, esc, cur, lb):
    if short!=esc: return short,cur
    extra=lb[cur]; cur+=1
    if extra==255:
        extra=u32(bytes(lb[cur:cur+4]),0); cur+=4
    return esc+extra,cur
for path in sys.argv[1:]:
    s=open(path,'rb').read()
    print(f"== {path} len={len(s)}")
    pos=0; bi=0; gpos=0
    while True:
        tag=s[pos]
        if tag==0xFF:
            print(f"  [{bi}] END gpos={gpos}"); break
        elif tag==0x00:
            ds=u32(s,pos+1); print(f"  [{bi}] RAW ds={ds}"); gpos+=ds; pos+=5+ds; bi+=1
        elif tag==0x01:
            ds=u32(s,pos+1); bo=u16(s,pos+5); fo=u16(s,pos+7)
            fb=pos+fo; flags=u16(s,fb); tc=u16(s,fb+2); lc=u16(s,fb+4); litc=u16(s,fb+6); dc=u16(s,fb+8)
            m=[flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
            print(f"  [{bi}] COMP ds={ds} bo={bo} fo={fo} flags={flags:#06x} m={m} tc={tc} lc={lc} litc={litc} dc={dc} first={1 if gpos==0 else 0}")
            if any(x==2 for x in m):
                print(f"    HUFFMAN present — footer-only (no lane decode)")
            else:
                # parse byte_region cursor order lit,tok,len,dist-sym
                cur=[pos+9]
                def take(n, what):
                    b=list(s[cur[0]:cur[0]+n]); cur[0]+=n; return b
                # lit
                if litc==0: lit=[]
                elif m[0]==0: lit=take(litc,'lit')
                elif m[0]==1: v=take(1,'lit1'); lit=[v[0]]*litc
                else: lit=None
                if tc==0: tok=[]
                elif m[1]==0: tok=take(tc,'tok')
                elif m[1]==1: v=take(1,'tok1'); tok=[v[0]]*tc
                else: tok=None
                if lc==0: lb=[]
                elif m[2]==0: lb=take(lc,'len')
                elif m[2]==1: v=take(1,'len1'); lb=[v[0]]*lc
                else: lb=None
                # dist symbols (suffix bits live in lanes; symbols here)
                if dc==0: pass
                elif m[3]==0: take(dc,'dsym')
                elif m[3]==1: take(1,'dsym1')
                print(f"    byte_region consumed={cur[0]-(pos+9)} expect={bo-9} {'OK' if cur[0]==pos+bo else 'MISMATCH'}")
                # decode R/L per token
                lcur=0; totR=0; totL=0
                for i,t in enumerate(tok):
                    lit_short=(t>>6)&3; new=(t>>5)&1
                    if new: llen=t&31; llim=31; rep=None
                    else: rep=(t>>3)&3; llen=t&7; llim=7
                    R, lcur = decode_len(lit_short,3,lcur,lb)
                    mc, lcur = decode_len(llen,llim,lcur,lb)
                    L=mc+2
                    totR+=R; totL+=L
                    print(f"    tok{i}={t:#04x} lit_short={lit_short} new={new} rep={rep} len_short={llen} R={R} L={L}")
                exp = totR+totL+(1 if gpos==0 else 0)
                # litc check: first block litc=1+totR? else litc=totR?
                explit = totR+(1 if gpos==0 else 0)
                print(f"    sumR={totR} sumL={totL} ds_calc={exp} ds={ds} {'OK' if exp==ds else 'MISMATCH'} litc_calc={explit} litc={litc} {'OK' if explit==litc else 'MISMATCH'} lcur={lcur}/{len(lb)} {'OK' if lcur==len(lb) else 'MISMATCH'}")
            gpos+=ds; pos+=fo+10; bi+=1
