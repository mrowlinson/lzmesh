#!/usr/bin/env python3
# walk.py — own block parser, S2.8 walk + footer counts + sum/over/tot
import struct, sys
def r32(x):
    return 0 if x==0 else ((x+31)//32)*32
def parse(lzpath):
    b=open(lzpath,'rb').read()
    n=len(b); pos=0; bi=0; blocks=[]
    tot_dec=0
    while True:
        if pos>=n: return {"ok":False,"err":"ran out, no END","blocks":blocks}
        tag=b[pos]
        if tag==0xFF:
            trail=n-(pos+1)
            return {"ok":trail==0,"blocks":blocks,"sum_dec":tot_dec,"end_pos":pos,"trail":trail,"enc_len":n}
        elif tag==0x00:
            if pos+5>n: return {"ok":False,"err":"raw hdr trunc","blocks":blocks}
            ds=struct.unpack_from('<I',b,pos+1)[0]
            tot_dec+=ds
            blocks.append({"i":bi,"type":"RAW","ds":ds,"off":pos,"len":5+ds})
            pos+=5+ds; bi+=1
        elif tag==0x01:
            if pos+9>n: return {"ok":False,"err":"comp hdr trunc","blocks":blocks}
            ds=struct.unpack_from('<I',b,pos+1)[0]
            bo=struct.unpack_from('<H',b,pos+5)[0]
            fo=struct.unpack_from('<H',b,pos+7)[0]
            blen=fo+10
            if pos+blen>n: return {"ok":False,"err":"comp block overrun","blocks":blocks}
            fbase=pos+fo
            flags,tc,lc,litc,dc=struct.unpack_from('<HHHHH',b,fbase)
            s=tc+lc+litc+5*dc
            B=16384 if bi==0 else (32768 if bi==1 else 62448)
            over=s-B
            tot=r32(tc)+r32(lc)+r32(litc)+r32(dc)+r32(4*dc)+2576
            tot_dec+=ds
            blocks.append({"i":bi,"type":"COMP","ds":ds,"off":pos,"len":blen,"bo":bo,"fo":fo,
                           "flags":flags,"tc":tc,"lc":lc,"litc":litc,"dc":dc,"sum":s,"B":B,"over":over,"tot":tot})
            pos+=blen; bi+=1
        else:
            return {"ok":False,"err":f"bad tag {tag:#x} at {pos}","blocks":blocks}
if __name__=="__main__":
    import json
    r=parse(sys.argv[1])
    print(json.dumps(r,indent=1))
    # human lines
    for bl in r.get("blocks",[]):
        if bl["type"]=="COMP":
            print(f"b{bl['i']} COMP ds={bl['ds']} tc={bl['tc']} lc={bl['lc']} litc={bl['litc']} dc={bl['dc']} sum={bl['sum']} B={bl['B']} over={bl['over']:+d} tot={bl['tot']} flags={bl['flags']:#06x}")
        else:
            print(f"b{bl['i']} RAW ds={bl['ds']}")
    print(f"walk ok={r.get('ok')} sum_dec={r.get('sum_dec')} trail={r.get('trail')} enc={r.get('enc_len')}")
