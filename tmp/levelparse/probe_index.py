#!/usr/bin/env python3
"""Probe bitstream index for RAW-only blocks with suffix bits. OWN code."""
import sys, struct
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from parse_raw import walk_stream, parse_comp_block

def parse_index(bitstream):
    n=len(bitstream)
    if n==0: return None
    index_bits=bitstream[-1]>>3
    index_size=max(4,(7*index_bits+12)//8)
    payload_size=n-index_size
    print(f"bs_len={n} last=0x{bitstream[-1]:02x} index_bits={index_bits} index_size={index_size} payload_size={payload_size}")
    print(f"  bs hex: {bitstream.hex(' ')}")
    if payload_size<0:
        print("  invalid: payload negative"); return None
    if not (1<=index_bits<=23):
        print(f"  invalid index_bits {index_bits}"); return None
    # read 7 fields
    fields=[]
    for i in range(7):
        bitpos=i*index_bits
        bytepos=payload_size + bitpos//8
        # need 4 bytes available? check
        if bytepos+4>len(bitstream):
            # try available bytes
            print(f"  field {i}: bytepos {bytepos} +4 > {len(bitstream)}, short")
            # load available
            v=0
            for k in range(4):
                if bytepos+k < len(bitstream):
                    v|=bitstream[bytepos+k]<<(8*k)
            shift=bitpos%8
            f=(v>>shift)&((1<<index_bits)-1) if index_bits<31 else 0
            fields.append(f)
        else:
            v=struct.unpack_from("<I",bitstream,bytepos)[0]
            shift=bitpos%8
            f=(v>>shift)&((1<<index_bits)-1)
            fields.append(f)
    print(f"  fields(lane0-6 lens)={fields}")
    starts=[]
    s=0
    for i in range(7):
        starts.append(s); s+=fields[i]
    starts.append(s)  # lane7 start
    print(f"  starts={starts} payload_size={payload_size}")
    lane7len=payload_size-starts[7]
    print(f"  lane7len={lane7len}")
    # payload split
    payload=bitstream[:payload_size]
    print(f"  payload hex: {payload.hex(' ')}")
    for i in range(8):
        st=starts[i]
        en=starts[i+1] if i<7 else payload_size
        print(f"    lane{i}: bytes[{st}:{en}] = {payload[st:en].hex(' ') if st<=len(payload) else 'OOR'}")
    return {"index_bits":index_bits,"index_size":index_size,"payload_size":payload_size,
            "fields":fields,"starts":starts,"payload":payload}

if __name__=="__main__":
    for path in sys.argv[1:]:
        print(f"=== {path} ===")
        enc=open(path,"rb").read()
        blks=walk_stream(enc)
        for b in blks:
            if b["type"]!="COMP": continue
            p=parse_comp_block(enc,b)
            print(f"COMP pos={b['pos']} bs_len={p['bs_len']} m={p['mL']}{p['mT']}{p['mN']}{p['mD']} tc={p['tc']} dc={p['dc']} dsyms={p['dist_syms'].hex(' ') if p['dist_syms'] else ''}")
            if p["bs_len"]>0:
                parse_index(p["bitstream"])
