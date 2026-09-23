#!/usr/bin/env python3
"""smoke craft_raw: simple valid block."""
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/chainedgeB')
from craft_raw import make_token, build_block, naive_replay
import struct

# token0: lit 0, match 20, rep0
t0, e0 = make_token(0, 20, False, 0)
# token1: lit 2, match 2, rep0
t1, e1 = make_token(2, 2, False, 0)
print(f"t0={t0:02x} e0={e0.hex()} t1={t1:02x} e1={e1.hex()}")
tokens = [t0, t1]
len_bytes = e0 + e1
print(f"len_bytes={len_bytes.hex()} len={len(len_bytes)}")
# literals: 1+0+2=3 As, REPEAT
lit_count = 3
lit_payload = bytes([0x41])
# distances: none
dist_symbols = b''
# decoded_size: 1 +20 +4 =25
decoded_size = 25
block, meta = build_block(lit_count, 1, lit_payload, tokens, len_bytes, dist_symbols, decoded_size)
print(f"meta={meta}")
stream = block + bytes([0xFF])
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/chainedgeB/smoke_craft.bin','wb').write(stream)
print(f"stream len={len(stream)} hex={stream.hex()}")
# naive
spec = {'lit_list': [0x41]*lit_count, 'tokens': [{'lit_run':0,'match_len':20,'new_dist':False,'rep_index':0},{'lit_run':2,'match_len':2,'new_dist':False,'rep_index':0}], 'len_bytes': len_bytes, 'dist_list': [], 'decoded_size': decoded_size}
out, log = naive_replay([spec])
print(f"naive len={len(out)} ok={len(out)==decoded_size} log={log}")
