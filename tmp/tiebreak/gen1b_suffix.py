#!/usr/bin/env python3
"""gen1b — suffix-bit decode check. Dump bitstream bytes for period cases."""
import subprocess, struct
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/tiebreak"
TIE=f"{D}/mesh_tie"

def get_enc(name):
    p=f"{D}/v_{name}.bin"
    # re-encode via harness? easier: use python compression? No — use harness dump with full bytes.
    # Run mesh_tie and capture ENC head; but need full bytes. Add raw dump via xxd of re-encoded file?
    # Simplest: write tiny C to encode to file. For now, parse harness output for small enc (<=128 prints full).
    r=subprocess.run([TIE,p,"0","0"],capture_output=True,text=True)
    for line in r.stdout.splitlines():
        if line.startswith("ENC bytes:"):
            hx=line.split(":",1)[1].strip().split()
            return bytes(int(x,16) for x in hx)
        if line.startswith("ENC head64:"):
            print(f"{name}: too big for full dump, need file method")
            return None
    return None

def parse_bitstream(enc):
    # single COMP block assumed
    assert enc[0]==0x01
    ds=struct.unpack_from('<I',enc,1)[0]
    bso=struct.unpack_from('<H',enc,5)[0]
    fo=struct.unpack_from('<H',enc,7)[0]
    print(f"  ds={ds} bso={bso} fo={fo} blen={fo+10} enclen={len(enc)}")
    br=enc[9:bso]
    bs=enc[bso:fo]
    footer=enc[fo:fo+10]
    print(f"  byte_region[{len(br)}]: {br.hex(' ')}")
    print(f"  bitstream[{len(bs)}]: {bs.hex(' ')}")
    print(f"  footer: {footer.hex(' ')}")
    if len(bs)>0:
        ib=bs[-1]>>3
        index_size=max(4,(7*ib+12)//8)
        payload=len(bs)-index_size
        print(f"  index_bits={ib} index_size={index_size} payload={payload}")
        if payload>0:
            print(f"  payload bytes: {bs[:payload].hex(' ')}")
        idx=bs[payload:]
        print(f"  index bytes: {idx.hex(' ')}")
        # decode 7 fields LSB-first
        # load as little-endian bit string
        val=int.from_bytes(idx,'little')
        fields=[(val>>(i*ib))&((1<<ib)-1) if ib>0 else 0 for i in range(7)]
        print(f"  lane lens[0..6]={fields} sum={sum(fields)} payload={payload} lane7={payload-sum(fields)}")
        # lane starts
        starts=[]; s=0
        for i in range(7):
            starts.append(s); s+=fields[i]
        starts.append(s)  # lane7 start
        print(f"  lane starts[0..7]={starts}")
    return

for name in ["period9","period10","period12","period16","period20","period24","period2","period8"]:
    enc=get_enc(name)
    print(f"===== {name} enclen={len(enc) if enc else '?'} =====")
    if enc: parse_bitstream(enc)
    print()
