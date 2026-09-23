#!/usr/bin/env python3
# sumcheck.py — per-block cost-sum vs doubling budget. evidence for split rule.
import glob, struct
def u32(b,o): return struct.unpack_from('<I',b,o)[0]
def u16(b,o): return struct.unpack_from('<H',b,o)[0]
def r32(x): return 0 if x==0 else (x+31)&~31
BUD=[16384,32768,62448]
for path in sorted(glob.glob("*.lz")):
    if path.startswith("lv") or path.startswith("det") or path.startswith("t1"): continue
    s=open(path,'rb').read()
    pos=0; bi=0; out=[]
    # first pass: count blocks
    nblocks=0; p=0
    while True:
        t=s[p]
        if t==0xFF: break
        elif t==0x00: p+=5+u32(s,p+1); nblocks+=1
        elif t==0x01: p+=u16(s,p+7)+10; nblocks+=1
        else: break
    while True:
        tag=s[pos]
        if tag==0xFF: break
        bud=BUD[bi] if bi<2 else BUD[2]
        final = (bi==nblocks-1)
        if tag==0x00:
            ds=u32(s,pos+1)
            out.append(f"b{bi} RAW ds={ds} bud={bud} final={int(final)}")
            pos+=5+ds
        elif tag==0x01:
            ds=u32(s,pos+1); fo=u16(s,pos+7); fb=pos+fo
            tc=u16(s,fb+2); lc=u16(s,fb+4); litc=u16(s,fb+6); dc=u16(s,fb+8)
            sm=tc+lc+litc+5*dc
            tot=r32(4*dc)+r32(dc)+r32(lc)+r32(litc)+r32(tc)+2576
            out.append(f"b{bi} COMP ds={ds} tc={tc} lc={lc} litc={litc} dc={dc} sum={sm} bud={bud} over={sm-bud} tot={tot} final={int(final)}")
            pos+=fo+10
        bi+=1
    print(f"== {path} nblocks={nblocks}")
    for l in out: print("   "+l)
