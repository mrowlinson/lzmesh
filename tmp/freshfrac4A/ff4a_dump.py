#!/usr/bin/env python3
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ff4a_parse as P
BASE=os.path.dirname(os.path.abspath(__file__))
DS=[2048,4095,4096,8192,32768,65535,65536,131072,524288,1048575,1048576,2097152]
for d in DS:
    enc=open(os.path.join(BASE,f"enc_d{d}.bin"),"rb").read()
    blocks,ok,_=P.walk(enc)
    b=blocks[0]
    pb=P.parse_block(enc,b)
    f=pb["foot"]
    li=pb.get("lane_info")
    print(f"d={d} flags=0x{f['flags']:04x} ml={f['ml']} mt={f['mt']} mlen={f['mlen']} md={f['md']} "
          f"tc={f['tc']} lc={f['lc']} litc={f['litc']} dc={f['dc']} "
          f"bref={pb['bref_len']}/{pb['bref_used']} region={pb['region_len']} "
          f"toks={[hex(x) for x in pb['toks']]} dsyms={[hex(x) for x in pb['dsyms']]} "
          f"sufs={pb['suffixes']} dists={pb['dists']} "
          f"lanes={li['lens'] if li else None} ib={li['ib'] if li else None}")
