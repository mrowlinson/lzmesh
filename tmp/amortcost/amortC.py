#!/usr/bin/env python3
"""amortC — (c) 50x identical bound-edge chained: P0+(F+Pk)*50+DD200."""
import subprocess, sys
H = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/amortcost'
ENC = H + '/amortenc'
sys.path.insert(0, H)
from amortparse import parse as lzparse

def gen(L, d, breaks):
    # breaks: set of k (1..50) to flip last byte of Pk
    P = bytes(0xA0 + i for i in range(L))
    out = bytearray(P)  # P0
    pk_offs = {}  # k -> offset of Pk start
    for k in range(1, 51):
        out += bytes([0xCC]) * (d - L)
        pk_offs[k] = len(out)
        out += P
    out += bytes([0xDD]) * 200
    data = bytes(out)
    ctrl = bytearray(data)
    for k in breaks:
        ctrl[pk_offs[k] + L - 1] ^= 0xFF
    return bytes(data), bytes(ctrl)

def run_tag(L, d, breaks, tag):
    pb, cb = gen(L, d, breaks) if breaks != 'probe' else (gen(L, d, set())[0], None)
    # probe: no breaks; controls: breaks set
    if breaks == 'probe':
        data = pb
    else:
        # gen returns (probe_all_intact, flipped); we need flipped as data
        _, flipped = gen(L, d, breaks)
        data = flipped
    pin, pout = f'{H}/{tag}.bin', f'{H}/{tag}.lz'
    open(pin, 'wb').write(data)
    r = subprocess.run([ENC, pin, pout, 'E05'], capture_output=True, text=True)
    return tag, len(data), r.stdout.strip(), lzparse(pout)

if __name__ == '__main__':
    log = open(f'{H}/C.log', 'w')
    for d in [4095, 4096]:
        base = f'c_L3d{d}'
        variants = [('probe', 'probe'), ('all', set(range(1, 51))), ('first', {1}), ('mid', {25}), ('last', {50})]
        results = []
        for name, br in variants:
            tag = f'{base}_{name}'
            t, inn, enc, parsed = run_tag(3, d, br, tag)
            results.append((t, inn, enc, parsed))
            s = f"{t} in={inn} {enc}"
            print(s, flush=True); log.write(s + '\n')
            tot_t = tot_l = tot_li = tot_di = 0
            ncomp = 0
            for bl in parsed['blocks']:
                if bl['type'] != 'COMP': continue
                ncomp += 1
                tot_t += bl['tok_c']; tot_l += bl['len_c']; tot_li += bl['lit_c']; tot_di += bl['dist_c']
                det = (f"  blk off={bl['off']} dec={bl['decoded']} tok={bl['tok_c']} len={bl['len_c']} lit={bl['lit_c']} dist={bl['dist_c']} "
                       f"modes={bl['modes']} region={bl.get('region')}")
                print(det, flush=True); log.write(det + '\n')
            tot = f"  TOTAL ncomp={ncomp} tok={tot_t} len={tot_l} lit={tot_li} dist={tot_di}"
            print(tot, flush=True); log.write(tot + '\n')
    log.close()
