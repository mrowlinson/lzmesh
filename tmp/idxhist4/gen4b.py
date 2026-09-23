# gen4b.py — micro-cells for trigger order/scale/position. Bound, own.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
def w(path, data):
    with open(path, "wb") as f: f.write(data)
def periodic(p, n):
    return bytes(0x41 + (i % p) for i in range(n))
def runbyte(v, n): return bytes([v]) * n
def lcg(n, seed=0x12345678):
    x = seed & 0xFFFFFFFF; out = bytearray(n)
    for i in range(n):
        x = (1103515245 * x + 12345) & 0x7FFFFFFF
        out[i] = (x >> 16) & 0xFF
    return bytes(out)
def alpha_rand(alpha, n, seed):
    r = lcg(n, seed)
    return bytes(0x41 + (r[i] % alpha) for i in range(n))
def flip(data, pos, v=0x5A):
    b = bytearray(data); b[pos % len(b)] = v; return bytes(b)
def main():
    M = os.path.join(HERE, "micro"); os.makedirs(M, exist_ok=True)
    w(os.path.join(M, "m_p8p4_4k.bin"), periodic(8, 2048) + periodic(4, 2048))
    w(os.path.join(M, "m_p4p4_4k.bin"), periodic(4, 2048) + periodic(4, 2048))
    p4 = periodic(4, 4096)
    w(os.path.join(M, "m_p4_2Bnoise.bin"), flip(flip(p4, 1024), 3072))
    w(os.path.join(M, "m_p4_noisestart.bin"), flip(p4, 0))
    w(os.path.join(M, "m_p4_noiseend.bin"), flip(p4, 4095))
    w(os.path.join(M, "m_p4halfrand.bin"), periodic(4, 2048) + alpha_rand(32, 2048, 0x111))
    w(os.path.join(M, "m_randhalfp4.bin"), alpha_rand(32, 2048, 0x111) + periodic(4, 2048))
    w(os.path.join(M, "m_p16_1Bnoise.bin"), flip(periodic(16, 4096), 2048))
    w(os.path.join(M, "m_runA_2Bnoise.bin"), flip(flip(runbyte(0x41, 4096), 1024), 3072))
    w(os.path.join(M, "m_p6p10_4k.bin"), periodic(6, 2048) + periodic(10, 2048))
    print("gen4b done")
if __name__ == "__main__":
    main()
