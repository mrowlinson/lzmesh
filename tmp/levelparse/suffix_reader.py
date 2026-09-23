#!/usr/bin/env python3
"""Suffix-bits reader for RAW/REPEAT-only blocks. OWN code, validated on text1k."""
import struct

def parse_lane_index(bitstream):
    n=len(bitstream)
    if n==0: return {"lanes":[b""]*8,"index_bits":None}
    index_bits=bitstream[-1]>>3
    if not (1<=index_bits<=23):
        raise ValueError(f"index_bits {index_bits} OOR")
    index_size=max(4,(7*index_bits+12)//8)
    if index_size>=n:
        # S3.3.b region must be > index (but for suffix-only with tiny payload, region>index required)
        raise ValueError(f"region {n} <= index {index_size}")
    payload_size=n-index_size
    fields=[]
    for i in range(7):
        bitpos=i*index_bits
        bytepos=payload_size+bitpos//8
        # load up to 4 bytes available (real decoder overreads into footer per S3.4.a look-ahead;
        # we have only bitstream slice, so load available and mask — fields lie within index bytes)
        v=0
        for k in range(4):
            if bytepos+k < len(bitstream):
                v|=bitstream[bytepos+k]<<(8*k)
            # else: beyond bitstream (would be footer); index fields never need those bits
            # because 7*index_bits <= index_size*8 - 5 (spare for index_bits), so all field bits
            # are within index bytes. Missing bytes contribute 0.
        f=(v>>(bitpos%8))&((1<<index_bits)-1) if index_bits<31 else 0
        fields.append(f)
    starts=[0]*8
    s=0
    for i in range(7):
        starts[i]=s; s+=fields[i]
    starts[7]=s
    # S3.3.d every lane start <= payload
    for i in range(8):
        if starts[i]>payload_size:
            raise ValueError(f"lane{i} start {starts[i]} > payload {payload_size}")
    # lane7 end = payload_size; others end = start[i+1]
    payload=bitstream[:payload_size]
    lanes=[]
    for i in range(8):
        st=starts[i]
        en=starts[i+1] if i<7 else payload_size
        if en<st or en>payload_size:
            raise ValueError(f"lane{i} [{st}:{en}] bad")
        lanes.append(bytes(payload[st:en]))
    return {"index_bits":index_bits,"index_size":index_size,"payload_size":payload_size,
            "fields":fields,"starts":starts,"lanes":lanes}

class LaneBitReader:
    def __init__(self, lane_bytes):
        self.b=lane_bytes
        self.bitpos=0
    def read(self,n):
        v=0
        for k in range(n):
            byte=self.bitpos//8; bit=self.bitpos%8
            if byte>=len(self.b):
                raise ValueError(f"lane overrun bit {self.bitpos} len {len(self.b)*8}")
            v|=( (self.b[byte]>>bit)&1 )<<k
            self.bitpos+=1
        return v
    def bits_left(self): return len(self.b)*8-self.bitpos

def decode_distances(dsyms, bitstream):
    """Returns (list of distances, laneinfo). Raises if needs Huffman (not suffix-only)."""
    if len(dsyms)==0:
        if len(bitstream)!=0:
            raise ValueError(f"dc=0 but bs_len={len(bitstream)}")
        return [], None
    # check if all sb==0 -> no suffix, bitstream must be 0
    sbs=[b>>3 for b in dsyms]
    if all(s==0 for s in sbs):
        if len(bitstream)!=0:
            raise ValueError(f"all sb=0 but bs_len={len(bitstream)}")
        return [1+(b&7) for b in dsyms], None
    # need suffix bits
    li=parse_lane_index(bitstream)
    readers=[LaneBitReader(l) for l in li["lanes"]]
    out=[]
    for i,sb_byte in enumerate(dsyms):
        sb=sb_byte>>3; low3=sb_byte&7
        lane=i%8
        suffix=readers[lane].read(sb) if sb>0 else 0
        d=(8<<sb)+low3+8*suffix-7
        out.append(d)
    # MEASURED: lane payload = suffix bits + stop-bit 1 + zero pad (not pure zero pad).
    # Check: first unused bit is 1, rest 0. Record, don't fail hard (warn only).
    for idx,(r,l) in enumerate(zip(readers,li["lanes"])):
        if len(l)==0:
            if r.bitpos!=0:
                raise ValueError(f"lane{idx} empty but bitpos {r.bitpos}")
            continue
        # first unused should be 1 (stop bit) if lane has data
        if r.bitpos < len(l)*8:
            stop=(l[r.bitpos//8]>>(r.bitpos%8))&1
            li.setdefault("stopbits",{})[idx]=stop
            # rest after stop must be 0
            for bp in range(r.bitpos+1, len(l)*8):
                if ((l[bp//8]>>(bp%8))&1)!=0:
                    raise ValueError(f"lane{idx} post-stop bit {bp} nonzero (byte 0x{l[bp//8]:02x})")
        # else exactly filled (no room for stop) — record 0
    li["distances"]=out
    return out, li

if __name__=="__main__":
    import sys
    sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
    from parse_raw import walk_stream, parse_comp_block
    for path in sys.argv[1:]:
        print(f"=== {path} ===")
        enc=open(path,"rb").read()
        for b in walk_stream(enc):
            if b["type"]!="COMP": continue
            p=parse_comp_block(enc,b)
            print(f"COMP bs={p['bs_len']} dsyms={p['dist_syms'].hex(' ') if p['dist_syms'] else ''}")
            if p["literals"] is None or p["tokens"] is None: print("  HUFFMAN skip"); continue
            try:
                if len(p["dist_syms"])==0:
                    print("  no distances")
                    continue
                ds,li=decode_distances(p["dist_syms"],p["bitstream"])
                print(f"  distances={ds} index_bits={li['index_bits']} fields={li['fields']}")
            except Exception as e:
                print(f"  FAIL {e}")
