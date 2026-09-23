#!/usr/bin/env python3
"""parse_block.py — parse hypothesized compressed-block interior.
Footer at footer_offset: flags u16, tok u16, len u16, lit u16, dist u16 (LE).
flags: lit mode [2:0], tok [5:3], len [8:6], dist [11:9], rsvd [15:12].
Byte region: block[9:bitstream_offset], consumed in order lit,tok,len,dist:
  RAW count n -> n bytes; REPEAT n>0 -> 1 byte, n==0 -> 0 bytes; HUFFMAN -> 0 from byte region.
Bitstream region: block[bitstream_offset:footer_offset].
"""
import struct, sys

MODES = {0:"RAW",1:"REPEAT",2:"HUFFMAN"}

def parse_one(block, blk_off=0):
    assert block[0]==0x01
    (ds,) = struct.unpack_from('<I', block, 1)
    (bo,) = struct.unpack_from('<H', block, 5)
    (fo,) = struct.unpack_from('<H', block, 7)
    assert fo+10 == len(block), f"fo+10={fo+10} len={len(block)}"
    bytereg = block[9:bo]
    bitreg = block[bo:fo]
    footer = block[fo:fo+10]
    (flags, tok_c, len_c, lit_c, dist_c) = struct.unpack('<HHHHH', footer)
    modes = [(flags>>0)&7, (flags>>3)&7, (flags>>6)&7, (flags>>9)&7]
    rsvd = (flags>>12)&15
    # byte region consumption
    counts = [lit_c, tok_c, len_c, dist_c]
    names = ["lit","tok","len","dist"]
    cur = 0
    parts = {}
    for i in range(4):
        m = modes[i]; c = counts[i]
        if m==0: need=c; parts[names[i]]=(cur,cur+need,bytereg[cur:cur+need] if cur+need<=len(bytereg) else b"?OVER"); cur+=need
        elif m==1:
            if c==0: need=0; parts[names[i]]=(cur,cur,b""); 
            else: need=1; parts[names[i]]=(cur,cur+1,bytereg[cur:cur+1] if cur+1<=len(bytereg) else b"?OVER"); cur+=1
        elif m==2: parts[names[i]]=(cur,cur,b"<huffman>")
        else: parts[names[i]]=(cur,cur,f"<rsvd mode {m}>")
    ok = cur <= len(bytereg)
    return dict(ds=ds, bo=bo, fo=fo, flags=flags, modes=modes, rsvd=rsvd,
                tok_c=tok_c, len_c=len_c, lit_c=lit_c, dist_c=dist_c,
                bytereg=bytereg, bitreg=bitreg, parts=parts, byte_used=cur,
                byte_len=len(bytereg), bit_len=len(bitreg), byte_ok=ok)

def dump_file(path):
    data = open(path,'rb').read()
    pos=0; idx=0
    while pos < len(data):
        tag=data[pos]
        if tag==0xFF:
            print(f"END @ {pos}"); break
        elif tag==0x00:
            (ds,)=struct.unpack_from('<I',data,pos+1)
            print(f"block{idx} RAW @ {pos} ds={ds} total={5+ds}")
            pos+=5+ds; idx+=1
        elif tag==0x01:
            (ds,)=struct.unpack_from('<I',data,pos+1)
            (bo,)=struct.unpack_from('<H',data,pos+5)
            (fo,)=struct.unpack_from('<H',data,pos+7)
            block=data[pos:pos+fo+10]
            p=parse_one(block,pos)
            mnames=[MODES.get(m,f"?{m}") for m in p['modes']]
            print(f"block{idx} COMP @ {pos} ds={ds} bo={bo} fo={fo} bitlen={p['bit_len']} byregon={p['byte_len']} used={p['byte_used']} ok={p['byte_ok']}")
            print(f"  flags=0x{p['flags']:04x} modes lit={mnames[0]} tok={mnames[1]} len={mnames[2]} dist={mnames[3]} rsvd={p['rsvd']}")
            print(f"  counts tok={p['tok_c']} len={p['len_c']} lit={p['lit_c']} dist={p['dist_c']}")
            for k in ["lit","tok","len","dist"]:
                (a,b,v)=p['parts'][k]
                if isinstance(v,bytes) and len(v)<=32:
                    print(f"    {k}: [{a}:{b}] {v.hex(' ')}")
                else:
                    print(f"    {k}: [{a}:{b}] {v if isinstance(v,str) else (v[:32].hex(' ')+f'...({len(v)}B)') if isinstance(v,bytes) else v}")
            if p['bit_len']>0 and p['bit_len']<=64:
                print(f"    bitstream({p['bit_len']}B): {p['bitreg'].hex(' ')}")
            elif p['bit_len']>0:
                print(f"    bitstream({p['bit_len']}B): {p['bitreg'][:32].hex(' ')} ... {p['bitreg'][-16:].hex(' ')}")
            pos+=fo+10; idx+=1
        else:
            print(f"bad tag 0x{tag:02x} @ {pos}"); break

if __name__=="__main__":
    dump_file(sys.argv[1])
