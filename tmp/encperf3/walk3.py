#!/usr/bin/env python3
"""walk3.py — own container walk (S2 grammar from allowed spec window).
usage: walk3.py <enc.bin>  -> block table on stdout
"""
import sys, struct

def u16le(b, o): return b[o] | (b[o+1] << 8)
def u32le(b, o): return b[o] | (b[o+1]<<8) | (b[o+2]<<16) | (b[o+3]<<24)

MODES = {0:"RAW",1:"REPEAT",2:"HUFFMAN"}

def walk(path):
    b = open(path,'rb').read()
    n = len(b)
    pos = 0
    bi = 0
    out = []
    total_ds = 0
    while True:
        if pos >= n:
            out.append(f"TRUNC pos={pos} n={n}")
            break
        tag = b[pos]
        if tag == 0xFF:
            out.append(f"END pos={pos} n={n} trailing={n-1-pos} total_ds={total_ds}")
            break
        elif tag == 0x00:
            if pos+5 > n: out.append(f"RAW trunc hdr"); break
            ds = u32le(b,pos+1)
            total_ds += ds
            out.append(f"blk{bi} RAW pos={pos} ds={ds} bl={5+ds}")
            pos += 5+ds; bi+=1
        elif tag == 0x01:
            if pos+9 > n: out.append("COMP trunc hdr"); break
            ds = u32le(b,pos+1); bo = u16le(b,pos+5); fo = u16le(b,pos+7)
            bl = fo+10
            total_ds += ds
            fpos = pos+fo
            fl = tc = lc = lic = dc = -1
            modes = "?"
            if fpos+10 <= n:
                fl = u16le(b,fpos); tc = u16le(b,fpos+2); lc = u16le(b,fpos+4)
                lic = u16le(b,fpos+6); dc = u16le(b,fpos+8)
                ml = fl & 7; mt=(fl>>3)&7; mlen=(fl>>6)&7; md=(fl>>9)&7; res=(fl>>12)&15
                modes = f"{MODES.get(ml,'?')}/{MODES.get(mt,'?')}/{MODES.get(mlen,'?')}/{MODES.get(md,'?')} res={res}"
            else:
                modes = "FOOT_TRUNC"
            out.append(f"blk{bi} COMP pos={pos} ds={ds} bl={bl} bo={bo} fo={fo} f=0x{fl:04x} {modes} tok={tc} len={lc} lit={lic} dis={dc} breg={bo-9} Breg={fo-bo if fo>=bo else -1}")
            pos += bl; bi+=1
        else:
            out.append(f"BADTAG 0x{tag:02x} pos={pos}")
            break
        if bi > 5000:
            out.append("TOO MANY"); break
    return "\n".join(out)

if __name__ == "__main__":
    print(walk(sys.argv[1]))
