#!/usr/bin/env python3
"""Own framing+footer walk (from 02 S2 within allowed lines). No other LZMESH reads."""
import sys, struct

def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)

MODE={0:"RAW",1:"REPEAT",2:"HUFFMAN"}

def parse(path, verbose=True):
    b=open(path,"rb").read()
    n=len(b)
    out=[]
    pos=0
    blk=0
    total_dec=0
    ok=True
    err=""
    while True:
        if pos>=n:
            ok=False; err=f"pos {pos} >= n {n} without END"; break
        tag=b[pos]
        if tag==0xFF:
            out.append((blk,"END",pos,1,None))
            if verbose: print(f"blk{blk} END @ {pos}")
            pos+=1
            break
        elif tag==0x00:
            if pos+5>n:
                ok=False; err="trunc raw hdr"; break
            ds=u32(b,pos+1)
            tot=5+ds
            if verbose: print(f"blk{blk} RAW @ {pos} dec={ds} tot={tot}")
            out.append((blk,"RAW",pos,tot,{"decoded_size":ds}))
            total_dec+=ds
            pos+=tot
            blk+=1
        elif tag==0x01:
            if pos+9>n:
                ok=False; err="trunc comp hdr"; break
            ds=u32(b,pos+1)
            bo=u16(b,pos+5); fo=u16(b,pos+7)
            tot=fo+10
            # constraints C1..C7
            rem=n-pos
            c=[rem>=9, ds!=0, ds<=0x7fffffff, bo>=9, bo<=fo, fo<ds, fo+10<rem]
            fbase=pos+fo
            fl=tkn=lnc=litc=disc=None
            modes=None
            bs_reg=0; br_sz=0
            if fbase+10<=n:
                fl=u16(b,fbase+0); tkn=u16(b,fbase+2); lnc=u16(b,fbase+4); litc=u16(b,fbase+6); disc=u16(b,fbase+8)
                modes=((fl>>0)&7,(fl>>3)&7,(fl>>6)&7,(fl>>9)&7, (fl>>12)&15)
            br_sz=bo-9
            bs_reg=fo-bo
            # byte-region consumption prediction (RAW count bytes, REPEAT 1 byte if count>0 else 0)
            # order: literals,tokens,lengths,distances; counts litc,tkn,lnc,disc; modes modes[0..3]
            pred=None
            if modes is not None:
                counts=[litc,tkn,lnc,disc]
                pred=0
                for i in range(4):
                    m=modes[i]; c_=counts[i]
                    if m==0: pred+=c_
                    elif m==1: pred+=(1 if c_>0 else 0)
                    elif m==2: pass
                    else: pred=None; break
            # index_bits parse if bitstream nonempty
            ib=None; idx_sz=None; pay_sz=None; lane_lens=None
            if bs_reg>0:
                last=b[pos+fo-1]
                ib=last>>3
                if ib>=1 and ib<=23:
                    import math
                    idx_sz=max(4,(7*ib+12)//8)
                    if idx_sz<bs_reg:
                        pay_sz=bs_reg-idx_sz
                        # read 7 fields
                        lane_lens=[]
                        base=pos+bo+pay_sz
                        # need 4 bytes available for each field load within region? check
                        for i in range(7):
                            bit=i*ib
                            byte=bit//8; sh=bit%8
                            # load u32le at base+byte (must be within region+? use file bounds)
                            if base+byte+4<=pos+fo+10:  # allow footer overlap? spec says load must have 4 bytes; we just try
                                v=u32(b,base+byte) if base+byte+4<=n else None
                                if v is not None:
                                    lane_lens.append((v>>sh)&((1<<ib)-1) if ib<32 else 0)
                                else: lane_lens.append(None)
                            else:
                                lane_lens.append(None)
                    else:
                        idx_sz=None
            if verbose:
                print(f"blk{blk} COMP @ {pos} dec={ds} bo={bo} fo={fo} tot={tot} rem={rem} C={''.join('1' if x else '0' for x in c)}")
                print(f"  footer @ {fbase}: flags=0x{fl:04x} tkn={tkn} lnc={lnc} litc={litc} disc={disc}" if fl is not None else "  footer TRUNC")
                if modes is not None:
                    mnames=[MODE.get(m,f"R{m}") for m in modes[:4]]
                    print(f"  modes lit={mnames[0]}({modes[0]}) tok={mnames[1]}({modes[1]}) len={mnames[2]}({modes[2]}) dist={mnames[3]}({modes[3]}) res={modes[4]:x}")
                    print(f"  byte_region={br_sz} pred_consume={pred} bitstream_region={bs_reg} ib={ib} idx_sz={idx_sz} pay_sz={pay_sz} lanes={lane_lens}")
                    # count constraints
                    c8=tkn!=0; c9=tkn<=ds; c10=lnc<=ds; c11=litc<=ds; c12=disc<=tkn
                    print(f"  C8-12={int(c8)}{int(c9)}{int(c10)}{int(c11)}{int(c12)}")
            out.append((blk,"COMP",pos,tot,{"decoded_size":ds,"bo":bo,"fo":fo,"flags":fl,"tkn":tkn,"lnc":lnc,"litc":litc,"disc":disc,"modes":modes,"br":br_sz,"pred":pred,"bs":bs_reg,"ib":ib,"idx":idx_sz,"pay":pay_sz,"lanes":lane_lens,"C":c}))
            total_dec+=ds
            pos+=tot
            blk+=1
            if blk>100000:
                ok=False; err="too many blocks"; break
        else:
            ok=False; err=f"bad tag 0x{tag:02x} @ {pos}"; break
    trail=n-pos
    if verbose:
        print(f"walk: blocks={blk} total_dec={total_dec} endpos={pos} n={n} trail={trail} ok={ok} {err}")
    return {"blocks":out,"total_dec":total_dec,"n":n,"endpos":pos,"trail":trail,"ok":ok and trail==0 and (pos>0 and b[pos-1]==0xFF),"err":err,"bytes":b}

if __name__=="__main__":
    r=parse(sys.argv[1])
    print("WALK_OK" if r["ok"] else "WALK_FAIL")
