#!/usr/bin/env python3
"""gen inputs for e00store probe. deterministic. writes inputs/*.bin + MANIFEST.txt"""
import hashlib, os, random

ROOT = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(ROOT, "inputs")

def w(name, data: bytes):
    p = os.path.join(IN, name)
    with open(p, "wb") as f:
        f.write(data)
    h = hashlib.sha256(data).hexdigest()
    print(f"{name} size={len(data)} sha256={h}")
    return (name, len(data), h)

def main():
    os.makedirs(IN, exist_ok=True)
    rows = []
    rows.append(w("empty.bin", b""))
    rows.append(w("1b.bin", b"A"))
    txt = (b"The quick brown fox jumps over the lazy dog. " * 3)[:100]
    assert len(txt) == 100
    rows.append(w("text100.bin", txt))
    r = random.Random(0xE00)
    rows.append(w("rand4k.bin", r.randbytes(4096)))
    rows.append(w("zeros64k.bin", b"\x00" * 65536))
    # 1MB mixed: 256K text + 256K rand(seed1) + 256K zeros + 256K 0..255 cycle
    part1 = (b"Lorem ipsum dolor sit amet, consectetur adipiscing elit. 0123456789. " * 5000)[:262144]
    r1 = random.Random(0x01)
    part2 = r1.randbytes(262144)
    part3 = b"\x00" * 262144
    part4 = bytes([i & 0xFF for i in range(262144)])
    mixed = part1 + part2 + part3 + part4
    assert len(mixed) == 1048576
    rows.append(w("mixed1m.bin", mixed))
    # (b) extreme
    rows.append(w("ezeros1m.bin", b"\x00" * 1048576))
    rows.append(w("period8_1m.bin", b"ABCDEFGH" * 131072))
    pat64 = b"0123456789ABCDEF" * 4
    assert len(pat64) == 64
    rows.append(w("rep64_64k.bin", pat64 * 1024))
    assert len(pat64 * 1024) == 65536
    with open(os.path.join(ROOT, "MANIFEST.txt"), "w") as f:
        for n, s, h in rows:
            f.write(f"{n} size={s} sha256={h}\n")
    print("wrote MANIFEST.txt")

if __name__ == "__main__":
    main()
