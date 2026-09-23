#!/usr/bin/env python3
"""gen.py — own deterministic test-data generator for OF-08 probe.
Writes files into current dir (scratch only).
"""
import random, os, sys

def write(path, data: bytes):
    with open(path, 'wb') as f:
        f.write(data)
    print(f"wrote {path} {len(data)}")

def gen_zeros(n):
    return b'\x00' * n

def gen_runA(n):
    return b'A' * n

def gen_rand(n, seed=1, alpha=256):
    r = random.Random(seed)
    if alpha == 256:
        return bytes(r.randrange(256) for _ in range(n))
    else:
        # alphabet 0..alpha-1 mapped to byte values
        return bytes(r.randrange(alpha) for _ in range(n))

def gen_textlike(n, seed=2):
    words = [b"the ", b"quick ", b"brown ", b"fox ", b"jumps ", b"over ", b"lazy ", b"dog ",
             b"compression ", b"formats ", b"require ", b"careful ", b"specification ",
             b"and ", b"validation ", b"against ", b"reference ", b"implementation.\n"]
    r = random.Random(seed)
    out = bytearray()
    while len(out) < n:
        out += r.choice(words)
    return bytes(out[:n])

def gen_mut(n, seed=1234, base=32768, p_copy=0.70):
    """Structured with many matches: random base, then copy-or-random."""
    r = random.Random(seed)
    out = bytearray(r.randrange(256) for _ in range(min(base, n)))
    while len(out) < n:
        if len(out) > 16 and r.random() < p_copy:
            maxd = min(len(out), 16000)
            d = r.randrange(1, maxd+1)
            l = r.randrange(9, 65)
            l = min(l, n - len(out))
            src = len(out) - d
            for i in range(l):
                out.append(out[src+i])
        else:
            out.append(r.randrange(256))
    return bytes(out[:n])

def gen_period(n, period=64, seed=5, p_mut=0.02):
    r = random.Random(seed)
    base = bytes(r.randrange(256) for _ in range(period))
    out = bytearray()
    while len(out) < n:
        out += base
    out = bytearray(out[:n])
    for i in range(n):
        if r.random() < p_mut:
            out[i] = r.randrange(256)
    return bytes(out)

if __name__ == "__main__":
    # walk-verification corpora (small + medium)
    write("corp_zeros_64k.bin", gen_zeros(65536))
    write("corp_runA_64k.bin", gen_runA(65536))
    write("corp_rand_64k.bin", gen_rand(65536, seed=1))
    write("corp_text_64k.bin", gen_textlike(65536))
    write("corp_mut_64k.bin", gen_mut(65536))
    write("corp_period_64k.bin", gen_period(65536))
    # hash-probe mains
    for N in (200000, 100000, 50000):
        write(f"F_mut_{N}.bin", gen_mut(N, seed=1234))
        write(f"F_text_{N}.bin", gen_textlike(N, seed=2))
    write("F_rand_200k.bin", gen_rand(200000, seed=1))
    # edge sizes
    write("empty.bin", b"")
    write("oneA.bin", b"A")
    write("twoAB.bin", b"AB")
