#!/usr/bin/env python3
"""walk.py — own framing + lane-index walk (from allowed Part A S2/S3.3).
Usage: walk.py <encfile>
Prints block list, footer, lane geometry. No LZMESH-repo reads.
"""
import struct, sys, os

def u16(b, o): return b[o] | (b[o+1] << 8)
def u32(b, o): return b[o] | (b[o+1]<<8) | (b[o+2]<<16) | (b[o+3]<<24)

def walk(path):
    b = open(path,'rb').read()
    print(f"file={path} size={len(b)}")
    pos = 0
    bi = 0
    while True:
        if pos >= len(b):
            print("TRUNC: ran out before END");
            return
        tag = b[pos]
        if tag == 0xFF:
            print(f"END at {pos} trailing={len(b)-pos-1}")
            return
        elif tag == 0x00:
            if pos+5 > len(b): print("TRUNC raw hdr"); return
            ds = u32(b,pos+1)
            print(f"blk{bi}: RAW pos={pos} decoded_size={ds} total={5+ds}")
            pos += 5+ds
        elif tag == 0x01:
            if pos+9 > len(b): print("TRUNC comp hdr"); return
            ds = u32(b,pos+1)
            bo = u16(b,pos+5)
            fo = u16(b,pos+7)
            total = fo+10
            print(f"blk{bi}: COMP pos={pos} decoded_size={ds} bitstream_off={bo} footer_off={fo} total={total}")
            # constraints C1..C7
            rem = len(b)-pos
            c = {
                'C1(rem>=9)': rem>=9,
                'C2(ds!=0)': ds!=0,
                'C4(bo>=9)': bo>=9,
                'C5(bo<=fo)': bo<=fo,
                'C6(fo<ds)': fo<ds,
                'C7(fo+10<rem)': fo+10<rem,
            }
            for k,v in c.items():
                if not v: print(f"  FAIL {k}")
            if pos+fo+10 > len(b):
                print("  TRUNC footer"); return
            flags = u16(b,pos+fo)
            tc = u16(b,pos+fo+2); lc = u16(b,pos+fo+4)
            litc = u16(b,pos+fo+6); dc = u16(b,pos+fo+8)
            ml = flags & 7; mt=(flags>>3)&7; mlen=(flags>>6)&7; md=(flags>>9)&7; res=(flags>>12)&0xF
            mn={0:'RAW',1:'REPEAT',2:'HUFF'}
            print(f"  footer flags=0x{flags:04x} ml={mn.get(ml,str(ml))} mt={mn.get(mt,str(mt))} mlen={mn.get(mlen,str(mlen))} md={mn.get(md,str(md))} res={res} tc={tc} lc={lc} litc={litc} dc={dc}")
            print(f"  byte_region[{9}..{bo}) len={bo-9} bitstream[{bo}..{fo}) len={fo-bo}")
            rs = fo-bo
            if rs > 0:
                last = b[pos+fo-1]
                ib = last >> 3
                isize = max(4,(7*ib+12)//8)
                ps = rs - isize
                print(f"  laneidx last=0x{last:02x} index_bits={ib} index_size={isize} payload_size={ps} region={rs}")
                if not (1 <= ib <= 23):
                    print(f"  index_bits OUT OF RANGE")
                else:
                    # decode 7 lane lens
                    base = pos+bo
                    lens=[]
                    for i in range(7):
                        bit = i*ib
                        byte = ps + bit//8
                        # need u32le load; guard
                        if base+byte+4 <= pos+fo+10 and base+byte+4 <= len(b)+8:
                            # only read within file for display; last lanes may overhang file but decoder reads with lookahead
                            avail = len(b)-(base+byte)
                            buf = b[base+byte:base+byte+4] if avail>=4 else b[base+byte:]+b'\x00'*(4-avail)
                            w = struct.unpack_from('<I',buf,0)[0]
                            v = (w >> (bit % 8)) & ((1<<ib)-1) if ib>0 else 0
                            lens.append(v)
                        else:
                            lens.append(-1)
                    print(f"  lane_lens[0..6]={lens} sum07={sum(x for x in lens if x>=0)} payload={ps}")
                    s=0
                    ok=True
                    for i,v in enumerate(lens):
                        if v<0: ok=False; break
                        if s>ps: ok=False
                        s+=v
                    lane7 = ps - sum(lens) if ok else -1
                    print(f"  lane7_implicit={lane7} total_check={s+lane7==ps if ok else '?'}")
            else:
                print(f"  bitstream EMPTY")
                if 2 in (ml,mt,mlen,md):
                    print(f"  FAIL S3.2.c HUFFMAN with empty bitstream")
            pos += total
        else:
            print(f"blk{bi}: BADTAG 0x{tag:02x} at {pos}")
            return
        bi += 1
        if bi > 100:
            print("... stop after 100"); return

if __name__ == '__main__':
    walk(sys.argv[1])
