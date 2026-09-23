#!/usr/bin/env python3
"""find_tok0dist.py — determine actual distance for D32k block1 tok0."""
import os
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
payload=open(os.path.join(G,'_d32k.bin'),'rb').read()
# block1 covers input[16385:32896], tok0 lit4192, match3 at [20577:20580]
match_off=16385+4192
match_len=3
match_bytes=payload[match_off:match_off+match_len]
print(f'match at input[{match_off}:{match_off+match_len}] = {match_bytes.hex(" ")}')
# candidates: d=3860 (without, suffix e3), d=1812 (with 9 bits truncated?), full search for d that gives those bytes with symbol 0x43 (sb8,low3)
# symbol 0x43 => low3=3 => (d+7)&7==3 => d&7==4? (d+7)&7=3 => d&7=(3-7)&7=4. So d%8==4.
# sb8 => floor(log2(d+7))=11 => 2048<=d+7<4096 => 2041<=d<=4088.
# So d in [2041,4088] with d%8==4. Brute-force which d gives match_bytes.
cands=[]
for d in range(2041,4089):
    if (d+7)&7!=3: continue
    import math
    v=d+7
    if math.floor(math.log2(v))-3!=8: continue
    if payload[match_off-d:match_off-d+match_len]==match_bytes:
        # compute full/suffix
        full=v>>3; suffix=full&0xFF  # sb8, 8-bit suffix (without) or 9-bit full (with)?
        # lane0 byte e3=227. If without, suffix should be 227. If with, full low8 should be e3 and bit8=1?
        cands.append((d,full,full&255,(full>>8)&1))
print(f'candidates in sb8/low3 range matching bytes: {len(cands)}')
for (d,full,lo,hi) in cands[:20]:
    print(f'  d={d} full={full} (0x{full:x}) lo8=0x{lo:02x} bit8={hi} {"MATCH-e3" if lo==0xe3 else ""}')
# also check d=3860 specifically
d=3860
print(f'd=3860 bytes at source: {payload[match_off-d:match_off-d+match_len].hex(" ")} match={payload[match_off-d:match_off-d+match_len]==match_bytes}')
# check lane0 byte e3 vs full for each cand: if with (9 bits), full 9 bits = ? e3 (8 bits) + bit8? Lane0 has 1 byte (8 bits), so bit8 missing. Unless bit8=0 (padding)? Then full= e3=227 (leading 0, invalid). Hmm.
