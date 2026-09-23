# gen4c.py — big multi-block + selector cells. Bound, own.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
def w(path, data):
    with open(path, "wb") as f: f.write(data)
def periodic(p, n):
    return bytes(0x41 + (i % p) for i in range(n))
def lcg(n, seed=0x12345678):
    x = seed & 0xFFFFFFFF; out = bytearray(n)
    for i in range(n):
        x = (1103515245 * x + 12345) & 0x7FFFFFFF
        out[i] = (x >> 16) & 0xFF
    return bytes(out)
def alpha_rand(alpha, n, seed):
    r = lcg(n, seed)
    return bytes(0x41 + (r[i] % alpha) for i in range(n))
def main():
    B = os.path.join(HERE, "big"); os.makedirs(B, exist_ok=True)
    # random 64K + periodic-4 64K (expect multi-block, periodic tail)
    w(os.path.join(B, "b_rand64_p4_64k.bin"), alpha_rand(32, 65536, 0xD00D) + periodic(4, 65536))
    # periodic-4 64K + random 64K (periodic head, random tail)
    w(os.path.join(B, "b_p4_64k_rand64.bin"), periodic(4, 65536) + alpha_rand(32, 65536, 0xD00D))
    # random 128K (multi-block random)
    w(os.path.join(B, "b_rand128k.bin"), alpha_rand(32, 131072, 0xD00D))
    # periodic-4 1M (likely few blocks)
    w(os.path.join(B, "b_p4_1M.bin"), periodic(4, 1048576))
    print("gen4c done")
if __name__ == "__main__":
    main()
