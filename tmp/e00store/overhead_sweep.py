#!/usr/bin/env python3
"""overhead sweep: random (incompressible) inputs at many sizes -> E00 bytes/blocks.
plus tiny-compressible threshold probes. prints table. writes inputs/ov_*.bin."""
import os, random, struct, subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(ROOT, "inputs")
OUT = os.path.join(ROOT, "outputs")

def enc(name, data, algo=0xE00):
    ip = os.path.join(IN, name)
    op = os.path.join(OUT, name + (".e00.bin" if algo == 0xE00 else ".e05.bin"))
    open(ip, "wb").write(data)
    r = subprocess.run([os.path.join(ROOT, "e00_probe"), "enc", hex(algo), ip, op],
                       capture_output=True, text=True)
    enc_bytes = os.path.getsize(op) if os.path.exists(op) else -1
    return enc_bytes, op, r.stdout.strip()

def walk(path):
    b = open(path, "rb").read()
    n = len(b)
    pos, blocks = 0, []
    while True:
        t = b[pos]
        if t == 0xFF:
            assert pos == n - 1, f"FF at {pos} len {n}"
            break
        if t == 0x00:
            ds = struct.unpack_from("<I", b, pos + 1)[0]
            blocks.append(("R", ds)); pos += 5 + ds
        elif t == 0x01:
            ds = struct.unpack_from("<I", b, pos + 1)[0]
            fo = struct.unpack_from("<H", b, pos + 7)[0]
            blocks.append(("C", ds)); pos += fo + 10
        else:
            raise AssertionError(f"bad tag {t}")
    return blocks

print("== incompressible (seeded random) sweep, E00 ==")
for sz in [0, 1, 100, 1000, 8000, 16000, 16383, 16384, 16385, 16386, 20000,
            32768, 49152, 49153, 65536, 100000, 262144, 1048576]:
    r = random.Random(0x1000 + sz)
    nb, op, line = enc(f"ov_{sz}.bin", r.randbytes(sz))
    blks = walk(op)
    ov = nb - sz
    kinds = "".join(k for k, _ in blks)
    dss = [d for _, d in blks][:6]
    print("in=%7d out=%7d overhead=%5d nblocks=%d kinds=%s ds=%s" % (sz, nb, ov, len(blks), kinds, dss))

print("== tiny compressible threshold, E00 ==")
for name, data in [
    ("ov_z100.bin", b"\x00" * 100),
    ("ov_z1000.bin", b"\x00" * 1000),
    ("ov_a100.bin", b"A" * 100),
    ("ov_ab100.bin", b"AB" * 50),
    ("ov_dup32k.bin", None),  # rand32k x2: match-friendly, entropy-high
]:
    if data is None:
        r = random.Random(0xD9)
        h = r.randbytes(32768)
        data = h + h
    nb, op, line = enc(name, data)
    blks = walk(op)
    print(f"{name} in={len(data)} out={nb} overhead={nb - len(data)} blocks={blks}")
    # same input at E05 for contrast (match-finding reference)
    nb5, op5, _ = enc(name, data, 0xE05)
    blks5 = walk(op5)
    print(f"  E05-contrast out={nb5} blocks={blks5[:6]}")
