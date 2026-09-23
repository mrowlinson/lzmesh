#!/usr/bin/env python3
"""divrun.py — own cell generators + runner. deterministic LCG only."""
import os, subprocess, sys

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lvldiv'
PROBE = ROOT + '/divprobe'
LEVELS = [0xE00, 0xE01, 0xE05, 0xE09]

def lcg(n, seed):
    a, c, s = 1664525, 1013904223, seed & 0xFFFFFFFF
    out = bytearray()
    for _ in range(n):
        s = (a * s + c) & 0xFFFFFFFF
        out.append((s >> 8) & 0xFF)
    return bytes(out)

def lalpha(n, seed, alpha):
    return bytes(b % alpha for b in lcg(n, seed))

def cp(buf, dst, dist, ln):
    """append/overwrite copy from dst-dist. buf is bytearray, dst==len(buf) for append."""
    for i in range(ln):
        buf.append(buf[dst - dist + i] if dst + i >= len(buf) else buf[dst - dist + i])
    return buf

def append_copy(buf, dist, ln):
    for i in range(ln):
        buf.append(buf[len(buf) - dist])
    return buf

def force_diff(buf, i, j):
    if buf[i] == buf[j]:
        buf[i] ^= 0xFF
        if buf[i] == buf[j]:
            buf[i] = (buf[i] + 1) & 0xFF

def plant_fork(inlen, seed, p, l1, d1, l2, d2):
    base = lcg(inlen, seed)
    buf = bytearray(base)
    buf[p - d1:p - d1 + l1] = base[p:p + l1]
    buf[p + 1 - d2:p + 1 - d2 + l2] = base[p + 1:p + 1 + l2]
    if p + l1 < inlen and p - d1 + l1 < inlen:
        force_diff(buf, p + l1, p - d1 + l1)
    if p + 1 + l2 < inlen and p + 1 - d2 + l2 < inlen:
        force_diff(buf, p + 1 + l2, p + 1 - d2 + l2)
    return bytes(buf)

def plant_be(inlen, seed, p, pre, mlen, d):
    base = lcg(inlen, seed)
    buf = bytearray(base)
    buf[p - d:p - d + mlen] = base[p:p + mlen]
    if pre:
        buf[p - d - pre:p - d] = base[p - pre:p]
    if p + mlen < inlen:
        force_diff(buf, p + mlen, p - d + mlen)
    return bytes(buf)

def cells():
    C = {}
    # RD reconstructions
    b = bytearray(lcg(64, 0x1234))
    for i in range(19):
        append_copy(b, 16 if i % 2 == 0 else 32, 32)
    C['RD-R02'] = bytes(b)
    b = bytearray(lcg(64, 0x1234))
    for i in range(16):
        append_copy(b, [16, 32, 48, 64][i % 4], 32)
    C['RD-R03'] = bytes(b)
    rnd = lcg(10 * 16, 0x555); b = bytearray(lcg(128, 0x1234)); k = 0
    for i in range(10):
        b += rnd[k:k + 16]; k += 16
        append_copy(b, 32, 32)
    C['RD-R05'] = bytes(b)
    rnd = lcg(15 * 24, 0x777); b = bytearray(lcg(256, 0x1234)); k = 0
    for i in range(15):
        b += rnd[k:k + 24]; k += 24
        append_copy(b, [16, 64, 256][i % 3], 64)
    C['RD-R10'] = bytes(b)
    C['RD-T03'] = plant_fork(622, 21, 400, 39, 256, 45, 100)
    bb = bytearray(lcg(620, 33)); bs = bytes(bb)
    bb[411:417] = bs[511:517]; force_diff(bb, 517, 417)
    bb[318:329] = bs[518:529]; force_diff(bb, 529, 329)
    C['RD-C06'] = bytes(bb)
    C['RD-LIT08'] = lalpha(1024, 7, 4)
    # FD ladder
    b = bytearray(lcg(32, 0x1234))
    for _ in range(8): append_copy(b, 32, 32)
    C['FD-REP0'] = bytes(b)
    b = bytearray(lcg(64, 0x1234))
    for i in range(8): append_copy(b, 16 if i % 2 == 0 else 48, 32)
    C['FD-REP1'] = bytes(b)
    b = bytearray(lcg(64, 0x1234))
    for i in range(6): append_copy(b, [16, 32, 48][i % 3], 32)
    C['FD-REP2'] = bytes(b)
    b = bytearray(lcg(80, 0x1234))
    for i in range(4): append_copy(b, [16, 32, 48, 64][i % 4], 32)
    C['FD-REP3'] = bytes(b)
    b = bytearray(lcg(32, 0x1234))
    append_copy(b, 16, 32); append_copy(b, 32, 32); append_copy(b, 16, 16)
    C['FD-REP1-MIN'] = bytes(b)
    C['FD-REP0-LONG'] = lcg(40, 0x1234) * 17
    b = bytearray(lcg(256, 0x1234)); rnd = lcg(64, 0x999); k = 0
    for i in range(8):
        b += rnd[k:k + 8]; k += 8
        src = i * 32; ln = len(b)
        for j in range(32): b.append(b[src + j])
    C['FD-NEWONLY'] = bytes(b)
    b = bytearray(lcg(64, 0x1234))
    for i in range(3): append_copy(b, 16, 32)
    for i in range(3): append_copy(b, 32, 32)
    append_copy(b, 16, 32)
    C['FD-MIX2'] = bytes(b)
    # LZ ladder
    C['LZ-TIE'] = plant_fork(512, 101, 300, 20, 100, 20, 100)
    C['LZ-PLUS1'] = plant_fork(512, 102, 300, 20, 100, 21, 100)
    C['LZ-PLUS2'] = plant_fork(512, 103, 300, 20, 100, 22, 100)
    C['LZ-PLUS4'] = plant_fork(512, 104, 300, 20, 100, 24, 100)
    C['LZ-PLUS6'] = plant_fork(512, 105, 300, 20, 100, 26, 100)
    C['LZ-PLUS10'] = plant_fork(512, 106, 300, 20, 100, 30, 100)
    C['LZ-FAR'] = plant_fork(512, 107, 300, 20, 100, 25, 300)
    C['LZ-RULE3'] = plant_fork(512, 108, 300, 40, 100, 60, 100)
    # BE
    C['BE-7'] = plant_be(400, 201, 256, 7, 16, 128)
    C['BE-8'] = plant_be(400, 202, 256, 8, 16, 128)
    bb = bytearray(plant_be(400, 203, 256, 0, 16, 128))
    if bb[255] == bb[127]: bb[255] ^= 0xFF
    C['BE-0'] = bytes(bb)
    base = lcg(400, 204); bb = bytearray(base)
    bb[72:104] = base[200:232]; force_diff(bb, 232, 104)
    bb[112:128] = base[240:256]; bb[105:112] = base[233:240]; force_diff(bb, 256, 128)
    C['BE-REP'] = bytes(bb)
    # L9
    C['L9-A2-1K'] = lalpha(1024, 11, 2)
    C['L9-A4-1K'] = lalpha(1024, 12, 4)
    C['L9-A4-2K'] = lalpha(2048, 12, 4)
    C['L9-A8-1K'] = lalpha(1024, 12, 8)
    C['L9-A16-1K'] = lalpha(1024, 12, 16)
    C['L9-STRUCT'] = bytes([5, 6, 7, 8]) * 256
    # L0
    C['L0-RUN'] = b'A' * 256
    s = []
    words = ['the', 'quick', 'brown', 'fox', 'jumps', 'over', 'lazy', 'dog']
    for i in range(64):
        w = words[i % 8] if i % 9 else 'sleepy'
        s.append(w + ('. ' if i % 8 == 7 else ' '))
    C['L0-TEXT'] = (''.join(s).encode())[:512]
    C['L0-RAND256'] = lcg(512, 3)
    bb = bytearray(lcg(512, 9)); bs = bytes(bb)
    bb[336:376] = bs[400:440]; force_diff(bb, 440, 376)
    C['L0-SINGLE'] = bytes(bb)
    # SH
    C['SH-EMPTY'] = b''
    C['SH-1B'] = b'Q'
    for L, nm in ((32, 'SH-FLIP32'), (40, 'SH-FLIP40')):
        n = 576 + L
        bb = bytearray(lcg(n, 301)); bs = bytes(bb)
        bb[64:64 + L] = bs[576:576 + L]
        if 576 + L < n: force_diff(bb, 576 + L, 64 + L)
        C[nm] = bytes(bb)
    b = bytearray(lcg(16, 0x1234))
    append_copy(b, 16, 16); append_copy(b, 32, 16); append_copy(b, 16, 16)
    C['SH-REP1MIN'] = bytes(b)
    C['SH-T03MIN'] = plant_fork(64, 401, 32, 8, 32, 14, 32)
    return C

def main():
    only = sys.argv[1:] or None
    C = cells()
    print(f'cells={len(C)}')
    rows = []
    for name, data in sorted(C.items()):
        if only and name not in only: continue
        ip = f'{ROOT}/cells/{name}.bin'
        open(ip, 'wb').write(data)
        for lv in LEVELS:
            ep = f'{ROOT}/enc/{name}.{lv:04X}.bin'
            dp = f'{ROOT}/dec/{name}.{lv:04X}.bin'
            r = subprocess.run([PROBE, ip, f'0x{lv:X}', ep, dp], capture_output=True, text=True)
            if r.returncode != 0:
                print(f'FAIL {name} {lv:X}: {r.stderr.strip()}')
                continue
            print(f'{name} {lv:04X} {r.stdout.strip()}')
    return 0

if __name__ == '__main__':
    sys.exit(main())
