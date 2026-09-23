#!/usr/bin/env python3
"""gen5.py — own corpora for 24 fresh cells. Deterministic. Bound loops."""
import os, random, sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inputs")
os.makedirs(OUT, exist_ok=True)

def pure(p, n):
    assert 1 <= p <= 256
    return bytes(65 + (i % p) for i in range(n))

def rand_bytes(n, seed):
    return random.Random(seed).randbytes(n)

def noisy1b(base, pos):
    b = bytearray(base)
    assert 0 <= pos < len(b)
    b[pos] ^= 0xFF
    return bytes(b)

def noisy1pct(base, seed, pct=0.01):
    rng = random.Random(seed)
    b = bytearray(base)
    # bound: single pass, n <= 32768
    for i in range(len(b)):
        if rng.random() < pct:
            b[i] ^= 0xFF
    return bytes(b)

def w(name, data):
    p = os.path.join(OUT, name)
    with open(p, "wb") as f:
        f.write(data)
    print(f"{name} {len(data)}")
    return p

def main():
    K = 1024
    cells = []
    # 01-08 pure E05
    cells.append(("v5_p21_4k_e05.bin", pure(21, 4*K), "0xE05"))
    cells.append(("v5_p24_4k_e05.bin", pure(24, 4*K), "0xE05"))
    cells.append(("v5_p32_4k_e05.bin", pure(32, 4*K), "0xE05"))
    cells.append(("v5_p21_8k_e05.bin", pure(21, 8*K), "0xE05"))
    cells.append(("v5_p24_12k_e05.bin", pure(24, 12*K), "0xE05"))
    cells.append(("v5_p32_32k_e05.bin", pure(32, 32*K), "0xE05"))
    cells.append(("v5_p21_2k_e05.bin", pure(21, 2*K), "0xE05"))
    cells.append(("v5_p32_2k_e05.bin", pure(32, 2*K), "0xE05"))
    # 09-12 pure E01/E09
    cells.append(("v5_p21_4k_e01.bin", pure(21, 4*K), "0xE01"))
    cells.append(("v5_p24_4k_e09.bin", pure(24, 4*K), "0xE09"))
    cells.append(("v5_p32_8k_e09.bin", pure(32, 8*K), "0xE09"))
    cells.append(("v5_p21_8k_e01.bin", pure(21, 8*K), "0xE01"))
    # 13-17 concats
    cells.append(("v5_p21p4_4k_e05.bin", pure(21, 2*K) + pure(4, 2*K), "0xE05"))
    cells.append(("v5_p4p21_4k_e05.bin", pure(4, 2*K) + pure(21, 2*K), "0xE05"))
    cells.append(("v5_p24p8_8k_e05.bin", pure(24, 4*K) + pure(8, 4*K), "0xE05"))
    cells.append(("v5_p8p24_8k_e05.bin", pure(8, 4*K) + pure(24, 4*K), "0xE05"))
    cells.append(("v5_p32p6_4k_e05.bin", pure(32, 2*K) + pure(6, 2*K), "0xE05"))
    # 18-19 rand mixes
    cells.append(("v5_rand2kp21_4k_e05.bin", rand_bytes(2*K, 5) + pure(21, 2*K), "0xE05"))
    cells.append(("v5_p21rand_4k_e05.bin", pure(21, 2*K) + rand_bytes(2*K, 6), "0xE05"))
    # 20-24 noisy
    cells.append(("v5_p21_4k_1Bmid_e05.bin", noisy1b(pure(21, 4*K), 2048), "0xE05"))
    cells.append(("v5_p24_8k_1Bmid_e05.bin", noisy1b(pure(24, 8*K), 4096), "0xE05"))
    cells.append(("v5_p32_4k_1pct_e05.bin", noisy1pct(pure(32, 4*K), 7), "0xE05"))
    cells.append(("v5_p24_4k_1Bmid_e09.bin", noisy1b(pure(24, 4*K), 2048), "0xE09"))
    cells.append(("v5_p21_4k_1Bpos0_e05.bin", noisy1b(pure(21, 4*K), 0), "0xE05"))
    assert len(cells) == 24
    manifest = os.path.join(os.path.dirname(os.path.abspath(__file__)), "manifest_24.txt")
    with open(manifest, "w") as mf:
        for name, data, sel in cells:
            w(name, data)
            mf.write(f"{name} {len(data)} {sel}\n")
    print(f"manifest {manifest} 24 cells")

if __name__ == "__main__":
    main()
