#!/usr/bin/env python3
"""amortB — (b) suffix-lane sharing 4 cells: L3/d4095|4096 x SFX 0/16."""
import subprocess, sys
H = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/amortcost'
ENC = H + '/amortenc'
sys.path.insert(0, H)
from amortparse import parse as lzparse

def bg_sfx(n):
    out = bytearray()
    S = bytes(0x70 + j for j in range(8))  # common 8B suffix
    for i in range(n):
        Qi = bytes([0x50 + i]) + S  # 9B, first byte distinct
        di = 20 + i
        Fi = bytes([0x80 + i]) * (di - 9)
        out += Qi + Fi + Qi
    return bytes(out)

def gen(L, d, n):
    bg = bg_sfx(n)
    P = bytes(0xA0 + i for i in range(L))
    core = P + bytes([0xCC]) * (d - L) + P + bytes([0xDD]) * 200
    data = bg + core
    ctrl = bytearray(data)
    ctrl[len(bg) + d + L - 1] ^= 0xFF
    return bytes(data), bytes(ctrl), len(bg)

def run_one(L, d, n):
    pb, cb, bglen = gen(L, d, n)
    tag = f'b_L{L}d{d}_S{n}'
    pp, pc = f'{H}/{tag}_p.bin', f'{H}/{tag}_c.bin'
    po, co = f'{H}/{tag}_p.lz', f'{H}/{tag}_c.lz'
    open(pp, 'wb').write(pb); open(pc, 'wb').write(cb)
    rp = subprocess.run([ENC, pp, po, 'E05'], capture_output=True, text=True)
    rc = subprocess.run([ENC, pc, co, 'E05'], capture_output=True, text=True)
    return tag, bglen, len(pb), rp.stdout.strip(), rc.stdout.strip(), lzparse(po), lzparse(co)

if __name__ == '__main__':
    log = open(f'{H}/B.log', 'w')
    for n in [0, 16]:
        for d in [4095, 4096]:
            tag, bglen, inn, ep, ec, dp, dc = run_one(3, d, n)
            s = f"{tag} bg={bglen} in={inn} P:{ep} C:{ec}"
            print(s, flush=True); log.write(s + '\n')
            for lab, dd in [('P', dp), ('C', dc)]:
                for bl in dd['blocks']:
                    if bl['type'] != 'COMP': continue
                    det = (f"  {lab} dec={bl['decoded']} tok={bl['tok_c']} len={bl['len_c']} lit={bl['lit_c']} dist={bl['dist_c']} "
                           f"modes={bl['modes']} region={bl.get('region')} ib={bl.get('index_bits')} lanes={bl.get('lane_lens')} "
                           f"pay={bl.get('payloads')} dist={bl.get('distances')}")
                    print(det, flush=True); log.write(det + '\n')
    log.close()
