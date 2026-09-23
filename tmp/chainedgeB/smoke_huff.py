#!/usr/bin/env python3
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/chainedgeB')
from huff_craft import encode_tokens_huffman, parse_bitstream, decode_huffman_substream, build_block_huff_tokens
from craft_raw import make_token, naive_replay
import struct

# 12 tokens alternating 0x02 (rep0 len2 match4) and 0x03 (rep0 len3 match5), lit0
toks = [0x02 if i%2==0 else 0x03 for i in range(12)]
print("toks", [hex(t) for t in toks])
bs, hinfo = encode_tokens_huffman(toks)
print("hinfo", hinfo, "bs_len", len(bs), "bs_hex", bs.hex()[:80])
# parse + decode round-trip
readers, pinfo = parse_bitstream(bs)
print("parse", pinfo)
decoded = decode_huffman_substream(readers, 12)
print("decoded match?", decoded == toks, decoded[:4])
# build block: lit 1x41 REPEAT, len empty, dist empty, decoded =1+6*4+6*5=1+24+30=55
lit_count=1
lit_payload=bytes([0x41])
len_bytes=b''
dist_symbols=b''
decoded_size=55
block, meta = build_block_huff_tokens(toks, lit_count, 1, lit_payload, len_bytes, dist_symbols, 0, decoded_size)
print("meta", meta)
stream=block+bytes([0xFF])
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/chainedgeB/smoke_huff.bin','wb').write(stream)
print("stream len", len(stream))
# naive replay from known toks (translate to token dicts)
# 0x02: lit0 rep0 len2 match4; 0x03: lit0 rep0 len3 match5
spec_toks=[]
for tb in toks:
    lit=(tb>>6)&3
    nd=(tb>>5)&1
    assert lit==0 and nd==0
    rep=(tb>>3)&3
    ls=tb&7
    spec_toks.append({'lit_run':0,'match_len':ls+2,'new_dist':False,'rep_index':rep})
spec={'lit_list':[0x41]*1,'tokens':spec_toks,'len_bytes':b'','dist_list':[],'decoded_size':decoded_size}
out,log=naive_replay([spec])
print("naive len",len(out),"log",log)
