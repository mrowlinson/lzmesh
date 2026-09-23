# gen4.py — own deterministic corpora, no sibling read. Bound loops only.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
def w(path, data):
    with open(path, "wb") as f: f.write(data)

def lcg(n, seed=0x12345678):
    # own LCG, bound n
    x = seed & 0xFFFFFFFF
    out = bytearray(n)
    for i in range(n):
        x = (1103515245 * x + 12345) & 0x7FFFFFFF
        out[i] = (x >> 16) & 0xFF
    return bytes(out)

def periodic(p, n):
    # distinct bytes per phase: 0x41 + (i%p) % 26? keep distinct for p<=26
    b = bytearray(n)
    for i in range(n):
        b[i] = 0x41 + (i % p)
    return bytes(b)

def runbyte(v, n):
    return bytes([v]) * n

def alpha_rand(alpha, n, seed):
    r = lcg(n, seed)
    b = bytearray(n)
    for i in range(n):
        b[i] = 0x41 + (r[i] % alpha)
    return bytes(b)

def flip_one(data, pos, newval=0x5A):
    b = bytearray(data)
    b[pos % len(b)] = newval
    return bytes(b)

def noise_pct(data, pct, seed):
    # deterministic: flip every (100/pct)-th byte with LCG value
    n = len(data)
    step = max(1, 100 // pct)
    r = lcg(n, seed)
    b = bytearray(data)
    for i in range(0, n, step):
        b[i] = r[i]
    return bytes(b)

def planted(base, dist, length, at):
    # copy length bytes from at-dist to at
    b = bytearray(base)
    n = len(b)
    if at + length > n or at - dist < 0: return bytes(b)
    for i in range(length):
        b[at + i] = b[at - dist + i]
    return bytes(b)

def main():
    os.makedirs(os.path.join(HERE, "sweep"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "trig"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "bound"), exist_ok=True)
    # sweep periods 1..20 @4096
    for p in range(1, 21):
        if p > 30: break
        w(os.path.join(HERE, "sweep", f"per{p}_4096.bin"), periodic(p, 4096))
    # bound: 15/16/17 at sizes 1K/4K/16K/64K
    for p in (13, 14, 15, 16, 17, 18, 19, 20):
        for sz in (1024, 4096, 16384, 65536):
            w(os.path.join(HERE, "bound", f"per{p}_{sz}.bin"), periodic(p, sz))
    # trig cells
    T = os.path.join(HERE, "trig")
    w(os.path.join(T, "t_pure_p4_4k.bin"), periodic(4, 4096))
    w(os.path.join(T, "t_p4_1Bnoise_4k.bin"), flip_one(periodic(4, 4096), 2048, 0x5A))
    w(os.path.join(T, "t_p4_1pct_4k.bin"), noise_pct(periodic(4, 4096), 1, 0xA11CE))
    w(os.path.join(T, "t_runA_4k.bin"), runbyte(0x41, 4096))
    w(os.path.join(T, "t_runA_1Bnoise_4k.bin"), flip_one(runbyte(0x41, 4096), 2048, 0x42))
    w(os.path.join(T, "t_alpha2_4k.bin"), alpha_rand(2, 4096, 0x200))
    w(os.path.join(T, "t_alpha4_4k.bin"), alpha_rand(4, 4096, 0x400))
    w(os.path.join(T, "t_alpha32_4k.bin"), alpha_rand(32, 4096, 0x3200))
    # two-period concat
    w(os.path.join(T, "t_p4p8_4k.bin"), periodic(4, 2048) + periodic(8, 2048))
    # planted single match on random base
    base = alpha_rand(32, 4096, 0xBEAD)
    w(os.path.join(T, "t_plant_D100_L64.bin"), planted(base, 100, 64, 2000))
    w(os.path.join(T, "t_plant_D1000_L256.bin"), planted(alpha_rand(32, 8192, 0xBEAD), 1000, 256, 4000))
    # sel-C analog: period64 + 1% noise + plants, 64K
    c64 = periodic(64, 65536)
    c64 = noise_pct(c64, 1, 0xC0FFEE)
    c64 = planted(c64, 500, 128, 30000)
    w(os.path.join(T, "t_C64_64k.bin"), c64)
    # sel-D analog: alpha32 + plants, 64K
    d32 = alpha_rand(32, 65536, 0xD00D)
    d32 = planted(d32, 500, 128, 30000)
    w(os.path.join(T, "t_D32_64k.bin"), d32)
    # size sweep p=4
    for sz in (1024, 4096, 16384, 65536):
        w(os.path.join(T, f"t_p4_{sz}.bin"), periodic(4, sz))
    # degenerate
    w(os.path.join(T, "t_empty.bin"), b"")
    w(os.path.join(T, "t_1B.bin"), b"A")
    w(os.path.join(T, "t_2B.bin"), b"AB")
    print("gen4 done")
if __name__ == "__main__":
    main()
