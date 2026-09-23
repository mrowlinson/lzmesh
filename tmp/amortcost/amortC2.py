#!/usr/bin/env python3
"""amortC2 — (c) 50x L3 with DISTINCT fillers (prevent giant-match collapse)."""
import subprocess, sys
H = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/amortcost'
ENC = H + '/amortenc'
sys.path.insert(0, H)
from amortparse import parse as lzparse

def gen(L, d, breaks):
    P = bytes(0xA0 + i for i in range(L))
    out = bytearray(P)
    pk_offs = {}
    for k in range(1, 51):
        Bk = 0x10 + (k - 1)  # 0x10..0x41 distinct, avoids A0/DD
        out += bytes([Bk]) * (d - L)
        pk_offs[k] = len(out)
        out += P
    out += bytes([0xDD]) * 200
    data = bytes(out)
    if not breaks:
        return data
    ctrl = bytearray(data)
    for k in breaks:
        ctrl[pk_offs[k] + L - 1] ^= 0xFF
    return bytes(ctrl)

def run_tag(tag, data):
    pin, pout = f'{H}/{tag}.bin', f'{H}/{tag}.lz'
    open(pin, 'wb').write(data)
    r = subprocess.run([ENC, pin, pout, 'E05'], capture_output=True, text=True)
    return tag, len(data), r.stdout.strip(), lzparse(pout)

if __name__ == '__main__':
    log = open(f'{H}/C2.log', 'w')
    for d in [4095, 4096]:
        for name, br in [('probe', set()), ('all', set(range(1, 51))), ('first', {1}), ('mid', {25}), ('last', {50})]:
            tag = f'c2_L3d{d}_{name}'
            data = gen(3, d, br)
            t, inn, enc, parsed = run_tag(tag, data)
            s = f"{t} in={inn} {enc}"
            print(s, flush=True); log.write(s + '\n')
            tot_t = tot_l = tot_li = tot_di = 0; ncomp = 0
            for bl in parsed['blocks']:
                if bl['type'] != 'COMP': continue
                ncomp += 1
                tot_t += bl['tok_c']; tot_l += bl['len_c']; tot_li += bl['lit_c']; tot_di += bl['dist_c']
                det = (f"  blk dec={bl['decoded']} tok={bl['tok_c']} len={bl['len_c']} lit={bl['lit_c']} dist={bl['dist_c']} "
                       f"modes={bl['modes']} region={bl.get('region')} paytok={bl.get('payloads', {}).get('tok')} paydist={bl.get('payloads', {}).get('dist')}")
                print(det, flush=True); log.write(det + '\n')
            tot = f"  TOTAL ncomp={ncomp} tok={tot_t} len={tot_l} lit={tot_li} dist={tot_di}"
            print(tot, flush=True); log.write(tot + '\n')
    log.close()
