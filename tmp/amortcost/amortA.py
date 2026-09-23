#!/usr/bin/env python3
"""amortA — (a) shared-bitstream 8 cells: L3/d4095|4096 x BG 0/1/10/100 runs."""
import os, subprocess, sys, json
H = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/amortcost'
ENC = H + '/amortenc'
sys.path.insert(0, H)
from amortparse import parse as lzparse

def bg_runs(N):
    out = bytearray()
    for i in range(N):
        b = 0x10 + (i % 0x50)
        L = 12 + ((i * 7) % 30)
        out += bytes([b]) * L
    return bytes(out)

def gen(L, d, N):
    bg = bg_runs(N)
    P = bytes(0xA0 + i for i in range(L))
    probe_core = P + bytes([0xCC]) * (d - L) + P + bytes([0xDD]) * 200
    data = bg + probe_core
    ctrl = bytearray(data)
    off2 = len(bg) + d + L - 1
    ctrl[off2] ^= 0xFF
    return bytes(data), bytes(ctrl), len(bg)

def run_one(L, d, N):
    pb, cb, bglen = gen(L, d, N)
    tag = f'a_L{L}d{d}_N{N}'
    pp, pc = f'{H}/{tag}_p.bin', f'{H}/{tag}_c.bin'
    po, co = f'{H}/{tag}_p.lz', f'{H}/{tag}_c.lz'
    open(pp, 'wb').write(pb); open(pc, 'wb').write(cb)
    rp = subprocess.run([ENC, pp, po, 'E05'], capture_output=True, text=True)
    rc = subprocess.run([ENC, pc, co, 'E05'], capture_output=True, text=True)
    dp = lzparse(po); dc = lzparse(co)
    return {'tag': tag, 'bglen': bglen, 'in_p': len(pb), 'in_c': len(cb),
            'enc_p': rp.stdout.strip(), 'enc_c': rc.stdout.strip(),
            'parse_p': dp, 'parse_c': dc}

def summ(r):
    dp, dc = r['parse_p'], r['parse_c']
    def blocks(d):
        out = []
        for bl in d['blocks']:
            if bl['type'] != 'COMP':
                out.append('END')
            else:
                out.append(f"C dec={bl['decoded']} tok={bl['tok_c']} len={bl['len_c']} lit={bl['lit_c']} dist={bl['dist_c']} modes={bl['modes']} region={bl.get('region')} ib={bl.get('index_bits')}")
        return '|'.join(out)
    return f"{r['tag']} bg={r['bglen']} in={r['in_p']} {r['enc_p']} || {r['enc_c']}\n  P:{blocks(dp)}\n  C:{blocks(dc)}"

if __name__ == '__main__':
    log = open(f'{H}/A.log', 'w')
    for N in [0, 1, 10, 100]:
        for d in [4095, 4096]:
            r = run_one(3, d, N)
            s = summ(r)
            print(s, flush=True)
            log.write(s + '\n')
            # detail last COMP block payloads
            for label, dd in [('P', r['parse_p']), ('C', r['parse_c'])]:
                comps = [b for b in dd['blocks'] if b['type'] == 'COMP']
                if comps:
                    b = comps[-1]
                    det = f"  {label} last: flags={b['flags']:04x} modes={b['modes']} tok={b['tok_c']} len={b['len_c']} lit={b['lit_c']} dist={b['dist_c']} pay={b.get('payloads')} region={b.get('region')} lanes={b.get('lane_lens')} dist={b.get('distances')}"
                    print(det, flush=True); log.write(det + '\n')
    log.close()
