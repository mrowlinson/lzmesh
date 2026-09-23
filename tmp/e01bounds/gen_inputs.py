#!/usr/bin/env python3
"""gen_inputs.py — own inputs for e01bounds 63 cells + fuzz sweeps.
writes only under inputs/ in this dir. no reads except self.
usage: python3 gen_inputs.py
"""
import os, random

HERE = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(HERE, "inputs")
os.makedirs(IN, exist_ok=True)

def w(name, data: bytes):
    p = os.path.join(IN, name)
    open(p, "wb").write(data)
    print(f"{name} {len(data)}")

TEXT = (b"The quick brown fox jumps over the lazy dog. "
        b"Pack my box with five dozen liquor jugs! "
        b"How vexingly quick daft zebras jump! "
        b"Sphinx of black quartz, judge my vow. ")  # 160B
# TEXT len (no assert, measured at runtime)
# extend to 256B pattern for E8-style
TEXT256 = (TEXT * 2)[:256]

def text_n(n):
    # repeat TEXT to length n
    if n == 0:
        return b""
    rep = (TEXT * ((n // len(TEXT)) + 1))[:n]
    return rep

def period_n(n, period):
    # bytes 0x41.. cycling period distinct values
    return bytes(0x41 + (i % period) for i in range(n))

def rand_n(n, alpha, seed):
    r = random.Random(seed)
    if alpha == 256:
        return bytes(r.randrange(256) for _ in range(n))
    else:
        # values 0x41..0x41+alpha-1 uniform
        return bytes(0x41 + r.randrange(alpha) for _ in range(n))

# group A
w("A1_n0.bin", b"")
w("A2_n1_A.bin", b"A")
w("A3_n2_AB.bin", b"AB")
w("A4_n10_zeros.bin", b"\x00" * 10)

# group B
w("B1_n21_zeros.bin", b"\x00" * 21)
w("B2_n22_zeros.bin", b"\x00" * 22)
w("B3_n21_rand256.bin", rand_n(21, 256, 101))
w("B4_n22_rand256.bin", rand_n(22, 256, 102))
w("B5_n21_text.bin", text_n(21))
w("B6_n22_text.bin", text_n(22))

# group C
w("C1_n10_text10.bin", b"0123456789")
w("C2_n11_text11.bin", b"0123456789A")
w("C3_n12_AB.bin", b"AB" * 6)
w("C4_n43_text.bin", text_n(43))

# group D n100 sweeps
w("D1_n100_zeros.bin", b"\x00" * 100)
w("D2_n100_AB.bin", b"AB" * 50)
w("D3_n100_p4.bin", period_n(100, 4))
w("D4_n100_p8.bin", period_n(100, 8))
w("D5_n100_p16.bin", period_n(100, 16))
w("D6_n100_p32.bin", period_n(100, 32))
w("D7_n100_p64.bin", period_n(100, 64))
w("D8_n100_text.bin", text_n(100))
w("D9_n100_rand256.bin", rand_n(100, 256, 109))

# group E n4096 sweeps
w("E1_n4096_zeros.bin", b"\x00" * 4096)
w("E2_n4096_AB.bin", b"AB" * 2048)
w("E3_n4096_p4.bin", period_n(4096, 4))
w("E4_n4096_p8.bin", period_n(4096, 8))
w("E5_n4096_p16.bin", period_n(4096, 16))
w("E6_n4096_p32.bin", period_n(4096, 32))
w("E7_n4096_p64.bin", period_n(4096, 64))
w("E8_n4096_text.bin", (TEXT256 * 16)[:4096])
w("E9_n4096_rand256.bin", rand_n(4096, 256, 119))

# group F text sizes
w("F1_n50_text.bin", text_n(50))
w("F2_n200_text.bin", text_n(200))
w("F3_n500_text.bin", text_n(500))
w("F4_n1000_text.bin", text_n(1000))
w("F5_n4096_text.bin", text_n(4096))
w("F6_n8192_text.bin", text_n(8192))
w("F7_n16384_text.bin", text_n(16384))
w("F8_n16385_text.bin", text_n(16385))
w("F9_n16386_text.bin", text_n(16386))

# group G zeros sizes
w("G1_n100_zeros.bin", b"\x00" * 100)
w("G2_n4096_zeros.bin", b"\x00" * 4096)
w("G3_n65536_zeros.bin", b"\x00" * 65536)
w("G4_n1M_zeros.bin", b"\x00" * 1048576)

# group H random sizes
w("H1_n100_rand.bin", rand_n(100, 256, 201))
w("H2_n4096_rand.bin", rand_n(4096, 256, 202))
w("H3_n65536_rand.bin", rand_n(65536, 256, 203))
w("H4_n1M_rand.bin", rand_n(1048576, 256, 204))

# group I match content
w("I1_n1K_p2.bin", b"AB" * 512)
w("I2_n1K_p8.bin", period_n(1024, 8))
w("I3_n1K_p64.bin", period_n(1024, 64))
r32 = rand_n(32768, 256, 301)
w("I4_dup32k.bin", r32 + r32)
w("I5_n1M_zeros.bin", b"\x00" * 1048576)
w("I6_n64K_text.bin", text_n(65536))

# group J boundaries
w("J1_n257_zeros.bin", b"\x00" * 257)
w("J2_n258_zeros.bin", b"\x00" * 258)
w("J3_n16385_text.bin", text_n(16385))
w("J4_n49153_text.bin", text_n(49153))
w("J5_n49153_zeros.bin", b"\x00" * 49153)
w("J6_n111601_text.bin", text_n(111601))
# J7 fuzz 0..54 zeros: generate sweep
for n in range(0, 55):
    w(f"J7_fuzz_n{n:02d}_zeros.bin", b"\x00" * n)
# J8 fuzz 68..132 text
for n in range(68, 133):
    w(f"J8_fuzz_n{n}_text.bin", text_n(n))
# J3 fuzz D1 +/-32
for n in range(16385 - 32, 16385 + 33):
    w(f"J3_fuzz_n{n}_text.bin", text_n(n))
# J4 fuzz 49153 +/-32
for n in range(49153 - 32, 49153 + 33):
    w(f"J4_fuzz_n{n}_text.bin", text_n(n))
# J5 fuzz zeros 49153 +/-32 (sparse: every 4 + edges to save time? no, full 65 for crispness)
for n in range(49153 - 32, 49153 + 33):
    w(f"J5_fuzz_n{n}_zeros.bin", b"\x00" * n)
# J6 fuzz 111601 +/-32
for n in range(111601 - 32, 111601 + 33):
    w(f"J6_fuzz_n{n}_text.bin", text_n(n))
# C sweep 8..43 text (for P-c2)
for n in range(8, 44):
    w(f"C_fuzz_n{n}_text.bin", text_n(n))
# B/D8 boundary: text 22..200 step? add sweep 22..210 for huff/raw threshold
for n in list(range(22, 60)) + list(range(60, 211, 10)):
    w(f"THR_fuzz_n{n}_text.bin", text_n(n))
# binary-random-2 threshold sweep (P-a5)
for n in [22, 30, 40, 50, 60, 80, 100, 200, 500]:
    w(f"BR2_n{n}.bin", rand_n(n, 2, 500 + n))

print("done")
